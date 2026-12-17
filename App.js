import React, { useEffect, useRef, useState } from "react";
import {
  ActivityIndicator,
  Alert,
  Animated,
  BackHandler,
  Linking,
  Modal,
  PermissionsAndroid,
  Platform,
  StyleSheet,
  Text,
  TouchableOpacity,
  View,
} from "react-native";
import { StatusBar } from "expo-status-bar";
import * as SplashScreen from "expo-splash-screen";
import * as FileSystem from "expo-file-system/legacy";
import * as Sharing from "expo-sharing";
import { SafeAreaProvider, SafeAreaView } from "react-native-safe-area-context";
import { WebView } from "react-native-webview";
import AnimatedSplash from "./AnimatedSplash";

// Keep native splash screen visible briefly while app mounts
SplashScreen.preventAutoHideAsync().catch(() => {});

// Live website URL is configured in app.json -> expo.extra.portalUrl
const appConfig = require("./app.json");
const PORTAL_URL =
  appConfig?.expo?.extra?.portalUrl || "https://catlouge.geoplanetsolution.com/";

const MAX_BASE64_BYTES = 60 * 1024 * 1024; // 60 MB decoded limit

const ALLOWED_HOSTS = new Set([
  "catlouge.geoplanetsolution.com",
  "catlougeapi.geoplanetsolution.com",
  "localhost",
  "127.0.0.1",
]);

try {
  const parsedPortal = new URL(PORTAL_URL);
  if (parsedPortal.hostname) ALLOWED_HOSTS.add(parsedPortal.hostname.toLowerCase());
} catch (_) {}

const MIME_TO_EXT = {
  "application/pdf": "pdf",
  "image/png": "png",
  "image/jpeg": "jpg",
  "image/jpg": "jpg",
  "image/webp": "webp",
  "text/csv": "csv",
  "application/csv": "csv",
  "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": "xlsx",
  "application/vnd.ms-excel": "xls",
  "application/zip": "zip",
  "application/x-zip-compressed": "zip",
  "application/json": "json",
};

const EXT_TO_MIME = {
  pdf: "application/pdf",
  png: "image/png",
  jpg: "image/jpeg",
  jpeg: "image/jpeg",
  webp: "image/webp",
  csv: "text/csv",
  xlsx: "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
  xls: "application/vnd.ms-excel",
  zip: "application/zip",
  json: "application/json",
};

const EXT_TO_UTI = {
  pdf: "com.adobe.pdf",
  png: "public.png",
  jpg: "public.jpeg",
  jpeg: "public.jpeg",
  csv: "public.comma-separated-values-text",
  xlsx: "org.openxmlformats.spreadsheetml.sheet",
  zip: "public.zip-archive",
  json: "public.json",
};

const ALLOWED_MIMES = new Set([
  ...Object.keys(MIME_TO_EXT),
  "application/octet-stream",
]);

function isAllowedOrigin(rawUrl) {
  if (!rawUrl || rawUrl === "about:blank") return true;
  try {
    const parsed = new URL(rawUrl);
    return ALLOWED_HOSTS.has(parsed.hostname.toLowerCase());
  } catch (_) {
    return false;
  }
}

function sanitizeFilename(rawName, mimeType) {
  const base = String(rawName || "download")
    .trim()
    .replace(/[\\/:*?"<>|\x00-\x1f]/g, "_")
    .replace(/\s+/g, "_");
  const clean = base || "download";
  if (/\.[a-z0-9]{2,5}$/i.test(clean)) return clean;
  const ext = MIME_TO_EXT[String(mimeType || "").toLowerCase()] || "pdf";
  return `${clean}.${ext}`;
}

function resolveMimeType(filename, explicitMime) {
  const lowerMime = String(explicitMime || "").split(";")[0].trim().toLowerCase();
  if (lowerMime && ALLOWED_MIMES.has(lowerMime) && lowerMime !== "application/octet-stream") {
    return lowerMime;
  }
  const ext = String(filename || "").split(".").pop()?.toLowerCase() || "";
  return EXT_TO_MIME[ext] || "application/octet-stream";
}

const DOWNLOAD_INTERCEPT_JS = `
(function() {
  if (!window.__rnReadyWatcher) {
    window.__rnReadyWatcher = true;
    var readyTicks = 0;
    var readyTimer = setInterval(function() {
      readyTicks++;
      try {
        var root = document.getElementById('root');
        var hasContent = root && root.childElementCount > 0 && (root.innerText || '').trim().length > 10;
        var hasAppScreen = !!document.querySelector('form input, .main-content, .login-container, .auth-card');
        if ((hasContent && hasAppScreen) || readyTicks > 120) {
          clearInterval(readyTimer);
          if (window.ReactNativeWebView && window.ReactNativeWebView.postMessage) {
            window.ReactNativeWebView.postMessage(JSON.stringify({ type: 'APP_READY' }));
          }
        }
      } catch (_) {}
    }, 150);
  }
  if (window.__rnDownloadHooked) return;
  window.__rnDownloadHooked = true;

  function getAuthToken() {
    try { return localStorage.getItem('token') || ''; } catch (_) { return ''; }
  }

  function guessExtFromMime(mime) {
    if (!mime) return 'bin';
    if (mime.includes('pdf')) return 'pdf';
    if (mime.includes('png')) return 'png';
    if (mime.includes('jpeg') || mime.includes('jpg')) return 'jpg';
    if (mime.includes('csv')) return 'csv';
    if (mime.includes('spreadsheetml') || mime.includes('excel')) return 'xlsx';
    if (mime.includes('zip')) return 'zip';
    if (mime.includes('json')) return 'json';
    return 'bin';
  }

  function forwardDownload(href, filename) {
    if (!href) return false;
    if (href.startsWith('blob:') || href.startsWith('data:')) {
      fetch(href).then(function(r) { return r.blob(); }).then(function(blob) {
        var mime = blob.type || '';
        var resolvedName = filename || ('catalogue_export.' + guessExtFromMime(mime));
        var reader = new FileReader();
        reader.onloadend = function() {
          window.ReactNativeWebView && window.ReactNativeWebView.postMessage(JSON.stringify({
            type: 'DOWNLOAD_FILE',
            filename: resolvedName,
            mimeType: mime,
            dataUrl: reader.result
          }));
        };
        reader.readAsDataURL(blob);
      }).catch(function(err) {
        window.ReactNativeWebView && window.ReactNativeWebView.postMessage(JSON.stringify({
          type: 'DOWNLOAD_ERROR',
          message: err && err.message ? err.message : 'Failed to read blob download'
        }));
      });
      return true;
    }
    if (/^https?:\\/\\//i.test(href) && filename) {
      var token = getAuthToken();
      window.ReactNativeWebView && window.ReactNativeWebView.postMessage(JSON.stringify({
        type: 'DOWNLOAD_URL',
        url: href,
        filename: filename,
        headers: token ? { Authorization: 'Bearer ' + token } : {}
      }));
      return true;
    }
    return false;
  }

  var origClick = HTMLAnchorElement.prototype.click;
  HTMLAnchorElement.prototype.click = function() {
    var href = this.getAttribute('href') || this.href || '';
    var dl = this.getAttribute('download');
    var isDownload = this.hasAttribute('download') || href.startsWith('blob:') || href.startsWith('data:');
    if (isDownload && forwardDownload(href, dl)) {
      return;
    }
    return origClick.apply(this, arguments);
  };

  document.addEventListener('click', function(e) {
    var a = e.target && e.target.closest ? e.target.closest('a') : null;
    if (!a) return;
    var href = a.getAttribute('href') || a.href || '';
    var dl = a.getAttribute('download');
    var isDownload = a.hasAttribute('download') || href.startsWith('blob:') || href.startsWith('data:');
    if (isDownload && forwardDownload(href, dl)) {
      e.preventDefault();
    }
  }, true);
})();
true;
`;

export default function App() {
  const webViewRef = useRef(null);
  const activeDownloadKeysRef = useRef(new Set());
  const chunkTransfersRef = useRef(new Map());
  const currentResumableRef = useRef(null);

  const [canGoBack, setCanGoBack] = useState(false);
  const [showSplash, setShowSplash] = useState(true);
  const [webLoaded, setWebLoaded] = useState(false);
  const [minSplashDone, setMinSplashDone] = useState(false);
  const [loadError, setLoadError] = useState(false);

  const [downloadState, setDownloadState] = useState(null); // { filename, progress }
  const [readyFile, setReadyFile] = useState(null); // { uri, filename, mimeType }
  const [savingToDevice, setSavingToDevice] = useState(false);

  const fadeAnim = useRef(new Animated.Value(1)).current;
  const scaleAnim = useRef(new Animated.Value(1.05)).current;
  const progressAnim = useRef(new Animated.Value(0)).current;

  useEffect(() => {
    SplashScreen.hideAsync().catch(() => {});

    if (Platform.OS === "android") {
      const perms = [PermissionsAndroid.PERMISSIONS.CAMERA];
      if (Platform.Version >= 33 && PermissionsAndroid.PERMISSIONS.READ_MEDIA_IMAGES) {
        perms.push(PermissionsAndroid.PERMISSIONS.READ_MEDIA_IMAGES);
      } else if (PermissionsAndroid.PERMISSIONS.READ_EXTERNAL_STORAGE) {
        perms.push(PermissionsAndroid.PERMISSIONS.READ_EXTERNAL_STORAGE);
      }
      PermissionsAndroid.requestMultiple(perms).catch(() => {});
    }

    Animated.parallel([
      Animated.spring(scaleAnim, {
        toValue: 1,
        friction: 6,
        tension: 65,
        useNativeDriver: true,
      }),
      Animated.timing(progressAnim, {
        toValue: 1,
        duration: 1050,
        useNativeDriver: false,
      }),
    ]).start();

    const timer = setTimeout(() => {
      setMinSplashDone(true);
    }, 1800);

    const safetyTimer = setTimeout(() => {
      setWebLoaded(true);
      setMinSplashDone(true);
    }, 20000);

    return () => {
      clearTimeout(timer);
      clearTimeout(safetyTimer);
    };
  }, []);

  useEffect(() => {
    if (showSplash && minSplashDone && webLoaded) {
      Animated.timing(fadeAnim, {
        toValue: 0,
        duration: 400,
        useNativeDriver: true,
      }).start(() => setShowSplash(false));
    }
  }, [showSplash, minSplashDone, webLoaded, fadeAnim]);

  useEffect(() => {
    if (Platform.OS !== "android") return;
    const onBackPress = () => {
      if (canGoBack && webViewRef.current) {
        webViewRef.current.goBack();
        return true;
      }
      return false;
    };
    const sub = BackHandler.addEventListener("hardwareBackPress", onBackPress);
    return () => sub.remove();
  }, [canGoBack]);

  const cancelActiveDownload = async () => {
    if (currentResumableRef.current) {
      try {
        await currentResumableRef.current.cancelAsync();
      } catch (_) {}
      currentResumableRef.current = null;
    }
    activeDownloadKeysRef.current.clear();
    setDownloadState(null);
  };

  const handleSaveToDownloads = async () => {
    if (!readyFile) return;
    try {
      setSavingToDevice(true);
      if (Platform.OS === "android" && FileSystem.StorageAccessFramework) {
        const permissions =
          await FileSystem.StorageAccessFramework.requestDirectoryPermissionsAsync();
        if (!permissions.granted) {
          setSavingToDevice(false);
          return;
        }
        const base64 = await FileSystem.readAsStringAsync(readyFile.uri, {
          encoding: FileSystem.EncodingType.Base64,
        });
        const safUri = await FileSystem.StorageAccessFramework.createFileAsync(
          permissions.directoryUri,
          readyFile.filename,
          readyFile.mimeType
        );
        await FileSystem.writeAsStringAsync(safUri, base64, {
          encoding: FileSystem.EncodingType.Base64,
        });
        setReadyFile(null);
        Alert.alert("Saved", `${readyFile.filename} was saved to your selected folder.`);
      } else {
        await handleShareFile();
      }
    } catch (err) {
      Alert.alert("Save Failed", err?.message || "Could not save file to selected folder.");
    } finally {
      setSavingToDevice(false);
    }
  };

  const handleShareFile = async () => {
    if (!readyFile) return;
    try {
      const available = await Sharing.isAvailableAsync();
      if (!available) {
        Alert.alert("Unavailable", "Native sharing is not available on this device.");
        return;
      }
      const ext = readyFile.filename.split(".").pop()?.toLowerCase() || "";
      await Sharing.shareAsync(readyFile.uri, {
        mimeType: readyFile.mimeType,
        dialogTitle: `Save or Share ${readyFile.filename}`,
        UTI: EXT_TO_UTI[ext],
      });
    } catch (err) {
      Alert.alert("Share Failed", err?.message || "Unable to open share sheet.");
    }
  };

  const processBase64Download = async ({ dataUrl, filename, mimeType }) => {
    const safeName = sanitizeFilename(filename, mimeType);
    const resolvedMime = resolveMimeType(safeName, mimeType);
    if (!ALLOWED_MIMES.has(resolvedMime)) {
      Alert.alert("Blocked File Type", `Unsupported file type: ${resolvedMime}`);
      return;
    }

    const parts = String(dataUrl || "").split(",");
    const base64 = parts.length > 1 ? parts[1] : "";
    if (!base64) {
      Alert.alert("Download Error", "Empty file payload received.");
      return;
    }

    const approxBytes = Math.floor((base64.length * 3) / 4);
    if (approxBytes > MAX_BASE64_BYTES) {
      Alert.alert("File Too Large", "File exceeds the 60 MB in-memory transfer limit.");
      return;
    }

    const dedupKey = `b64:${safeName}:${base64.slice(0, 32)}`;
    if (activeDownloadKeysRef.current.has(dedupKey)) return;
    activeDownloadKeysRef.current.add(dedupKey);

    try {
      setDownloadState({ filename: safeName, progress: 0.5 });
      const baseDir = FileSystem.documentDirectory || FileSystem.cacheDirectory;
      if (!baseDir) throw new Error("App storage directory unavailable");
      const fileUri = baseDir + safeName;
      await FileSystem.writeAsStringAsync(fileUri, base64, {
        encoding: FileSystem.EncodingType.Base64,
      });
      setDownloadState(null);
      setReadyFile({ uri: fileUri, filename: safeName, mimeType: resolvedMime });
    } catch (err) {
      setDownloadState(null);
      Alert.alert("Download Failed", err?.message || "Could not write file to storage.");
    } finally {
      setTimeout(() => activeDownloadKeysRef.current.delete(dedupKey), 1500);
    }
  };

  const processUrlDownload = async ({ url, filename, mimeType, headers = {} }) => {
    if (!/^https?:\/\//i.test(String(url || ""))) {
      Alert.alert("Invalid URL", "Only HTTP/HTTPS download URLs are supported.");
      return;
    }

    const rawName = filename || url.split("/").pop()?.split("?")[0] || "catalogue.pdf";
    const safeName = sanitizeFilename(rawName, mimeType);
    const resolvedMime = resolveMimeType(safeName, mimeType);
    const dedupKey = `url:${url}`;
    if (activeDownloadKeysRef.current.has(dedupKey)) return;
    activeDownloadKeysRef.current.add(dedupKey);

    try {
      setDownloadState({ filename: safeName, progress: 0 });
      const baseDir = FileSystem.documentDirectory || FileSystem.cacheDirectory;
      if (!baseDir) throw new Error("App storage directory unavailable");
      const fileUri = baseDir + safeName;

      const resumable = FileSystem.createDownloadResumable(
        url,
        fileUri,
        { headers },
        (dp) => {
          if (dp.totalBytesExpectedToWrite > 0) {
            setDownloadState({
              filename: safeName,
              progress: Math.min(1, dp.totalBytesWritten / dp.totalBytesExpectedToWrite),
            });
          }
        }
      );
      currentResumableRef.current = resumable;
      const result = await resumable.downloadAsync();
      currentResumableRef.current = null;
      setDownloadState(null);

      if (result && result.uri) {
        setReadyFile({ uri: result.uri, filename: safeName, mimeType: resolvedMime });
      }
    } catch (err) {
      currentResumableRef.current = null;
      setDownloadState(null);
      if (!String(err?.message || "").toLowerCase().includes("cancel")) {
        Alert.alert("Download Failed", err?.message || "Failed to download file.");
      }
    } finally {
      setTimeout(() => activeDownloadKeysRef.current.delete(dedupKey), 1500);
    }
  };

  return (
    <SafeAreaProvider>
      <StatusBar style={showSplash ? "light" : "dark"} translucent backgroundColor="transparent" />
      <SafeAreaView style={styles.container} edges={["top", "bottom"]}>
        {loadError ? (
          <View style={styles.errorContainer}>
            <Text style={styles.errorTitle}>Unable to Connect</Text>
            <Text style={styles.errorSubtitle}>
              Make sure the web portal is running at{"\n"}
              {PORTAL_URL}
            </Text>
            <TouchableOpacity
              style={styles.retryButton}
              onPress={() => {
                setLoadError(false);
                webViewRef.current?.reload();
              }}
            >
              <Text style={styles.retryText}>Retry</Text>
            </TouchableOpacity>
          </View>
        ) : (
          <View style={{ flex: 1, opacity: showSplash ? 0 : 1 }}>
          <WebView
            ref={webViewRef}
            source={{ uri: PORTAL_URL }}
            style={styles.webview}
            javaScriptEnabled
            domStorageEnabled
            cacheEnabled
            cacheMode="LOAD_DEFAULT"
            sharedCookiesEnabled
            thirdPartyCookiesEnabled
            allowFileAccess
            allowContentAccess
            allowFileAccessFromFileURLs
            allowUniversalAccessFromFileURLs
            allowsInlineMediaPlayback
            javaScriptCanOpenWindowsAutomatically
            mediaPlaybackRequiresUserAction={false}
            allowsBackForwardNavigationGestures
            setSupportMultipleWindows={false}
            mixedContentMode="compatibility"
            startInLoadingState
            injectedJavaScript={DOWNLOAD_INTERCEPT_JS}
            onMessage={async (event) => {
              if (!isAllowedOrigin(event.nativeEvent?.url)) return;
              try {
                const msg = JSON.parse(event.nativeEvent.data || "{}");
                if (msg.type === "APP_READY") {
                  setWebLoaded(true);
                  return;
                }
                if (msg.type === "DOWNLOAD_FILE" && msg.dataUrl) {
                  await processBase64Download(msg);
                } else if (msg.type === "DOWNLOAD_CHUNK_START" && msg.transferId) {
                  chunkTransfersRef.current.set(msg.transferId, {
                    filename: msg.filename,
                    mimeType: msg.mimeType,
                    totalChunks: msg.totalChunks || 0,
                    chunks: [],
                  });
                  setDownloadState({ filename: msg.filename || "catalogue.pdf", progress: 0.05 });
                } else if (msg.type === "DOWNLOAD_CHUNK" && msg.transferId) {
                  const t = chunkTransfersRef.current.get(msg.transferId);
                  if (t) {
                    t.chunks[msg.index] = msg.chunk || "";
                    if (t.totalChunks > 0) {
                      setDownloadState({
                        filename: t.filename || "catalogue.pdf",
                        progress: Math.min(0.9, (msg.index + 1) / t.totalChunks),
                      });
                    }
                  }
                } else if (msg.type === "DOWNLOAD_CHUNK_END" && msg.transferId) {
                  const t = chunkTransfersRef.current.get(msg.transferId);
                  chunkTransfersRef.current.delete(msg.transferId);
                  if (t) {
                    await processBase64Download({
                      filename: t.filename,
                      mimeType: t.mimeType,
                      dataUrl: t.chunks.join(""),
                    });
                  }
                } else if (msg.type === "DOWNLOAD_URL" && msg.url) {
                  await processUrlDownload(msg);
                } else if (msg.type === "DOWNLOAD_ERROR" && msg.message) {
                  Alert.alert("Download Error", String(msg.message));
                }
              } catch (_) {}
            }}
            onShouldStartLoadWithRequest={(request) => {
              const url = request?.url || "";
              if (!url) return false;
              if (
                url.startsWith("https://catlouge.geoplanetsolution.com") ||
                url.startsWith("https://catlougeapi.geoplanetsolution.com") ||
                url.startsWith("about:blank") ||
                url.startsWith("blob:") ||
                url.startsWith("data:")
              ) {
                return true;
              }
              Linking.openURL(url).catch(() => {});
              return false;
            }}
            onFileDownload={async ({ nativeEvent }) => {
              const downloadUrl = nativeEvent?.downloadUrl;
              if (downloadUrl) {
                await processUrlDownload({ url: downloadUrl });
              }
            }}
            renderLoading={() =>
              showSplash ? null : (
                <View style={styles.loadingOverlay}>
                  <ActivityIndicator size="large" color="#1e3a2f" />
                </View>
              )
            }
            onNavigationStateChange={(navState) => setCanGoBack(navState.canGoBack)}
            onLoadEnd={() => {
              // Wait for injected DOM-ready watcher / React APP_READY postMessage before hiding splash
            }}
            onError={() => {
              setLoadError(true);
              setWebLoaded(true);
            }}
            onHttpError={(syntheticEvent) => {
              if (syntheticEvent.nativeEvent.statusCode >= 500) {
                setLoadError(true);
              }
            }}
          />
          </View>
        )}

        {/* Active Download Progress Banner */}
        {downloadState && (
          <View style={styles.downloadBanner}>
            <ActivityIndicator size="small" color="#6ee7b7" />
            <View style={{ flex: 1 }}>
              <Text style={styles.downloadBannerTitle} numberOfLines={1}>
                Preparing {downloadState.filename}
              </Text>
              <Text style={styles.downloadBannerSub}>
                {Math.round((downloadState.progress || 0) * 100)}% complete
              </Text>
            </View>
            <TouchableOpacity onPress={cancelActiveDownload} style={styles.cancelBtn}>
              <Text style={styles.cancelBtnText}>Cancel</Text>
            </TouchableOpacity>
          </View>
        )}

        {/* File Ready Action Sheet (Save to Downloads via SAF or Share/Open) */}
        <Modal
          visible={Boolean(readyFile)}
          transparent
          animationType="fade"
          onRequestClose={() => setReadyFile(null)}
        >
          <View style={styles.modalBackdrop}>
            <View style={styles.modalCard}>
              <Text style={styles.modalTitle}>File Ready</Text>
              <Text style={styles.modalFilename} numberOfLines={2}>
                {readyFile?.filename}
              </Text>
              <Text style={styles.modalHint}>
                Save directly to your Downloads folder or open/share with another app.
              </Text>

              {Platform.OS === "android" && (
                <TouchableOpacity
                  style={[styles.modalBtn, styles.modalBtnPrimary]}
                  onPress={handleSaveToDownloads}
                  disabled={savingToDevice}
                >
                  <Text style={styles.modalBtnPrimaryText}>
                    {savingToDevice ? "Saving..." : "Save to Downloads Folder"}
                  </Text>
                </TouchableOpacity>
              )}

              <TouchableOpacity
                style={[styles.modalBtn, styles.modalBtnSecondary]}
                onPress={handleShareFile}
              >
                <Text style={styles.modalBtnSecondaryText}>Share / Open File</Text>
              </TouchableOpacity>

              <TouchableOpacity
                style={styles.modalDismiss}
                onPress={() => setReadyFile(null)}
              >
                <Text style={styles.modalDismissText}>Close</Text>
              </TouchableOpacity>
            </View>
          </View>
        </Modal>
      </SafeAreaView>

      {showSplash && <AnimatedSplash opacity={fadeAnim} />}
    </SafeAreaProvider>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: "#ffffff",
  },
  webview: {
    flex: 1,
  },
  loadingOverlay: {
    ...StyleSheet.absoluteFillObject,
    backgroundColor: "#f8fafc",
    alignItems: "center",
    justifyContent: "center",
  },
  downloadBanner: {
    position: "absolute",
    bottom: 20,
    left: 14,
    right: 14,
    backgroundColor: "#12261e",
    borderRadius: 14,
    paddingHorizontal: 14,
    paddingVertical: 12,
    flexDirection: "row",
    alignItems: "center",
    gap: 12,
    elevation: 12,
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 6 },
    shadowOpacity: 0.25,
    shadowRadius: 12,
  },
  downloadBannerTitle: {
    color: "#ffffff",
    fontSize: 13.5,
    fontWeight: "700",
  },
  downloadBannerSub: {
    color: "#a7f3d0",
    fontSize: 11.5,
    marginTop: 2,
  },
  cancelBtn: {
    paddingHorizontal: 10,
    paddingVertical: 6,
    borderRadius: 8,
    backgroundColor: "rgba(255,255,255,0.12)",
  },
  cancelBtnText: {
    color: "#fca5a5",
    fontSize: 12,
    fontWeight: "700",
  },
  modalBackdrop: {
    flex: 1,
    backgroundColor: "rgba(15, 23, 42, 0.55)",
    alignItems: "center",
    justifyContent: "center",
    padding: 20,
  },
  modalCard: {
    width: "100%",
    maxWidth: 360,
    backgroundColor: "#ffffff",
    borderRadius: 18,
    padding: 20,
    elevation: 16,
  },
  modalTitle: {
    fontSize: 18,
    fontWeight: "800",
    color: "#0f172a",
  },
  modalFilename: {
    fontSize: 13.5,
    fontWeight: "700",
    color: "#1e3a2f",
    marginTop: 6,
  },
  modalHint: {
    fontSize: 12.5,
    color: "#475569",
    marginTop: 6,
    marginBottom: 16,
    lineHeight: 18,
  },
  modalBtn: {
    borderRadius: 11,
    paddingVertical: 12,
    alignItems: "center",
    marginBottom: 10,
  },
  modalBtnPrimary: {
    backgroundColor: "#1e3a2f",
  },
  modalBtnPrimaryText: {
    color: "#ffffff",
    fontSize: 14,
    fontWeight: "700",
  },
  modalBtnSecondary: {
    backgroundColor: "#ecfdf5",
    borderWidth: 1,
    borderColor: "#a7f3d0",
  },
  modalBtnSecondaryText: {
    color: "#1e3a2f",
    fontSize: 14,
    fontWeight: "700",
  },
  modalDismiss: {
    alignItems: "center",
    paddingVertical: 8,
  },
  modalDismissText: {
    color: "#64748b",
    fontSize: 13.5,
    fontWeight: "600",
  },
  splashOverlay: {
    position: "absolute",
    top: 0,
    left: 0,
    right: 0,
    bottom: 0,
    width: "100%",
    height: "100%",
    backgroundColor: "#f4faf5",
    alignItems: "center",
    justifyContent: "center",
    zIndex: 9999,
    elevation: 9999,
    overflow: "hidden",
  },
  splashFullImage: {
    width: "100%",
    height: "100%",
  },
  splashProgressWrap: {
    position: "absolute",
    bottom: 36,
    left: 0,
    right: 0,
    alignItems: "center",
  },
  progressTrack: {
    width: 170,
    height: 4,
    borderRadius: 99,
    backgroundColor: "rgba(18, 38, 30, 0.16)",
    overflow: "hidden",
  },
  progressFill: {
    height: "100%",
    borderRadius: 99,
    backgroundColor: "#1e3a2f",
  },
  errorContainer: {
    flex: 1,
    alignItems: "center",
    justifyContent: "center",
    padding: 24,
    backgroundColor: "#f8fafc",
  },
  errorTitle: {
    fontSize: 20,
    fontWeight: "800",
    color: "#0f172a",
    marginBottom: 8,
  },
  errorSubtitle: {
    fontSize: 14,
    color: "#475569",
    textAlign: "center",
    marginBottom: 20,
    lineHeight: 20,
  },
  retryButton: {
    backgroundColor: "#1e3a2f",
    paddingHorizontal: 24,
    paddingVertical: 12,
    borderRadius: 10,
  },
  retryText: {
    color: "#ffffff",
    fontSize: 15,
    fontWeight: "700",
  },
});

import React, { useEffect, useRef, useState } from "react";
import {
  ActivityIndicator,
  Animated,
  BackHandler,
  Image,
  Linking,
  PermissionsAndroid,
  Platform,
  StyleSheet,
  Text,
  TouchableOpacity,
  View,
} from "react-native";
import { StatusBar } from "expo-status-bar";
import * as SplashScreen from "expo-splash-screen";
import * as FileSystem from "expo-file-system";
import * as Sharing from "expo-sharing";
import { SafeAreaProvider, SafeAreaView } from "react-native-safe-area-context";
import { WebView } from "react-native-webview";

// Keep native splash screen visible briefly while app mounts
SplashScreen.preventAutoHideAsync().catch(() => {});

// Live website URL is configured in app.json -> expo.extra.portalUrl
const appConfig = require("./app.json");
const PORTAL_URL =
  appConfig?.expo?.extra?.portalUrl || "http://192.168.8.196:5173";

const DOWNLOAD_INTERCEPT_JS = `
(function() {
  if (window.__rnDownloadHooked) return;
  window.__rnDownloadHooked = true;

  function forwardDownload(href, filename) {
    if (!href) return false;
    if (href.startsWith('blob:') || href.startsWith('data:')) {
      fetch(href).then(function(r) { return r.blob(); }).then(function(blob) {
        var reader = new FileReader();
        reader.onloadend = function() {
          window.ReactNativeWebView && window.ReactNativeWebView.postMessage(JSON.stringify({
            type: 'DOWNLOAD_FILE',
            filename: filename || (href.includes('pdf') ? 'catalogue.pdf' : 'download.png'),
            dataUrl: reader.result
          }));
        };
        reader.readAsDataURL(blob);
      }).catch(function() {});
      return true;
    }
    return false;
  }

  var origClick = HTMLAnchorElement.prototype.click;
  HTMLAnchorElement.prototype.click = function() {
    var href = this.getAttribute('href') || this.href || '';
    var isDownload = this.hasAttribute('download') || href.startsWith('blob:') || href.startsWith('data:');
    if (isDownload && forwardDownload(href, this.getAttribute('download'))) {
      return;
    }
    return origClick.apply(this, arguments);
  };

  document.addEventListener('click', function(e) {
    var a = e.target && e.target.closest ? e.target.closest('a') : null;
    if (!a) return;
    var href = a.getAttribute('href') || a.href || '';
    var isDownload = a.hasAttribute('download') || href.startsWith('blob:') || href.startsWith('data:');
    if (isDownload && forwardDownload(href, a.getAttribute('download'))) {
      e.preventDefault();
    }
  }, true);
})();
true;
`;

export default function App() {
  const webViewRef = useRef(null);
  const [canGoBack, setCanGoBack] = useState(false);
  const [showSplash, setShowSplash] = useState(true);
  const [loadError, setLoadError] = useState(false);
  const fadeAnim = useRef(new Animated.Value(1)).current;
  const scaleAnim = useRef(new Animated.Value(0.75)).current;
  const textSlideAnim = useRef(new Animated.Value(18)).current;
  const textOpacityAnim = useRef(new Animated.Value(0)).current;
  const pulseAnim = useRef(new Animated.Value(1)).current;
  const progressAnim = useRef(new Animated.Value(0)).current;

  useEffect(() => {
    SplashScreen.hideAsync().catch(() => {});

    if (Platform.OS === "android") {
      const perms = [PermissionsAndroid.PERMISSIONS.CAMERA];
      if (Platform.Version >= 33 && PermissionsAndroid.PERMISSIONS.READ_MEDIA_IMAGES) {
        perms.push(PermissionsAndroid.PERMISSIONS.READ_MEDIA_IMAGES);
      } else {
        perms.push(PermissionsAndroid.PERMISSIONS.READ_EXTERNAL_STORAGE);
        if (Platform.Version <= 29) {
          perms.push(PermissionsAndroid.PERMISSIONS.WRITE_EXTERNAL_STORAGE);
        }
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
      Animated.timing(textSlideAnim, {
        toValue: 0,
        duration: 550,
        delay: 180,
        useNativeDriver: true,
      }),
      Animated.timing(textOpacityAnim, {
        toValue: 1,
        duration: 550,
        delay: 180,
        useNativeDriver: true,
      }),
      Animated.timing(progressAnim, {
        toValue: 1,
        duration: 1050,
        useNativeDriver: false,
      }),
    ]).start();

    Animated.loop(
      Animated.sequence([
        Animated.timing(pulseAnim, {
          toValue: 1.06,
          duration: 850,
          useNativeDriver: true,
        }),
        Animated.timing(pulseAnim, {
          toValue: 1,
          duration: 850,
          useNativeDriver: true,
        }),
      ])
    ).start();

    const timer = setTimeout(() => {
      Animated.timing(fadeAnim, {
        toValue: 0,
        duration: 350,
        useNativeDriver: true,
      }).start(() => setShowSplash(false));
    }, 1200);

    return () => clearTimeout(timer);
  }, [fadeAnim, scaleAnim, textSlideAnim, textOpacityAnim, pulseAnim, progressAnim]);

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

  return (
    <SafeAreaProvider>
      <StatusBar style={showSplash ? "light" : "dark"} />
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
              try {
                const msg = JSON.parse(event.nativeEvent.data || "{}");
                if (msg.type === "DOWNLOAD_FILE" && msg.dataUrl) {
                  const base64 = msg.dataUrl.split(",")[1];
                  if (!base64) return;
                  const safeName = (msg.filename || "catalogue.pdf").replace(/[^a-zA-Z0-9._-]/g, "_");
                  const isPdf = safeName.toLowerCase().endsWith(".pdf");
                  const fileUri = FileSystem.documentDirectory + safeName;
                  await FileSystem.writeAsStringAsync(fileUri, base64, {
                    encoding: FileSystem.EncodingType.Base64,
                  });
                  if (await Sharing.isAvailableAsync()) {
                    await Sharing.shareAsync(fileUri, {
                      mimeType: isPdf ? "application/pdf" : "image/png",
                      dialogTitle: `Save or Share ${safeName}`,
                      UTI: isPdf ? "com.adobe.pdf" : "public.png",
                    });
                  }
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
              if (!downloadUrl) return;
              try {
                const rawName = downloadUrl.split("/").pop()?.split("?")[0] || "catalogue.pdf";
                const safeName = rawName.replace(/[^a-zA-Z0-9._-]/g, "_");
                const fileUri = FileSystem.documentDirectory + safeName;
                const { uri } = await FileSystem.downloadAsync(downloadUrl, fileUri);
                if (await Sharing.isAvailableAsync()) {
                  await Sharing.shareAsync(uri);
                }
              } catch (_) {
                Linking.openURL(downloadUrl).catch(() => {});
              }
            }}
            renderLoading={() => (
              <View style={styles.loadingOverlay}>
                <ActivityIndicator size="large" color="#1e3a2f" />
              </View>
            )}
            onNavigationStateChange={(navState) => setCanGoBack(navState.canGoBack)}
            onError={() => setLoadError(true)}
            onHttpError={(syntheticEvent) => {
              if (syntheticEvent.nativeEvent.statusCode >= 500) {
                setLoadError(true);
              }
            }}
          />
        )}
      </SafeAreaView>

      {showSplash && (
        <Animated.View style={[styles.splashOverlay, { opacity: fadeAnim }]}>
          <View style={styles.glowTopRight} />
          <View style={styles.glowBottomLeft} />

          <Animated.View
            style={[
              styles.splashCenter,
              { transform: [{ scale: scaleAnim }] },
            ]}
          >
            <Animated.View
              style={[
                styles.splashBadgeOuter,
                { transform: [{ scale: pulseAnim }] },
              ]}
            >
              <View style={styles.splashBadge}>
                <Image
                  source={require("./assets/icon.png")}
                  style={styles.splashBadgeImage}
                  resizeMode="cover"
                />
              </View>
            </Animated.View>

            <Animated.View
              style={{
                alignItems: "center",
                opacity: textOpacityAnim,
                transform: [{ translateY: textSlideAnim }],
              }}
            >
              <Text style={styles.splashTitle}>Catalogue Builder</Text>
              <Text style={styles.splashSubtitle}>
                DIGITAL STOREFRONTS & PDF STUDIO
              </Text>
            </Animated.View>

            <View style={styles.progressTrack}>
              <Animated.View
                style={[
                  styles.progressFill,
                  {
                    width: progressAnim.interpolate({
                      inputRange: [0, 1],
                      outputRange: ["0%", "100%"],
                    }),
                  },
                ]}
              />
            </View>
          </Animated.View>

          <View style={styles.splashFooter}>
            <Text style={styles.splashFooterText}>
              ODOP • ONE DISTRICT ONE PRODUCT
            </Text>
          </View>
        </Animated.View>
      )}
    </SafeAreaProvider>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: "#f8fafc",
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
  splashOverlay: {
    position: "absolute",
    top: 0,
    left: 0,
    right: 0,
    bottom: 0,
    width: "100%",
    height: "100%",
    backgroundColor: "#12261e",
    alignItems: "center",
    justifyContent: "center",
    padding: 24,
    zIndex: 9999,
    elevation: 9999,
    overflow: "hidden",
  },
  glowTopRight: {
    position: "absolute",
    top: -90,
    right: -80,
    width: 260,
    height: 260,
    borderRadius: 130,
    backgroundColor: "rgba(52, 211, 153, 0.14)",
  },
  glowBottomLeft: {
    position: "absolute",
    bottom: -100,
    left: -90,
    width: 280,
    height: 280,
    borderRadius: 140,
    backgroundColor: "rgba(251, 191, 36, 0.10)",
  },
  splashCenter: {
    alignItems: "center",
    width: "100%",
  },
  splashBadgeOuter: {
    padding: 8,
    borderRadius: 28,
    backgroundColor: "rgba(110, 231, 183, 0.12)",
    borderWidth: 1,
    borderColor: "rgba(110, 231, 183, 0.28)",
    marginBottom: 22,
  },
  splashBadge: {
    width: 82,
    height: 82,
    borderRadius: 22,
    backgroundColor: "#1e4637",
    borderWidth: 2,
    borderColor: "#6ee7b7",
    alignItems: "center",
    justifyContent: "center",
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 10 },
    shadowOpacity: 0.35,
    shadowRadius: 16,
    elevation: 10,
  },
  splashBadgeImage: {
    width: "100%",
    height: "100%",
    borderRadius: 22,
  },
  splashBadgeText: {
    color: "#ffffff",
    fontSize: 30,
    fontWeight: "900",
    letterSpacing: 1.5,
  },
  splashTitle: {
    color: "#ffffff",
    fontSize: 27,
    fontWeight: "800",
    letterSpacing: 0.5,
  },
  splashSubtitle: {
    color: "#a7f3d0",
    fontSize: 11.5,
    fontWeight: "700",
    letterSpacing: 1.8,
    marginTop: 8,
    textAlign: "center",
  },
  progressTrack: {
    width: 170,
    height: 4,
    borderRadius: 99,
    backgroundColor: "rgba(255, 255, 255, 0.14)",
    marginTop: 32,
    overflow: "hidden",
  },
  progressFill: {
    height: "100%",
    borderRadius: 99,
    backgroundColor: "#6ee7b7",
  },
  splashFooter: {
    position: "absolute",
    bottom: 34,
    paddingHorizontal: 14,
    paddingVertical: 6,
    borderRadius: 99,
    backgroundColor: "rgba(255, 255, 255, 0.06)",
    borderWidth: 1,
    borderColor: "rgba(255, 255, 255, 0.12)",
  },
  splashFooterText: {
    color: "#d1fae5",
    fontSize: 10.5,
    fontWeight: "700",
    letterSpacing: 1.4,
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

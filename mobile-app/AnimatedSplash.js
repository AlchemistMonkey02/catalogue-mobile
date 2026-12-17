import React, { useEffect, useRef } from "react";
import { Animated, Easing, Image, StyleSheet, Text, useWindowDimensions, View } from "react-native";

export default function AnimatedSplash({ opacity }) {
  const { width, height } = useWindowDimensions();
  const logoScale = useRef(new Animated.Value(0.86)).current;
  const logoOpacity = useRef(new Animated.Value(0)).current;
  const textTranslate = useRef(new Animated.Value(14)).current;
  const textOpacity = useRef(new Animated.Value(0)).current;
  const dot1 = useRef(new Animated.Value(0)).current;
  const dot2 = useRef(new Animated.Value(0)).current;
  const dot3 = useRef(new Animated.Value(0)).current;
  const pulseAnim = useRef(new Animated.Value(0.6)).current;

  useEffect(() => {
    Animated.parallel([
      Animated.spring(logoScale, {
        toValue: 1,
        friction: 7,
        tension: 60,
        useNativeDriver: true,
      }),
      Animated.timing(logoOpacity, {
        toValue: 1,
        duration: 420,
        easing: Easing.out(Easing.cubic),
        useNativeDriver: true,
      }),
      Animated.timing(textOpacity, {
        toValue: 1,
        duration: 500,
        delay: 140,
        easing: Easing.out(Easing.cubic),
        useNativeDriver: true,
      }),
      Animated.timing(textTranslate, {
        toValue: 0,
        duration: 500,
        delay: 140,
        easing: Easing.out(Easing.cubic),
        useNativeDriver: true,
      }),
    ]).start();

    const makeBounce = (val, delay) =>
      Animated.loop(
        Animated.sequence([
          Animated.delay(delay),
          Animated.timing(val, {
            toValue: 1,
            duration: 280,
            easing: Easing.out(Easing.quad),
            useNativeDriver: true,
          }),
          Animated.timing(val, {
            toValue: 0,
            duration: 280,
            easing: Easing.in(Easing.quad),
            useNativeDriver: true,
          }),
          Animated.delay(360 - delay),
        ])
      );

    const dotLoops = [
      makeBounce(dot1, 0),
      makeBounce(dot2, 140),
      makeBounce(dot3, 280),
    ];

    const pulseLoop = Animated.loop(
      Animated.sequence([
        Animated.timing(pulseAnim, {
          toValue: 1,
          duration: 1100,
          easing: Easing.inOut(Easing.ease),
          useNativeDriver: true,
        }),
        Animated.timing(pulseAnim, {
          toValue: 0.55,
          duration: 1100,
          easing: Easing.inOut(Easing.ease),
          useNativeDriver: true,
        }),
      ])
    );

    dotLoops.forEach((l) => l.start());
    pulseLoop.start();

    return () => {
      dotLoops.forEach((l) => l.stop());
      pulseLoop.stop();
    };
  }, [dot1, dot2, dot3, logoOpacity, logoScale, pulseAnim, textOpacity, textTranslate]);

  const dotStyle = (val) => ({
    transform: [
      {
        translateY: val.interpolate({
          inputRange: [0, 1],
          outputRange: [0, -10],
        }),
      },
      {
        scale: val.interpolate({
          inputRange: [0, 1],
          outputRange: [0.9, 1.2],
        }),
      },
    ],
    opacity: val.interpolate({
      inputRange: [0, 1],
      outputRange: [0.45, 1],
    }),
  });

  return (
    <Animated.View style={[styles.container, { opacity, width, height }]}>
      {/* Ambient full-screen background accents */}
      <View style={styles.orbTop} />
      <View style={styles.orbBottom} />

      {/* Center Brand Lockup */}
      <View style={styles.centerWrap}>
        <Animated.View
          style={[
            styles.logoCard,
            {
              opacity: logoOpacity,
              transform: [{ scale: logoScale }],
            },
          ]}
        >
          <Image
            source={require("./assets/icon.png")}
            resizeMode="cover"
            style={styles.logoImage}
          />
        </Animated.View>

        <Animated.View
          style={[
            styles.textBlock,
            {
              opacity: textOpacity,
              transform: [{ translateY: textTranslate }],
            },
          ]}
        >
          <View style={styles.pill}>
            <Text style={styles.pillText}>PRO CATALOGUE STUDIO</Text>
          </View>
          <Text style={styles.title}>Catalogue Builder</Text>
          <Text style={styles.subtitle}>
            Digital Catalogues • Instant PDF • QR Profiles
          </Text>
        </Animated.View>
      </View>

      {/* Bottom Bouncing Dots Loader */}
      <View style={styles.footer}>
        <View style={styles.dotsRow}>
          <Animated.View style={[styles.dot, dotStyle(dot1)]} />
          <Animated.View style={[styles.dot, dotStyle(dot2)]} />
          <Animated.View style={[styles.dot, dotStyle(dot3)]} />
        </View>
        <Animated.Text style={[styles.loadingText, { opacity: pulseAnim }]}>
          Loading your studio...
        </Animated.Text>
      </View>
    </Animated.View>
  );
}

const styles = StyleSheet.create({
  container: {
    ...StyleSheet.absoluteFillObject,
    backgroundColor: "#0e2218",
    zIndex: 999,
    elevation: 999,
    justifyContent: "space-between",
    alignItems: "center",
    paddingHorizontal: 28,
    paddingTop: 64,
    paddingBottom: 52,
    overflow: "hidden",
  },
  orbTop: {
    position: "absolute",
    top: -110,
    right: -80,
    width: 300,
    height: 300,
    borderRadius: 150,
    backgroundColor: "rgba(34, 197, 94, 0.12)",
  },
  orbBottom: {
    position: "absolute",
    bottom: -120,
    left: -90,
    width: 320,
    height: 320,
    borderRadius: 160,
    backgroundColor: "rgba(197, 160, 89, 0.12)",
  },
  centerWrap: {
    flex: 1,
    alignItems: "center",
    justifyContent: "center",
    width: "100%",
  },
  logoCard: {
    width: 108,
    height: 108,
    borderRadius: 26,
    backgroundColor: "#163324",
    padding: 6,
    borderWidth: 1.5,
    borderColor: "rgba(197, 160, 89, 0.55)",
    shadowColor: "#000000",
    shadowOffset: { width: 0, height: 14 },
    shadowOpacity: 0.4,
    shadowRadius: 22,
    elevation: 14,
    marginBottom: 24,
  },
  logoImage: {
    width: "100%",
    height: "100%",
    borderRadius: 20,
  },
  textBlock: {
    alignItems: "center",
  },
  pill: {
    paddingHorizontal: 12,
    paddingVertical: 5,
    borderRadius: 999,
    backgroundColor: "rgba(197, 160, 89, 0.16)",
    borderWidth: 1,
    borderColor: "rgba(197, 160, 89, 0.4)",
    marginBottom: 12,
  },
  pillText: {
    color: "#e6c782",
    fontSize: 10.5,
    fontWeight: "700",
    letterSpacing: 1.6,
  },
  title: {
    color: "#ffffff",
    fontSize: 28,
    fontWeight: "800",
    letterSpacing: 0.4,
    textAlign: "center",
  },
  subtitle: {
    color: "rgba(226, 232, 240, 0.78)",
    fontSize: 13.5,
    fontWeight: "500",
    marginTop: 8,
    textAlign: "center",
  },
  footer: {
    width: "100%",
    alignItems: "center",
  },
  dotsRow: {
    flexDirection: "row",
    alignItems: "center",
    justifyContent: "center",
    gap: 10,
    height: 24,
    marginBottom: 10,
  },
  dot: {
    width: 10,
    height: 10,
    borderRadius: 5,
    backgroundColor: "#d4af37",
  },
  loadingText: {
    color: "rgba(226, 232, 240, 0.75)",
    fontSize: 12.5,
    fontWeight: "600",
    letterSpacing: 0.3,
  },
});

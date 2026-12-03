import React, { useEffect, useRef } from "react";
import {
  Animated,
  Dimensions,
  Easing,
  StyleSheet,
  Text,
  View,
} from "react-native";

const { width: SCREEN_W, height: SCREEN_H } = Dimensions.get("window");

// Responsive scale helper based on a 390pt reference width
const S = Math.min(SCREEN_W / 390, 1.25);

const AWNING_STRIPES = [0, 1, 2, 3, 4, 5, 6];

export default function AnimatedSplash({ opacity }) {
  // Entrance animations
  const heroScale = useRef(new Animated.Value(0.82)).current;
  const heroOpacity = useRef(new Animated.Value(0)).current;
  const awningDrop = useRef(new Animated.Value(-18)).current;
  const logoOpacity = useRef(new Animated.Value(0)).current;
  const logoSlide = useRef(new Animated.Value(22)).current;
  const taglineOpacity = useRef(new Animated.Value(0)).current;
  const taglineSlide = useRef(new Animated.Value(16)).current;

  // Continuous loop animations
  const floatAnim = useRef(new Animated.Value(0)).current;
  const fanAnim = useRef(new Animated.Value(0)).current;
  const planeAnim = useRef(new Animated.Value(0)).current;
  const dot1 = useRef(new Animated.Value(0)).current;
  const dot2 = useRef(new Animated.Value(0)).current;
  const dot3 = useRef(new Animated.Value(0)).current;

  useEffect(() => {
    // 1. Staggered entrance
    Animated.sequence([
      Animated.parallel([
        Animated.spring(heroScale, {
          toValue: 1,
          friction: 6,
          tension: 60,
          useNativeDriver: true,
        }),
        Animated.timing(heroOpacity, {
          toValue: 1,
          duration: 450,
          easing: Easing.out(Easing.cubic),
          useNativeDriver: true,
        }),
        Animated.spring(awningDrop, {
          toValue: 0,
          friction: 5,
          tension: 75,
          useNativeDriver: true,
        }),
      ]),
      Animated.parallel([
        Animated.timing(logoOpacity, {
          toValue: 1,
          duration: 420,
          easing: Easing.out(Easing.cubic),
          useNativeDriver: true,
        }),
        Animated.spring(logoSlide, {
          toValue: 0,
          friction: 7,
          tension: 65,
          useNativeDriver: true,
        }),
      ]),
      Animated.parallel([
        Animated.timing(taglineOpacity, {
          toValue: 1,
          duration: 380,
          easing: Easing.out(Easing.cubic),
          useNativeDriver: true,
        }),
        Animated.timing(taglineSlide, {
          toValue: 0,
          duration: 380,
          easing: Easing.out(Easing.cubic),
          useNativeDriver: true,
        }),
      ]),
    ]).start();

    // 2. Gentle phone float loop
    const floatLoop = Animated.loop(
      Animated.sequence([
        Animated.timing(floatAnim, {
          toValue: 1,
          duration: 2000,
          easing: Easing.inOut(Easing.sin),
          useNativeDriver: true,
        }),
        Animated.timing(floatAnim, {
          toValue: 0,
          duration: 2000,
          easing: Easing.inOut(Easing.sin),
          useNativeDriver: true,
        }),
      ])
    );

    // 3. Catalogue pages fanning loop
    const fanLoop = Animated.loop(
      Animated.sequence([
        Animated.timing(fanAnim, {
          toValue: 1,
          duration: 2400,
          easing: Easing.inOut(Easing.sin),
          useNativeDriver: true,
        }),
        Animated.timing(fanAnim, {
          toValue: 0,
          duration: 2400,
          easing: Easing.inOut(Easing.sin),
          useNativeDriver: true,
        }),
      ])
    );

    // 4. Paper-plane glide loop
    const planeLoop = Animated.loop(
      Animated.sequence([
        Animated.timing(planeAnim, {
          toValue: 1,
          duration: 1800,
          easing: Easing.inOut(Easing.sin),
          useNativeDriver: true,
        }),
        Animated.timing(planeAnim, {
          toValue: 0,
          duration: 1800,
          easing: Easing.inOut(Easing.sin),
          useNativeDriver: true,
        }),
      ])
    );

    // 5. Staggered 3-dot wave pulse
    const makeDotLoop = (val, delay) =>
      Animated.loop(
        Animated.sequence([
          Animated.delay(delay),
          Animated.timing(val, {
            toValue: 1,
            duration: 380,
            easing: Easing.out(Easing.quad),
            useNativeDriver: true,
          }),
          Animated.timing(val, {
            toValue: 0,
            duration: 380,
            easing: Easing.in(Easing.quad),
            useNativeDriver: true,
          }),
          Animated.delay(Math.max(0, 600 - delay)),
        ])
      );

    const d1 = makeDotLoop(dot1, 0);
    const d2 = makeDotLoop(dot2, 180);
    const d3 = makeDotLoop(dot3, 360);

    floatLoop.start();
    fanLoop.start();
    planeLoop.start();
    d1.start();
    d2.start();
    d3.start();

    return () => {
      floatLoop.stop();
      fanLoop.stop();
      planeLoop.stop();
      d1.stop();
      d2.stop();
      d3.stop();
    };
  }, [
    awningDrop,
    dot1,
    dot2,
    dot3,
    fanAnim,
    floatAnim,
    heroOpacity,
    heroScale,
    logoOpacity,
    logoSlide,
    planeAnim,
    taglineOpacity,
    taglineSlide,
  ]);

  const phoneTranslateY = floatAnim.interpolate({
    inputRange: [0, 1],
    outputRange: [0, -8 * S],
  });

  const leftPageRotate = fanAnim.interpolate({
    inputRange: [0, 1],
    outputRange: ["-7deg", "-12deg"],
  });
  const leftPageTranslateX = fanAnim.interpolate({
    inputRange: [0, 1],
    outputRange: [0, -6 * S],
  });

  const rightPageRotate = fanAnim.interpolate({
    inputRange: [0, 1],
    outputRange: ["7deg", "12deg"],
  });
  const rightPageTranslateX = fanAnim.interpolate({
    inputRange: [0, 1],
    outputRange: [0, 6 * S],
  });

  const planeTranslateX = planeAnim.interpolate({
    inputRange: [0, 1],
    outputRange: [-6 * S, 8 * S],
  });
  const planeTranslateY = planeAnim.interpolate({
    inputRange: [0, 1],
    outputRange: [4 * S, -7 * S],
  });
  const planeRotate = planeAnim.interpolate({
    inputRange: [0, 1],
    outputRange: ["-8deg", "6deg"],
  });

  const renderDot = (anim, color) => {
    const scale = anim.interpolate({
      inputRange: [0, 1],
      outputRange: [0.85, 1.35],
    });
    const translateY = anim.interpolate({
      inputRange: [0, 1],
      outputRange: [0, -5 * S],
    });
    const dotOpacity = anim.interpolate({
      inputRange: [0, 1],
      outputRange: [0.45, 1],
    });
    return (
      <Animated.View
        style={[
          styles.dot,
          {
            backgroundColor: color,
            opacity: dotOpacity,
            transform: [{ scale }, { translateY }],
          },
        ]}
      />
    );
  };

  return (
    <Animated.View style={[styles.container, { opacity }]}>
      {/* Top-Left Green Wave Curves */}
      <View style={styles.topWaveWrap} pointerEvents="none">
        <View style={styles.topWaveBack} />
        <View style={styles.topWaveMid} />
        <View style={styles.topWaveFront} />
      </View>

      {/* Center Content */}
      <View style={styles.centerContent}>
        {/* HERO ILLUSTRATION */}
        <Animated.View
          style={[
            styles.heroWrap,
            {
              opacity: heroOpacity,
              transform: [{ scale: heroScale }, { translateY: phoneTranslateY }],
            },
          ]}
        >
          {/* Left Fanning Catalogue Pages */}
          <Animated.View
            style={[
              styles.sidePage,
              styles.sidePageBackLeft,
              {
                transform: [
                  { rotate: "-14deg" },
                  { translateX: leftPageTranslateX },
                ],
              },
            ]}
          />
          <Animated.View
            style={[
              styles.sidePage,
              styles.sidePageLeft,
              {
                transform: [
                  { rotate: leftPageRotate },
                  { translateX: leftPageTranslateX },
                ],
              },
            ]}
          >
            {/* Handbag icon placeholder */}
            <View style={styles.handbagWrap}>
              <View style={styles.handbagHandle} />
              <View style={styles.handbagBody} />
            </View>
            <View style={styles.miniLine} />
            <View style={[styles.miniLine, { width: "55%" }]} />
            <View style={styles.miniGreenPill} />
          </Animated.View>

          {/* Right Fanning Catalogue Pages */}
          <Animated.View
            style={[
              styles.sidePage,
              styles.sidePageBackRight,
              {
                transform: [
                  { rotate: "14deg" },
                  { translateX: rightPageTranslateX },
                ],
              },
            ]}
          />
          <Animated.View
            style={[
              styles.sidePage,
              styles.sidePageRight,
              {
                transform: [
                  { rotate: rightPageRotate },
                  { translateX: rightPageTranslateX },
                ],
              },
            ]}
          >
            {/* Green Shirt icon */}
            <View style={styles.shirtWrap}>
              <View style={styles.shirtBody} />
              <View style={styles.shirtSleeveLeft} />
              <View style={styles.shirtSleeveRight} />
            </View>
            <View style={styles.miniLine} />
            <View style={[styles.miniLine, { width: "60%" }]} />
            <View style={styles.miniGreenPill} />
          </Animated.View>

          {/* Smartphone Frame */}
          <View style={styles.phoneFrame}>
            {/* Speaker Notch */}
            <View style={styles.phoneNotch} />

            {/* Phone Screen */}
            <View style={styles.phoneScreen}>
              {/* Storefront Awning */}
              <Animated.View
                style={[
                  styles.awningWrap,
                  { transform: [{ translateY: awningDrop }] },
                ]}
              >
                <View style={styles.awningTopBar}>
                  {AWNING_STRIPES.map((i) => (
                    <View
                      key={i}
                      style={[
                        styles.awningStripe,
                        i % 2 === 0 ? styles.awningGreen : styles.awningWhite,
                      ]}
                    />
                  ))}
                </View>
                <View style={styles.awningScallops}>
                  {AWNING_STRIPES.map((i) => (
                    <View
                      key={i}
                      style={[
                        styles.scallop,
                        i % 2 === 0 ? styles.awningGreen : styles.awningWhite,
                      ]}
                    />
                  ))}
                </View>
              </Animated.View>

              {/* Inner Catalogue Card */}
              <View style={styles.innerCard}>
                <View style={styles.innerTopRow}>
                  {/* Green Armchair */}
                  <View style={styles.chairBox}>
                    <View style={styles.chairBack} />
                    <View style={styles.chairSeat} />
                    <View style={styles.chairLegs}>
                      <View style={styles.chairLeg} />
                      <View style={styles.chairLeg} />
                    </View>
                  </View>
                  {/* Product Lines + CTA */}
                  <View style={styles.innerLinesCol}>
                    <View style={styles.innerLine} />
                    <View style={[styles.innerLine, { width: "80%" }]} />
                    <View style={[styles.innerLine, { width: "65%" }]} />
                    <View style={styles.innerCtaPill} />
                  </View>
                </View>

                {/* 3 Mini Product Thumbnails */}
                <View style={styles.thumbRow}>
                  <View style={styles.thumbBox}>
                    <View style={styles.thumbDotDark} />
                  </View>
                  <View style={styles.thumbBox}>
                    <View style={styles.thumbLamp} />
                  </View>
                  <View style={styles.thumbBox}>
                    <View style={styles.thumbPlant} />
                  </View>
                </View>

                {/* Curled corner */}
                <View style={styles.pageCurl} />
              </View>

              {/* Phone Pagination Dots */}
              <View style={styles.phoneDots}>
                <View style={[styles.phoneDot, styles.phoneDotActive]} />
                <View style={styles.phoneDot} />
                <View style={styles.phoneDot} />
              </View>
            </View>
          </View>

          {/* Orbiting Green Ribbon + Paper-Plane */}
          <View style={styles.orbitWrap} pointerEvents="none">
            <View style={styles.orbitArc} />
            <Animated.View
              style={[
                styles.paperPlaneWrap,
                {
                  transform: [
                    { translateX: planeTranslateX },
                    { translateY: planeTranslateY },
                    { rotate: planeRotate },
                  ],
                },
              ]}
            >
              <View style={styles.planeWingTop} />
              <View style={styles.planeWingBottom} />
            </Animated.View>
          </View>
        </Animated.View>

        {/* BRAND LOGO: Open Book + Shopping Bag + "Catalogue Builder" */}
        <Animated.View
          style={[
            styles.logoRow,
            {
              opacity: logoOpacity,
              transform: [{ translateY: logoSlide }],
            },
          ]}
        >
          {/* Book + Bag Icon */}
          <View style={styles.bookIcon}>
            <View style={styles.bookPageLeft}>
              <View style={styles.bagHandle} />
              <View style={styles.bagBody} />
            </View>
            <View style={styles.bookPageRight}>
              <View style={styles.bookLine} />
              <View style={styles.bookLine} />
              <View style={[styles.bookLine, { width: "70%" }]} />
            </View>
          </View>

          {/* Wordmark */}
          <View style={styles.wordmarkWrap}>
            <Text style={styles.wordmarkTop}>Catalogue</Text>
            <Text style={styles.wordmarkBottom}>Builder</Text>
            <View style={styles.wordmarkUnderline} />
          </View>
        </Animated.View>

        {/* TAGLINE */}
        <Animated.View
          style={[
            styles.taglineWrap,
            {
              opacity: taglineOpacity,
              transform: [{ translateY: taglineSlide }],
            },
          ]}
        >
          <Text style={styles.taglinePrimary}>
            Create{"   "}•{"   "}Customize{"   "}•{"   "}Share
          </Text>
          <View style={styles.taglineSubRow}>
            <View style={styles.taglineRule} />
            <Text style={styles.taglineSecondary}>Product Catalogues</Text>
            <View style={styles.taglineRule} />
          </View>
        </Animated.View>

        {/* 3 ANIMATED LOADING DOTS */}
        <View style={styles.dotsRow}>
          {renderDot(dot1, "#102e1c")}
          {renderDot(dot2, "#1b8a38")}
          {renderDot(dot3, "#9fd4a7")}
        </View>
      </View>

      {/* Bottom Misty Pine Hills & Waves */}
      <View style={styles.bottomSceneWrap} pointerEvents="none">
        {/* Pine Tree Silhouettes (Left & Right) */}
        <View style={[styles.pineCluster, { left: 10 * S }]}>
          <View style={[styles.pineTree, { height: 54 * S, opacity: 0.45 }]} />
          <View style={[styles.pineTree, { height: 38 * S, opacity: 0.35 }]} />
          <View style={[styles.pineTree, { height: 28 * S, opacity: 0.25 }]} />
        </View>
        <View style={[styles.pineCluster, { right: 10 * S }]}>
          <View style={[styles.pineTree, { height: 30 * S, opacity: 0.25 }]} />
          <View style={[styles.pineTree, { height: 42 * S, opacity: 0.38 }]} />
          <View style={[styles.pineTree, { height: 56 * S, opacity: 0.48 }]} />
        </View>

        {/* Rolling Green Hills */}
        <View style={styles.bottomHillBack} />
        <View style={styles.bottomHillMid} />
        <View style={styles.bottomHillFront} />
      </View>
    </Animated.View>
  );
}

const styles = StyleSheet.create({
  container: {
    position: "absolute",
    top: 0,
    left: 0,
    right: 0,
    bottom: 0,
    width: "100%",
    height: "100%",
    backgroundColor: "#f4faf5",
    justifyContent: "center",
    alignItems: "center",
    overflow: "hidden",
    zIndex: 9999,
    elevation: 9999,
  },
  // Top-left wave
  topWaveWrap: {
    position: "absolute",
    top: 0,
    left: 0,
    width: SCREEN_W * 0.85,
    height: SCREEN_H * 0.22,
  },
  topWaveBack: {
    position: "absolute",
    top: -SCREEN_H * 0.14,
    left: -SCREEN_W * 0.18,
    width: SCREEN_W * 0.95,
    height: SCREEN_H * 0.28,
    backgroundColor: "#14532d",
    borderBottomRightRadius: 220 * S,
    transform: [{ rotate: "-10deg" }],
  },
  topWaveMid: {
    position: "absolute",
    top: -SCREEN_H * 0.16,
    left: -SCREEN_W * 0.12,
    width: SCREEN_W * 0.88,
    height: SCREEN_H * 0.25,
    backgroundColor: "#1f7a38",
    borderBottomRightRadius: 200 * S,
    transform: [{ rotate: "-14deg" }],
  },
  topWaveFront: {
    position: "absolute",
    top: -SCREEN_H * 0.18,
    left: -SCREEN_W * 0.2,
    width: SCREEN_W * 0.72,
    height: SCREEN_H * 0.23,
    backgroundColor: "#4fb353",
    opacity: 0.35,
    borderBottomRightRadius: 180 * S,
    transform: [{ rotate: "-8deg" }],
  },

  centerContent: {
    alignItems: "center",
    justifyContent: "center",
    paddingBottom: 30 * S,
    zIndex: 10,
  },

  // Hero
  heroWrap: {
    width: 280 * S,
    height: 250 * S,
    alignItems: "center",
    justifyContent: "center",
    marginBottom: 14 * S,
  },
  sidePage: {
    position: "absolute",
    width: 82 * S,
    height: 112 * S,
    backgroundColor: "#ffffff",
    borderRadius: 8 * S,
    borderWidth: 1,
    borderColor: "#d8ead9",
    padding: 8 * S,
    shadowColor: "#102e1c",
    shadowOpacity: 0.1,
    shadowRadius: 8,
    shadowOffset: { width: 0, height: 4 },
    elevation: 3,
  },
  sidePageBackLeft: {
    left: 24 * S,
    top: 56 * S,
    backgroundColor: "#b6d7b9",
    borderColor: "#9cc5a0",
  },
  sidePageLeft: {
    left: 34 * S,
    top: 52 * S,
    alignItems: "center",
  },
  sidePageBackRight: {
    right: 24 * S,
    top: 56 * S,
    backgroundColor: "#b6d7b9",
    borderColor: "#9cc5a0",
  },
  sidePageRight: {
    right: 34 * S,
    top: 52 * S,
    alignItems: "center",
  },
  handbagWrap: {
    alignItems: "center",
    marginTop: 4 * S,
    marginBottom: 8 * S,
  },
  handbagHandle: {
    width: 14 * S,
    height: 8 * S,
    borderTopLeftRadius: 7 * S,
    borderTopRightRadius: 7 * S,
    borderWidth: 2,
    borderBottomWidth: 0,
    borderColor: "#8b5a2b",
  },
  handbagBody: {
    width: 28 * S,
    height: 22 * S,
    borderRadius: 4 * S,
    backgroundColor: "#b46b2a",
  },
  shirtWrap: {
    width: 34 * S,
    height: 30 * S,
    alignItems: "center",
    justifyContent: "center",
    marginTop: 4 * S,
    marginBottom: 8 * S,
  },
  shirtBody: {
    width: 22 * S,
    height: 26 * S,
    backgroundColor: "#146c2e",
    borderRadius: 3 * S,
  },
  shirtSleeveLeft: {
    position: "absolute",
    left: 0,
    top: 2 * S,
    width: 10 * S,
    height: 12 * S,
    backgroundColor: "#146c2e",
    borderRadius: 2 * S,
    transform: [{ rotate: "20deg" }],
  },
  shirtSleeveRight: {
    position: "absolute",
    right: 0,
    top: 2 * S,
    width: 10 * S,
    height: 12 * S,
    backgroundColor: "#146c2e",
    borderRadius: 2 * S,
    transform: [{ rotate: "-20deg" }],
  },
  miniLine: {
    width: "80%",
    height: 4 * S,
    borderRadius: 2 * S,
    backgroundColor: "#d9e4da",
    marginBottom: 5 * S,
  },
  miniGreenPill: {
    width: "45%",
    height: 6 * S,
    borderRadius: 3 * S,
    backgroundColor: "#3e7d4b",
    marginTop: 4 * S,
  },

  // Phone
  phoneFrame: {
    width: 128 * S,
    height: 224 * S,
    borderRadius: 20 * S,
    backgroundColor: "#102e1c",
    padding: 5 * S,
    shadowColor: "#0c2818",
    shadowOpacity: 0.25,
    shadowRadius: 16,
    shadowOffset: { width: 0, height: 10 },
    elevation: 10,
    zIndex: 4,
  },
  phoneNotch: {
    position: "absolute",
    top: 6 * S,
    alignSelf: "center",
    width: 34 * S,
    height: 6 * S,
    borderRadius: 3 * S,
    backgroundColor: "#102e1c",
    zIndex: 6,
  },
  phoneScreen: {
    flex: 1,
    backgroundColor: "#f2f8f3",
    borderRadius: 15 * S,
    overflow: "hidden",
    alignItems: "center",
  },
  awningWrap: {
    width: "110%",
    zIndex: 5,
  },
  awningTopBar: {
    flexDirection: "row",
    height: 26 * S,
  },
  awningStripe: {
    flex: 1,
  },
  awningGreen: {
    backgroundColor: "#1c7c36",
  },
  awningWhite: {
    backgroundColor: "#ffffff",
  },
  awningScallops: {
    flexDirection: "row",
    height: 10 * S,
  },
  scallop: {
    flex: 1,
    borderBottomLeftRadius: 10 * S,
    borderBottomRightRadius: 10 * S,
  },

  innerCard: {
    width: "86%",
    backgroundColor: "#ffffff",
    borderRadius: 8 * S,
    padding: 8 * S,
    marginTop: 10 * S,
    borderWidth: 1,
    borderColor: "#e2ede3",
    shadowColor: "#102e1c",
    shadowOpacity: 0.08,
    shadowRadius: 6,
    shadowOffset: { width: 0, height: 3 },
    elevation: 3,
  },
  innerTopRow: {
    flexDirection: "row",
    alignItems: "center",
    gap: 8 * S,
  },
  chairBox: {
    width: 44 * S,
    height: 46 * S,
    backgroundColor: "#f5f9f5",
    borderRadius: 6 * S,
    alignItems: "center",
    justifyContent: "center",
  },
  chairBack: {
    width: 24 * S,
    height: 16 * S,
    backgroundColor: "#166c2e",
    borderTopLeftRadius: 6 * S,
    borderTopRightRadius: 6 * S,
  },
  chairSeat: {
    width: 28 * S,
    height: 8 * S,
    backgroundColor: "#1e873b",
    borderRadius: 3 * S,
  },
  chairLegs: {
    width: 22 * S,
    flexDirection: "row",
    justifyContent: "space-between",
  },
  chairLeg: {
    width: 3 * S,
    height: 6 * S,
    backgroundColor: "#8b5a2b",
  },
  innerLinesCol: {
    flex: 1,
  },
  innerLine: {
    width: "100%",
    height: 4 * S,
    borderRadius: 2 * S,
    backgroundColor: "#d5dfd6",
    marginBottom: 4 * S,
  },
  innerCtaPill: {
    width: "65%",
    height: 7 * S,
    borderRadius: 3.5 * S,
    backgroundColor: "#467a52",
    marginTop: 2 * S,
  },
  thumbRow: {
    flexDirection: "row",
    justifyContent: "space-between",
    marginTop: 10 * S,
  },
  thumbBox: {
    width: 26 * S,
    height: 24 * S,
    borderRadius: 4 * S,
    backgroundColor: "#f3f7f4",
    alignItems: "center",
    justifyContent: "center",
  },
  thumbDotDark: {
    width: 12 * S,
    height: 12 * S,
    borderRadius: 6 * S,
    borderWidth: 2,
    borderColor: "#233629",
  },
  thumbLamp: {
    width: 10 * S,
    height: 12 * S,
    backgroundColor: "#e6a23c",
    borderTopLeftRadius: 4 * S,
    borderTopRightRadius: 4 * S,
  },
  thumbPlant: {
    width: 10 * S,
    height: 12 * S,
    backgroundColor: "#248f3d",
    borderRadius: 4 * S,
  },
  pageCurl: {
    position: "absolute",
    right: 0,
    bottom: 0,
    width: 14 * S,
    height: 14 * S,
    backgroundColor: "#dfece1",
    borderTopLeftRadius: 10 * S,
  },
  phoneDots: {
    flexDirection: "row",
    gap: 4 * S,
    marginTop: 10 * S,
  },
  phoneDot: {
    width: 5 * S,
    height: 5 * S,
    borderRadius: 2.5 * S,
    backgroundColor: "#c5d8c7",
  },
  phoneDotActive: {
    backgroundColor: "#1b7a35",
    width: 8 * S,
  },

  // Orbiting Ribbon & Plane
  orbitWrap: {
    position: "absolute",
    bottom: 14 * S,
    width: 256 * S,
    height: 56 * S,
    alignItems: "center",
    justifyContent: "center",
    zIndex: 8,
  },
  orbitArc: {
    width: 244 * S,
    height: 44 * S,
    borderBottomWidth: 5 * S,
    borderLeftWidth: 3 * S,
    borderRightWidth: 3 * S,
    borderColor: "#1f8a3c",
    borderBottomLeftRadius: 120 * S,
    borderBottomRightRadius: 120 * S,
    borderTopColor: "transparent",
  },
  paperPlaneWrap: {
    position: "absolute",
    right: 12 * S,
    top: 8 * S,
    width: 28 * S,
    height: 20 * S,
  },
  planeWingTop: {
    width: 0,
    height: 0,
    borderLeftWidth: 24 * S,
    borderRightWidth: 0,
    borderTopWidth: 8 * S,
    borderBottomWidth: 8 * S,
    borderLeftColor: "#1b8a38",
    borderTopColor: "transparent",
    borderBottomColor: "transparent",
  },
  planeWingBottom: {
    position: "absolute",
    left: 2 * S,
    top: 8 * S,
    width: 0,
    height: 0,
    borderLeftWidth: 16 * S,
    borderTopWidth: 5 * S,
    borderBottomWidth: 3 * S,
    borderLeftColor: "#0e4d22",
    borderTopColor: "transparent",
    borderBottomColor: "transparent",
  },

  // Logo
  logoRow: {
    flexDirection: "row",
    alignItems: "center",
    gap: 12 * S,
    marginTop: 4 * S,
  },
  bookIcon: {
    flexDirection: "row",
    width: 72 * S,
    height: 56 * S,
    backgroundColor: "#103b20",
    borderRadius: 10 * S,
    padding: 4 * S,
    gap: 3 * S,
    shadowColor: "#102e1c",
    shadowOpacity: 0.16,
    shadowRadius: 8,
    shadowOffset: { width: 0, height: 4 },
    elevation: 4,
  },
  bookPageLeft: {
    flex: 1,
    backgroundColor: "#eef7ef",
    borderRadius: 6 * S,
    alignItems: "center",
    justifyContent: "center",
  },
  bagHandle: {
    width: 10 * S,
    height: 6 * S,
    borderTopLeftRadius: 5 * S,
    borderTopRightRadius: 5 * S,
    borderWidth: 2,
    borderBottomWidth: 0,
    borderColor: "#146c2e",
  },
  bagBody: {
    width: 18 * S,
    height: 18 * S,
    backgroundColor: "#1b8a38",
    borderRadius: 3 * S,
  },
  bookPageRight: {
    flex: 1,
    backgroundColor: "#eef7ef",
    borderRadius: 6 * S,
    justifyContent: "center",
    paddingHorizontal: 5 * S,
    gap: 5 * S,
  },
  bookLine: {
    width: "100%",
    height: 4 * S,
    borderRadius: 2 * S,
    backgroundColor: "#14532d",
  },
  wordmarkWrap: {
    justifyContent: "center",
  },
  wordmarkTop: {
    fontSize: 28 * S,
    fontWeight: "800",
    color: "#102e1c",
    letterSpacing: -0.5,
    lineHeight: 30 * S,
  },
  wordmarkBottom: {
    fontSize: 28 * S,
    fontWeight: "800",
    color: "#1b8a38",
    letterSpacing: -0.5,
    lineHeight: 30 * S,
  },
  wordmarkUnderline: {
    width: 96 * S,
    height: 4 * S,
    backgroundColor: "#1b8a38",
    borderRadius: 4 * S,
    marginTop: 2 * S,
    transform: [{ rotate: "-2deg" }],
  },

  // Tagline
  taglineWrap: {
    alignItems: "center",
    marginTop: 18 * S,
  },
  taglinePrimary: {
    fontSize: 13.5 * S,
    fontWeight: "700",
    color: "#102e1c",
    letterSpacing: 0.3,
  },
  taglineSubRow: {
    flexDirection: "row",
    alignItems: "center",
    gap: 10 * S,
    marginTop: 6 * S,
  },
  taglineRule: {
    width: 34 * S,
    height: 1.2,
    backgroundColor: "#8cb892",
  },
  taglineSecondary: {
    fontSize: 13 * S,
    fontWeight: "700",
    color: "#1b8a38",
  },

  // 3 Loading Dots
  dotsRow: {
    flexDirection: "row",
    alignItems: "center",
    gap: 10 * S,
    marginTop: 22 * S,
  },
  dot: {
    width: 10 * S,
    height: 10 * S,
    borderRadius: 5 * S,
  },

  // Bottom Pine Hills & Waves
  bottomSceneWrap: {
    position: "absolute",
    bottom: 0,
    left: 0,
    right: 0,
    height: SCREEN_H * 0.2,
    overflow: "hidden",
  },
  pineCluster: {
    position: "absolute",
    bottom: 42 * S,
    flexDirection: "row",
    alignItems: "flex-end",
    gap: 4 * S,
  },
  pineTree: {
    width: 0,
    borderLeftWidth: 12 * S,
    borderRightWidth: 12 * S,
    borderBottomWidth: 44 * S,
    borderLeftColor: "transparent",
    borderRightColor: "transparent",
    borderBottomColor: "#6da876",
  },
  bottomHillBack: {
    position: "absolute",
    bottom: -40 * S,
    left: -30 * S,
    width: SCREEN_W * 0.85,
    height: 100 * S,
    backgroundColor: "#14532d",
    borderTopRightRadius: 180 * S,
  },
  bottomHillMid: {
    position: "absolute",
    bottom: -48 * S,
    right: -30 * S,
    width: SCREEN_W * 0.9,
    height: 105 * S,
    backgroundColor: "#1f7a38",
    borderTopLeftRadius: 200 * S,
  },
  bottomHillFront: {
    position: "absolute",
    bottom: -58 * S,
    left: -20 * S,
    right: -20 * S,
    height: 92 * S,
    backgroundColor: "#0e3f21",
    borderTopLeftRadius: 220 * S,
    borderTopRightRadius: 160 * S,
  },
});

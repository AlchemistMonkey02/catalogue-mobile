import React from "react";
import { Animated, StyleSheet } from "react-native";

export default function AnimatedSplash({ opacity }) {
  return (
    <Animated.View style={[styles.container, { opacity }]}>
      <Animated.Image
        source={require("./assets/splash-screen.jpg")}
        resizeMode="cover"
        style={styles.image}
      />
    </Animated.View>
  );
}

const styles = StyleSheet.create({
  container: {
    ...StyleSheet.absoluteFillObject,
    backgroundColor: "#f4faf5",
    zIndex: 999,
  },
  image: {
    width: "100%",
    height: "100%",
  },
});

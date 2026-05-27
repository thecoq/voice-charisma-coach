import React from 'react';
import { View, Text, StyleSheet, Animated } from 'react-native';
import theme from '../theme/theme';

type BreathingPhase = 'inhale' | 'hold' | 'exhale';

const TRIANGLE_SIZE = 260;

interface BreathingTriangleProps {
  phase?: BreathingPhase;
  size?: number;
}

export const BreathingTriangle: React.FC<BreathingTriangleProps> = ({
  phase = 'inhale',
  size = TRIANGLE_SIZE
}) => {
  const scaleValue = React.useRef(new Animated.Value(1)).current;

  React.useEffect(() => {
    const phaseConfig = theme.motionPatterns.breathingCycle[phase];
    
    if (phase === 'inhale') {
      Animated.timing(scaleValue, {
        toValue: 1.2,
        duration: phaseConfig.duration,
        easing: theme.motion.easing.soft as any,
        useNativeDriver: false
      }).start();
    } else if (phase === 'hold') {
      Animated.loop(
        Animated.sequence([
          Animated.timing(scaleValue, {
            toValue: 1.1,
            duration: 2000,
            useNativeDriver: false
          }),
          Animated.timing(scaleValue, {
            toValue: 1.2,
            duration: 2000,
            useNativeDriver: false
          })
        ])
      ).start();
    } else if (phase === 'exhale') {
      Animated.timing(scaleValue, {
        toValue: 1,
        duration: phaseConfig.duration,
        easing: theme.motion.easing.soft as any,
        useNativeDriver: false
      }).start();
    }
  }, [phase, scaleValue]);

  const getActiveColor = () => {
    switch (phase) {
      case 'inhale':
        return theme.colors.secondary.default;
      case 'hold':
        return theme.colors.accent.default;
      case 'exhale':
        return theme.colors.primary.default;
    }
  };

  const getLabel = () => {
    switch (phase) {
      case 'inhale':
        return 'Inspire';
      case 'hold':
        return 'Garde';
      case 'exhale':
        return 'Expire';
    }
  };

  return (
    <View 
      style={[styles.container, { width: size, height: size }]} 
      accessibilityRole="progressbar"
      accessibilityLabel={getLabel()}
    >
      <Animated.View
        style={[
          styles.triangle,
          {
            transform: [{ scale: scaleValue }],
            borderBottomColor: getActiveColor()
          }
        ]}
      />
      <Text style={styles.label}>{getLabel()}</Text>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    alignItems: 'center',
    justifyContent: 'center',
    backgroundColor: theme.colors.background.default
  },
  triangle: {
    width: 0,
    height: 0,
    backgroundColor: 'transparent',
    borderStyle: 'solid',
    borderLeftWidth: TRIANGLE_SIZE / 2,
    borderRightWidth: TRIANGLE_SIZE / 2,
    borderBottomWidth: TRIANGLE_SIZE * 0.866 / 2,
    borderLeftColor: 'transparent',
    borderRightColor: 'transparent',
    borderBottomColor: theme.colors.secondary.default
  },
  label: {
    marginTop: theme.spacing.lg,
    fontSize: theme.typography.scale.body.fontSize,
    fontWeight: `${theme.typography.scale.body.fontWeight}`,
    color: theme.colors.text.primary
  }
});

export default BreathingTriangle;

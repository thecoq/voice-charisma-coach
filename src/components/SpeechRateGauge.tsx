import React from 'react';
import { View, Text, StyleSheet } from 'react-native';
import theme from '../theme/theme';

interface SpeechRateGaugeProps {
  valueWpm: number;
  targetMin: number;
  targetMax: number;
}

type GaugeState = 'withinTarget' | 'slightlyFast' | 'tooFast';

export const SpeechRateGauge: React.FC<SpeechRateGaugeProps> = ({
  valueWpm,
  targetMin,
  targetMax
}) => {
  const getState = (): GaugeState => {
    if (valueWpm <= targetMax) {
      return 'withinTarget';
    } else if (valueWpm <= targetMax * 1.2) {
      return 'slightlyFast';
    }
    return 'tooFast';
  };

  const state = getState();

  const getStateConfig = () => {
    switch (state) {
      case 'withinTarget':
        return {
          label: 'Débit idéal',
          labelColor: theme.colors.secondary.default
        };
      case 'slightlyFast':
        return {
          label: 'Un peu rapide',
          labelColor: theme.colors.accent.default
        };
      case 'tooFast':
        return {
          label: 'Trop rapide',
          labelColor: theme.colors.feedback.warning
        };
    }
  };

  const config = getStateConfig();

  // Calculate percentage position (0-100%)
  const maxRange = targetMax * 1.5;
  const percentage = Math.min(100, Math.max(0, (valueWpm / maxRange) * 100));

  return (
    <View style={styles.container}>
      <View style={styles.gauge}>
        {/* Target zone */}
        <View 
          style={[
            styles.targetZone,
            {
              left: `${(targetMin / maxRange) * 100}%`,
              width: `${((targetMax - targetMin) / maxRange) * 100}%`
            }
          ]}
        />
        
        {/* Too fast zone */}
        <View 
          style={[
            styles.tooFastZone,
            {
              left: `${(targetMax / maxRange) * 100}%`,
              width: `${((maxRange - targetMax) / maxRange) * 100}%`
            }
          ]}
        />
        
        {/* Cursor */}
        <View
          style={[
            styles.cursor,
            { left: `${percentage}%` }
          ]}
        />
      </View>
      
      <Text style={[styles.label, { color: config.labelColor }]}>
        {config.label}
      </Text>
      
      <Text style={styles.value}>{valueWpm} mots/min</Text>
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    padding: theme.spacing.lg,
    backgroundColor: theme.colors.background.surface,
    borderRadius: theme.radius.md
  },
  gauge: {
    height: theme.typography.scale.body.fontSize * 2,
    backgroundColor: theme.colors.border.subtle,
    borderRadius: theme.radius.md,
    position: 'relative',
    overflow: 'visible'
  },
  targetZone: {
    position: 'absolute',
    top: 0,
    bottom: 0,
    backgroundColor: theme.colors.secondary.soft,
    borderRadius: theme.radius.md
  },
  tooFastZone: {
    position: 'absolute',
    top: 0,
    bottom: 0,
    backgroundColor: theme.colors.accent.soft,
    borderRadius: theme.radius.md
  },
  cursor: {
    position: 'absolute',
    top: -4,
    bottom: -4,
    width: 4,
    backgroundColor: theme.colors.primary.default,
    borderRadius: theme.radius.pill,
    transform: [{ translateX: -2 }]
  },
  label: {
    marginTop: theme.spacing.sm,
    fontSize: theme.typography.scale.bodySmall.fontSize,
    fontWeight: `${theme.typography.scale.bodySmall.fontWeight}`,
    textAlign: 'center'
  },
  value: {
    marginTop: theme.spacing.xs,
    fontSize: theme.typography.scale.caption.fontSize,
    color: theme.colors.text.muted,
    textAlign: 'center'
  }
});

export default SpeechRateGauge;

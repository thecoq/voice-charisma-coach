import React from 'react';
import { View, StyleSheet } from 'react-native';
import theme from '../theme/theme';

type WaveformState = 'idle' | 'recording' | 'analyzing';

interface VoiceWaveformProps {
  state?: WaveformState;
  amplitude?: number; // 0-1 value representing current amplitude
}

export const VoiceWaveform: React.FC<VoiceWaveformProps> = ({
  state = 'idle',
  amplitude = 0
}) => {
  // Generate bars for the waveform visualization
  const barCount = 40;
  const bars = React.useMemo(() => {
    return Array.from({ length: barCount }, (_, i) => {
      // Create a wave pattern with some randomness
      const baseHeight = Math.sin(i * 0.3) * 0.5 + 0.5;
      const height = state === 'recording' 
        ? baseHeight * amplitude * 0.8 + 0.2 
        : 0.2;
      return height;
    });
  }, [state, amplitude]);

  const getContainerStyle = () => {
    switch (state) {
      case 'recording':
        return styles.recording;
      case 'analyzing':
        return styles.analyzing;
      default:
        return {};
    }
  };

  return (
    <View style={[styles.container, getContainerStyle()]}>
      <View style={styles.waveform}>
        {bars.map((height, index) => (
          <View
            key={index}
            style={[
              styles.bar,
              {
                height: `${height * 100}%`,
                backgroundColor: state === 'recording' 
                  ? theme.colors.primary.default 
                  : theme.colors.primary.soft
              }
            ]}
          />
        ))}
      </View>
      {state === 'analyzing' && (
        <View style={styles.overlay} />
      )}
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    height: 120,
    backgroundColor: theme.colors.background.surface,
    borderRadius: theme.radius.md,
    overflow: 'hidden',
    position: 'relative'
  },
  recording: {
    borderColor: theme.colors.primary.default,
    borderWidth: 2
  },
  analyzing: {
    opacity: 0.7
  },
  waveform: {
    flex: 1,
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'space-between',
    paddingHorizontal: theme.spacing.sm
  },
  bar: {
    width: 3,
    borderRadius: theme.radius.pill,
    backgroundColor: theme.colors.primary.soft
  },
  overlay: {
    ...StyleSheet.absoluteFillObject,
    backgroundColor: 'rgba(15,23,42,0.08)'
  }
});

export default VoiceWaveform;

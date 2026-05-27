import React from 'react';
import { View, Text, StyleSheet, Pressable } from 'react-native';
import theme from '../theme/theme';

interface ActionCardProps {
  title: string;
  description: string;
  variant?: 'primary' | 'secondary';
  onPress?: () => void;
  disabled?: boolean;
}

export const ActionCard: React.FC<ActionCardProps> = ({
  title,
  description,
  variant = 'primary',
  onPress,
  disabled = false
}) => {
  return (
    <Pressable
      onPress={onPress}
      disabled={disabled}
      style={({ pressed }) => [
        styles.container,
        variant === 'secondary' && styles.containerSecondary,
        pressed && !disabled && styles.pressed,
        disabled && styles.disabled
      ]}
    >
      <Text style={styles.title}>{title}</Text>
      <Text style={styles.description}>{description}</Text>
    </Pressable>
  );
};

const styles = StyleSheet.create({
  container: {
    padding: theme.spacing.lg,
    borderRadius: theme.radius.lg,
    backgroundColor: theme.colors.background.surface,
    shadowColor: theme.colors.text.onSurface,
    shadowOffset: { width: 0, height: 8 },
    shadowOpacity: 0.06,
    shadowRadius: 24,
    elevation: 4
  },
  containerSecondary: {
    backgroundColor: theme.colors.background.surfaceAlt
  },
  pressed: {
    shadowOpacity: 0.08,
    transform: [{ scale: 0.98 }]
  },
  disabled: {
    opacity: theme.opacity.disabled
  },
  title: {
    fontSize: theme.typography.scale.subtitle.fontSize,
    lineHeight: theme.typography.scale.subtitle.lineHeight,
    fontWeight: `${theme.typography.scale.subtitle.fontWeight}`,
    color: theme.colors.text.primary
  },
  description: {
    marginTop: theme.spacing.sm,
    fontSize: theme.typography.scale.bodySmall.fontSize,
    lineHeight: theme.typography.scale.bodySmall.lineHeight,
    color: theme.colors.text.secondary
  }
});

export default ActionCard;

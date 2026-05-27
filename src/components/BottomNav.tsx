import React from 'react';
import { View, Text, StyleSheet, Pressable } from 'react-native';
import theme from '../theme/theme';

type NavItemId = 'coach' | 'exercises' | 'progress' | 'profile';

interface NavItem {
  id: NavItemId;
  icon: string;
  label: string;
}

interface BottomNavProps {
  activeTab?: NavItemId;
  onTabPress?: (tabId: NavItemId) => void;
  items?: NavItem[];
}

export const BottomNav: React.FC<BottomNavProps> = ({
  activeTab = 'coach',
  onTabPress,
  items = [
    { id: 'coach', icon: 'icon-coach', label: 'Coach' },
    { id: 'exercises', icon: 'icon-exercise', label: 'Exos' },
    { id: 'progress', icon: 'icon-progress', label: 'Progression' },
    { id: 'profile', icon: 'icon-profile', label: 'Profil' }
  ]
}) => {
  return (
    <View style={styles.container}>
      {items.map((item) => {
        const isActive = item.id === activeTab;
        
        return (
          <Pressable
            key={item.id}
            onPress={() => onTabPress?.(item.id)}
            style={styles.tab}
            accessibilityRole="tab"
            accessibilityState={{ selected: isActive }}
          >
            <View
              style={[
                styles.iconContainer,
                isActive && styles.iconContainerActive
              ]}
            >
              {/* Placeholder for actual icon component */}
              <View
                style={[
                  styles.iconPlaceholder,
                  {
                    backgroundColor: isActive
                      ? theme.colors.primary.default
                      : theme.colors.text.muted
                  }
                ]}
              />
            </View>
            <Text
              style={[
                styles.label,
                {
                  color: isActive
                    ? theme.colors.primary.default
                    : theme.colors.text.secondary
                }
              ]}
            >
              {item.label}
            </Text>
          </Pressable>
        );
      })}
    </View>
  );
};

const styles = StyleSheet.create({
  container: {
    height: 64,
    backgroundColor: theme.colors.background.surface,
    flexDirection: 'row',
    borderTopWidth: 1,
    borderTopColor: theme.colors.border.subtle,
    paddingBottom: 8 // Account for safe area on some devices
  },
  tab: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
    minHeight: theme.accessibility.touchTargets.minSize
  },
  iconContainer: {
    marginBottom: theme.spacing.xs
  },
  iconContainerActive: {
    transform: [{ scale: 1.1 }]
  },
  iconPlaceholder: {
    width: 24,
    height: 24,
    borderRadius: 6
  },
  label: {
    fontSize: theme.typography.scale.caption.fontSize,
    fontWeight: `${theme.typography.scale.caption.fontWeight}`
  }
});

export default BottomNav;

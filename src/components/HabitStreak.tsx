import React from 'react';
import { View, StyleSheet } from 'react-native';
import theme from '../theme/theme';

interface DayDot {
  date: string;
  active: boolean;
  isToday?: boolean;
}

interface HabitStreakProps {
  days?: DayDot[];
  dotSize?: number;
}

export const HabitStreak: React.FC<HabitStreakProps> = ({
  days = [],
  dotSize = 16
}) => {
  // Generate default week data if none provided
  const weekDays = days.length > 0 ? days : generateDefaultWeek();

  return (
    <View style={styles.container}>
      <View style={styles.weekContainer}>
        {weekDays.map((day, index) => (
          <View key={day.date} style={styles.dayColumn}>
            <View
              style={[
                styles.dot,
                {
                  width: dotSize,
                  height: dotSize,
                  borderRadius: dotSize / 2,
                  backgroundColor: day.active
                    ? theme.colors.primary.default
                    : theme.colors.border.subtle
                },
                day.isToday && styles.todayDot
              ]}
            />
            {day.isToday && (
              <View
                style={[
                  styles.todayRing,
                  {
                    width: dotSize + 8,
                    height: dotSize + 8,
                    borderRadius: (dotSize + 8) / 2
                  }
                ]}
              />
            )}
          </View>
        ))}
      </View>
    </View>
  );
};

function generateDefaultWeek(): DayDot[] {
  const today = new Date();
  const days: DayDot[] = [];
  
  for (let i = 6; i >= 0; i--) {
    const date = new Date(today);
    date.setDate(date.getDate() - i);
    days.push({
      date: date.toISOString().split('T')[0],
      active: i !== 0 && Math.random() > 0.3, // Random active state for demo
      isToday: i === 0
    });
  }
  
  return days;
}

const styles = StyleSheet.create({
  container: {
    padding: theme.spacing.lg
  },
  weekContainer: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center'
  },
  dayColumn: {
    alignItems: 'center',
    position: 'relative'
  },
  dot: {
    backgroundColor: theme.colors.border.subtle
  },
  todayDot: {
    borderWidth: 2,
    borderColor: theme.colors.secondary.default
  },
  todayRing: {
    position: 'absolute',
    borderWidth: 2,
    borderColor: theme.colors.secondary.default,
    opacity: 0.5
  }
});

export default HabitStreak;

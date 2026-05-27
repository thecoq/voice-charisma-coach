import designTokens from './design-tokens.json';

export const theme = {
  colors: designTokens.color,
  typography: designTokens.typography,
  radius: designTokens.radius,
  spacing: designTokens.spacing,
  shadow: designTokens.shadow,
  motion: designTokens.motion,
  accessibility: designTokens.accessibility,
  motionPatterns: designTokens.motionPatterns
};

export type Theme = typeof theme;
export default theme;

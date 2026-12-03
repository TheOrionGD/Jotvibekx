export type EffectType = 'none' | 'snowflakes' | 'balloons';

export interface BaseColor {
  base: string;
  dark: string;
}

export interface SnowflakeProperties {
  size: number;
  driftSpeed: number;
  driftAmplitude: number;
  driftPhase: number;
  rotation: number;
  rotationSpeed: number;
  isDecorativeCircle: boolean;
}

export interface BalloonProperties {
  radiusX: number;
  radiusY: number;
  color: BaseColor;
  wobbleSpeed: number;
  wobbleAmplitude: number;
  wobblePhase: number;
  stringLength: number;
}

export interface Particle {
  id: number;
  x: number;
  y: number;
  speedY: number;
  alpha: number;
  fadeState: 'fade-in' | 'stable' | 'fade-out';
  // Discriminated properties
  type: 'snowflake' | 'balloon';
  snowflake?: SnowflakeProperties;
  balloon?: BalloonProperties;
}

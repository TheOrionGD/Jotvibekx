import { useEffect, useRef, useState } from 'react';
import { EffectType, Particle, BaseColor } from '../types';

interface AtmosphereCanvasProps {
  activeEffect: EffectType;
  triggerTimestamp: number;
  onAnimationEnd: () => void;
}

const BALLOON_COLORS: BaseColor[] = [
  { base: 'rgba(239, 68, 68, 0.85)', dark: '#b91c1c' },   // Corporate Coral Red
  { base: 'rgba(14, 165, 233, 0.85)', dark: '#0369a1' },  // Professional Deep Blue
  { base: 'rgba(16, 185, 129, 0.85)', dark: '#047857' },  // Elegant Emerald Green
  { base: 'rgba(139, 92, 246, 0.85)', dark: '#6d28d9' },  // Indigo Purple
  { base: 'rgba(245, 158, 11, 0.85)', dark: '#b45309' },   // Warm Amber Gold
  { base: 'rgba(236, 72, 153, 0.85)', dark: '#be185d' }   // Sophisticated Rose Pink
];

export default function AtmosphereCanvas({
  activeEffect,
  triggerTimestamp,
  onAnimationEnd
}: AtmosphereCanvasProps) {
  const containerRef = useRef<HTMLDivElement>(null);
  const canvasRef = useRef<HTMLCanvasElement>(null);
  
  // Keep track of animation state using refs for the 60 FPS animation loop
  const particlesRef = useRef<Particle[]>([]);
  const animationFrameId = useRef<number | null>(null);
  const nextParticleId = useRef<number>(0);
  
  // Timer state inside animation loop
  const effectStartTimeRef = useRef<number | null>(null);
  const activeEffectRef = useRef<EffectType>('none');
  const sizeRef = useRef({ width: 0, height: 0 });

  // Update effect ref to avoid stale closure issues in the rAF loop
  useEffect(() => {
    activeEffectRef.current = activeEffect;
  }, [activeEffect]);

  // Handle effect triggers and timer resets
  useEffect(() => {
    if (activeEffect === 'none') {
      // If none, clear everything immediately
      particlesRef.current = [];
      effectStartTimeRef.current = null;
      return;
    }

    // A brand new click trigger has arrived!
    // 1. Immediately wipe previous active particles to comply with "restart cleanly without glitches or accumulating old elements"
    particlesRef.current = [];
    
    // 2. Set start time
    effectStartTimeRef.current = performance.now();
    
  }, [activeEffect, triggerTimestamp]);

  // Handle Canvas Resizing with ResizeObserver & DPI management
  useEffect(() => {
    const container = containerRef.current;
    const canvas = canvasRef.current;
    if (!container || !canvas) return;

    const handleResize = (entries: ResizeObserverEntry[]) => {
      if (!entries || entries.length === 0) return;
      const { width, height } = entries[0].contentRect;
      
      sizeRef.current = { width, height };

      const dpr = window.devicePixelRatio || 1;
      canvas.width = width * dpr;
      canvas.height = height * dpr;
      canvas.style.width = `${width}px`;
      canvas.style.height = `${height}px`;

      const ctx = canvas.getContext('2d');
      if (ctx) {
        ctx.scale(dpr, dpr);
      }
    };

    const resizeObserver = new ResizeObserver(handleResize);
    resizeObserver.observe(container);

    return () => {
      resizeObserver.disconnect();
    };
  }, []);

  // Main 60FPS physics and drawing loop
  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext('2d');
    if (!ctx) return;

    const animate = (time: number) => {
      const { width, height } = sizeRef.current;
      
      // If we don't have valid dimensions yet, skip this frame
      if (width === 0 || height === 0) {
        animationFrameId.current = requestAnimationFrame(animate);
        return;
      }

      ctx.clearRect(0, 0, width, height);

      const startTime = effectStartTimeRef.current;
      const currentEffect = activeEffectRef.current;
      
      let isSpawning = false;
      let elapsedTime = 0;

      if (startTime !== null && currentEffect !== 'none') {
        elapsedTime = time - startTime;
        // Check if we are still within the 5 seconds (5000ms) active spawn window
        if (elapsedTime < 5000) {
          isSpawning = true;
        } else {
          // 5 seconds have elapsed. Spawning stops.
          // If all active particles have faded out or drifted off screen, notify parent
          if (particlesRef.current.length === 0) {
            effectStartTimeRef.current = null;
            onAnimationEnd();
          }
        }
      }

      // --- 1. PARTICLES SPAWNING LOGIC ---
      if (isSpawning && currentEffect !== 'none') {
        const particles = particlesRef.current;

        if (currentEffect === 'snowflakes') {
          // Spawn snowflakes gracefully. We spawn some periodically to avoid overcrowding
          // Let's spawn 1 snowflake every 2-3 frames to maintain a beautiful, natural density
          if (Math.random() < 0.4 && particles.length < 150) {
            const size = 5 + Math.random() * 11; // 5px to 16px radius
            const isDecorativeCircle = Math.random() < 0.35; // 35% are soft glowing snow balls for atmospheric depth
            
            particles.push({
              id: nextParticleId.current++,
              x: Math.random() * width,
              y: -20 - Math.random() * 20, // Start just above screen
              speedY: 1.0 + Math.random() * 1.8, // Natural descend speed: 1px to 2.8px per frame
              alpha: 0, // start transparent to fade in elegantly
              fadeState: 'fade-in',
              type: 'snowflake',
              snowflake: {
                size,
                driftSpeed: 0.01 + Math.random() * 0.02,
                driftAmplitude: 15 + Math.random() * 30,
                driftPhase: Math.random() * Math.PI * 2,
                rotation: Math.random() * Math.PI * 2,
                rotationSpeed: (Math.random() - 0.5) * 0.02,
                isDecorativeCircle
              }
            });
          }
        } else if (currentEffect === 'balloons') {
          // Spawn balloons. Balloons are larger, so we spawn them less frequently for premium look
          // Let's spawn 1 balloon every 12-15 frames (approx 4 per second)
          if (Math.random() < 0.08 && particles.length < 28) {
            const radiusX = 14 + Math.random() * 6; // 14px to 20px
            const radiusY = radiusX * (1.2 + Math.random() * 0.15); // slightly elongated vertical ellipse
            const randomColor = BALLOON_COLORS[Math.floor(Math.random() * BALLOON_COLORS.length)];
            
            particles.push({
              id: nextParticleId.current++,
              x: Math.random() * width,
              y: height + 40 + Math.random() * 30, // Start just below bottom margin
              speedY: -(1.5 + Math.random() * 1.5), // Rise smoothly: 1.5px to 3px per frame upwards
              alpha: 0, // start transparent to fade in gracefully
              fadeState: 'fade-in',
              type: 'balloon',
              balloon: {
                radiusX,
                radiusY,
                color: randomColor,
                wobbleSpeed: 0.02 + Math.random() * 0.03,
                wobbleAmplitude: 10 + Math.random() * 18,
                wobblePhase: Math.random() * Math.PI * 2,
                stringLength: 45 + Math.random() * 20 // 45px to 65px string
              }
            });
          }
        }
      }

      // --- 2. PHYSICS UPDATE & RENDERING LOOP ---
      const activeParticles = particlesRef.current;
      const remainingParticles: Particle[] = [];

      for (let i = 0; i < activeParticles.length; i++) {
        const p = activeParticles[i];
        let keepParticle = true;

        // FADE IN / FADE OUT updates
        if (p.fadeState === 'fade-in') {
          p.alpha += 0.05;
          if (p.alpha >= 1) {
            p.alpha = 1;
            p.fadeState = 'stable';
          }
        } else if (p.fadeState === 'fade-out' || (elapsedTime >= 5000 && p.fadeState === 'stable')) {
          // If the 5 seconds are over, initiate elegant fading out of surviving elements
          p.fadeState = 'fade-out';
          p.alpha -= 0.015; // smooth fade-out over ~1 second
          if (p.alpha <= 0) {
            keepParticle = false;
          }
        }

        // Apply constant velocity vertical movement
        p.y += p.speedY;

        // Apply effect-specific horizontal drift & drawing
        if (p.type === 'snowflake' && p.snowflake) {
          const sf = p.snowflake;
          
          // Apply gentle horizontal sway/wave
          sf.driftPhase += sf.driftSpeed;
          const driftOffset = Math.sin(sf.driftPhase) * sf.driftAmplitude;
          const currentX = p.x + driftOffset;
          
          // Rotate snowflake
          sf.rotation += sf.rotationSpeed;

          // If snowflake descends past bottom of screen, remove it
          if (p.y - sf.size > height) {
            keepParticle = false;
          }

          if (keepParticle) {
            remainingParticles.push(p);

            // Draw current snowflake
            if (sf.isDecorativeCircle) {
              // Draw a soft glowing snowball
              ctx.save();
              const glow = ctx.createRadialGradient(
                currentX, p.y, 0,
                currentX, p.y, sf.size
              );
              glow.addColorStop(0, `rgba(255, 255, 255, ${p.alpha * 0.95})`);
              glow.addColorStop(0.5, `rgba(224, 242, 254, ${p.alpha * 0.4})`);
              glow.addColorStop(1, `rgba(224, 242, 254, 0)`);
              
              ctx.fillStyle = glow;
              ctx.beginPath();
              ctx.arc(currentX, p.y, sf.size, 0, Math.PI * 2);
              ctx.fill();
              ctx.restore();
            } else {
              // Draw high-quality geometric 6-branch snowflake
              ctx.save();
              ctx.strokeStyle = `rgba(186, 230, 253, ${p.alpha * 0.9})`; // Tailwind sky-200
              ctx.lineWidth = Math.max(1.2, sf.size / 5.5);
              ctx.lineCap = 'round';
              ctx.translate(currentX, p.y);
              ctx.rotate(sf.rotation);

              for (let b = 0; b < 6; b++) {
                // Main branch line
                ctx.beginPath();
                ctx.moveTo(0, 0);
                ctx.lineTo(0, -sf.size);
                ctx.stroke();

                // Upper side branch v-shape
                ctx.beginPath();
                ctx.moveTo(0, -sf.size * 0.6);
                ctx.lineTo(-sf.size * 0.28, -sf.size * 0.8);
                ctx.moveTo(0, -sf.size * 0.6);
                ctx.lineTo(sf.size * 0.28, -sf.size * 0.8);
                ctx.stroke();

                // Lower side branch v-shape
                ctx.beginPath();
                ctx.moveTo(0, -sf.size * 0.35);
                ctx.lineTo(-sf.size * 0.2, -sf.size * 0.48);
                ctx.moveTo(0, -sf.size * 0.35);
                ctx.lineTo(sf.size * 0.2, -sf.size * 0.48);
                ctx.stroke();

                ctx.rotate(Math.PI / 3); // rotate by 60 deg
              }
              ctx.restore();
            }
          }
        } else if (p.type === 'balloon' && p.balloon) {
          const bal = p.balloon;

          // Apply gentle helium wobble
          bal.wobblePhase += bal.wobbleSpeed;
          const wobbleOffset = Math.sin(bal.wobblePhase) * bal.wobbleAmplitude;
          const currentX = p.x + wobbleOffset;

          // If balloon goes past top of screen (including string), remove it
          if (p.y + bal.radiusY + bal.stringLength < -20) {
            keepParticle = false;
          }

          if (keepParticle) {
            remainingParticles.push(p);

            // Draw balloon
            ctx.save();
            
            // 1. Draw string (wavy path)
            ctx.beginPath();
            ctx.moveTo(currentX, p.y + bal.radiusY);
            
            // Generate standard wave based on phase
            const stringCtrlX1 = currentX - 6 * Math.sin(bal.wobblePhase);
            const stringCtrlX2 = currentX + 6 * Math.sin(bal.wobblePhase * 1.5);
            ctx.bezierCurveTo(
              stringCtrlX1, p.y + bal.radiusY + bal.stringLength * 0.33,
              stringCtrlX2, p.y + bal.radiusY + bal.stringLength * 0.66,
              currentX - 2 * Math.sin(bal.wobblePhase), p.y + bal.radiusY + bal.stringLength
            );
            ctx.strokeStyle = `rgba(100, 116, 139, ${p.alpha * 0.35})`; // Soft slate-500
            ctx.lineWidth = 1.0;
            ctx.stroke();

            // 2. Draw balloon tie knot (small triangle)
            ctx.beginPath();
            ctx.moveTo(currentX, p.y + bal.radiusY);
            ctx.lineTo(currentX - 4, p.y + bal.radiusY + 5);
            ctx.lineTo(currentX + 4, p.y + bal.radiusY + 5);
            ctx.closePath();
            ctx.fillStyle = bal.color.base;
            ctx.globalAlpha = p.alpha;
            ctx.fill();

            // 3. Draw balloon body (ellipse) with 3D radial shading/highlight
            ctx.beginPath();
            ctx.ellipse(currentX, p.y, bal.radiusX, bal.radiusY, 0, 0, Math.PI * 2);
            
            // Create nice 3D lighting gradient
            // Shifting the light source center upwards and left for natural looking highlight
            const gradient = ctx.createRadialGradient(
              currentX - bal.radiusX * 0.28, p.y - bal.radiusY * 0.28, bal.radiusX * 0.1,
              currentX, p.y, bal.radiusY
            );
            
            // Highlighting point
            gradient.addColorStop(0, `rgba(255, 255, 255, ${p.alpha})`);
            gradient.addColorStop(0.15, bal.color.base);
            gradient.addColorStop(1, bal.color.dark);

            ctx.fillStyle = gradient;
            ctx.fill();

            // Add subtle glossy highlight band on top left
            ctx.beginPath();
            ctx.ellipse(
              currentX - bal.radiusX * 0.35, 
              p.y - bal.radiusY * 0.35, 
              bal.radiusX * 0.2, 
              bal.radiusY * 0.2, 
              Math.PI / 4, 
              0, 
              Math.PI * 2
            );
            ctx.fillStyle = `rgba(255, 255, 255, ${p.alpha * 0.3})`;
            ctx.fill();

            ctx.restore();
          }
        }
      }

      particlesRef.current = remainingParticles;
      animationFrameId.current = requestAnimationFrame(animate);
    };

    animationFrameId.current = requestAnimationFrame(animate);

    return () => {
      if (animationFrameId.current) {
        cancelAnimationFrame(animationFrameId.current);
      }
    };
  }, [onAnimationEnd]);

  return (
    <div 
      ref={containerRef} 
      className="absolute inset-0 w-full h-full pointer-events-none z-10 overflow-hidden"
    >
      <canvas 
        ref={canvasRef} 
        className="block pointer-events-none"
      />
    </div>
  );
}

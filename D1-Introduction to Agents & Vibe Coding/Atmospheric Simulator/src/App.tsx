import { useState, useEffect, useRef } from 'react';
import { EffectType } from './types';
import AtmosphereCanvas from './components/AtmosphereCanvas';
import { Sparkles, Calendar, HelpCircle, Layers } from 'lucide-react';

export default function App() {
  const [activeEffect, setActiveEffect] = useState<EffectType>('none');
  const [triggerTimestamp, setTriggerTimestamp] = useState<number>(0);
  const [progress, setProgress] = useState<number>(0); // 0 to 100
  const [secondsRemaining, setSecondsRemaining] = useState<number>(0);
  
  const progressAnimationRef = useRef<number | null>(null);

  // Smooth 60 FPS countdown timer for the UI progress bar
  const startCountdown = () => {
    if (progressAnimationRef.current) {
      cancelAnimationFrame(progressAnimationRef.current);
    }

    const startTime = performance.now();
    const duration = 5000; // 5 seconds

    const updateTimer = (currentTime: number) => {
      const elapsed = currentTime - startTime;
      const remaining = Math.max(0, duration - elapsed);
      const remainingSecs = Number((remaining / 1000).toFixed(1));
      
      setSecondsRemaining(remainingSecs);
      setProgress((remaining / duration) * 100);

      if (elapsed < duration) {
        progressAnimationRef.current = requestAnimationFrame(updateTimer);
      } else {
        setProgress(0);
        setSecondsRemaining(0);
      }
    };

    progressAnimationRef.current = requestAnimationFrame(updateTimer);
  };

  // Trigger an effect, resetting timers and clearing previous items
  const handleTriggerEffect = (effect: EffectType) => {
    setActiveEffect(effect);
    setTriggerTimestamp(Date.now());
    startCountdown();
  };

  // Clean up animation frames on unmount
  useEffect(() => {
    return () => {
      if (progressAnimationRef.current) {
        cancelAnimationFrame(progressAnimationRef.current);
      }
    };
  }, []);

  // When particles are completely finished and cleared
  const handleAnimationEnd = () => {
    setActiveEffect('none');
  };

  // Compute dynamic classes based on active state to create a luxury corporate experience
  const getBackgroundStyles = () => {
    switch (activeEffect) {
      case 'snowflakes':
        return 'bg-gradient-to-tr from-sky-50 via-slate-50 to-blue-50/30';
      case 'balloons':
        return 'bg-gradient-to-tr from-rose-50/50 via-slate-50 to-amber-50/20';
      default:
        return 'bg-gradient-to-tr from-slate-50 via-neutral-50 to-slate-50';
    }
  };

  const getCardBorderStyles = () => {
    switch (activeEffect) {
      case 'snowflakes':
        return 'border-sky-100 shadow-sky-100/30';
      case 'balloons':
        return 'border-rose-100 shadow-rose-100/20';
      default:
        return 'border-slate-200/60 shadow-slate-200/40';
    }
  };

  return (
    <div className={`min-h-screen w-full relative flex flex-col items-center justify-between p-6 transition-all duration-1000 ease-in-out overflow-hidden ${getBackgroundStyles()}`}>
      {/* Decorative ultra-light atmospheric grid */}
      <div className="absolute inset-0 bg-[linear-gradient(to_right,#8080800a_1px,transparent_1px),linear-gradient(to_bottom,#8080800a_1px,transparent_1px)] bg-[size:24px_24px] pointer-events-none z-0" />

      {/* Corporate Header */}
      <header className="w-full max-w-7xl mx-auto flex items-center justify-between z-20 pointer-events-auto">
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 rounded-lg bg-slate-900 flex items-center justify-center text-white font-semibold shadow-sm shadow-slate-900/30">
            <span className="text-sm font-mono">A</span>
          </div>
          <div>
            <span className="text-xs font-semibold tracking-wider text-slate-800 block">ATMOSPHERE</span>
            <span className="text-[10px] text-slate-400 block -mt-1 font-mono">v1.2.0-stable</span>
          </div>
        </div>
        
        <div className="flex items-center gap-4 text-xs text-slate-400 font-mono">
          <div className="hidden sm:flex items-center gap-1.5 bg-white px-2.5 py-1 rounded-full border border-slate-100 shadow-xs">
            <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse" />
            <span className="text-slate-500">SYSTEM NORMAL</span>
          </div>
        </div>
      </header>

      {/* Physics Canvas Interaction Layer */}
      <AtmosphereCanvas 
        activeEffect={activeEffect}
        triggerTimestamp={triggerTimestamp}
        onAnimationEnd={handleAnimationEnd}
      />

      {/* Main Control Card (Center of Page) */}
      <main className="my-auto w-full max-w-xl z-20 pointer-events-auto">
        <div className={`w-full bg-white/80 backdrop-blur-xl border ${getCardBorderStyles()} rounded-3xl p-8 md:p-10 shadow-xl transition-all duration-700 ease-in-out`}>
          
          {/* Section Indicator */}
          <div className="flex items-center justify-center gap-1.5 mb-4">
            <Layers className="w-3.5 h-3.5 text-slate-400" />
            <span className="text-[10px] font-semibold text-slate-400 tracking-[0.2em] uppercase font-mono">
              Particle Physics Lab
            </span>
          </div>

          {/* Title & Description */}
          <div className="text-center mb-8">
            <h1 className="text-2xl md:text-3xl font-medium text-slate-800 tracking-tight font-sans">
              Atmospheric Simulator
            </h1>
            <p className="text-slate-500 text-sm mt-2 md:max-w-md mx-auto leading-relaxed">
              Select a physics template below to initiate a highly-optimized, 60 FPS fluid dynamic rendering across your viewport.
            </p>
          </div>

          {/* Main Action Buttons Grid - Prominent & Centered */}
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 max-w-md mx-auto">
            {/* Snowflakes Button */}
            <button
              id="btn-snowflakes"
              onClick={() => handleTriggerEffect('snowflakes')}
              className={`group relative flex items-center justify-center gap-3 px-6 py-4.5 rounded-2xl font-medium text-base border transition-all duration-300 ease-out active:scale-[0.97] cursor-pointer focus:outline-none focus:ring-2 focus:ring-sky-500/30 focus:ring-offset-2 ${
                activeEffect === 'snowflakes'
                  ? 'bg-sky-600 text-white border-sky-600 shadow-md shadow-sky-600/20'
                  : 'bg-white hover:bg-sky-50/50 text-slate-700 border-slate-200 hover:border-sky-200 hover:text-sky-700 hover:shadow-lg hover:shadow-sky-50/60'
              }`}
            >
              <span className={`text-xl transition-transform duration-500 ${activeEffect === 'snowflakes' ? 'animate-spin' : 'group-hover:scale-110'}`}>
                ❄
              </span>
              <span>Snowflakes</span>
              
              {/* Highlight background dot when hovered */}
              <span className="absolute top-2 right-2 w-1.5 h-1.5 rounded-full bg-sky-400 opacity-0 group-hover:opacity-100 transition-opacity duration-300" />
            </button>

            {/* Balloons Button */}
            <button
              id="btn-balloons"
              onClick={() => handleTriggerEffect('balloons')}
              className={`group relative flex items-center justify-center gap-3 px-6 py-4.5 rounded-2xl font-medium text-base border transition-all duration-300 ease-out active:scale-[0.97] cursor-pointer focus:outline-none focus:ring-2 focus:ring-rose-500/30 focus:ring-offset-2 ${
                activeEffect === 'balloons'
                  ? 'bg-rose-600 text-white border-rose-600 shadow-md shadow-rose-600/20'
                  : 'bg-white hover:bg-rose-50/50 text-slate-700 border-slate-200 hover:border-rose-200 hover:text-rose-700 hover:shadow-lg hover:shadow-rose-50/60'
              }`}
            >
              <span className={`text-xl transition-transform duration-500 ${activeEffect === 'balloons' ? 'translate-y-[-2px] scale-110' : 'group-hover:translate-y-[-2px] group-hover:scale-110'}`}>
                🎈
              </span>
              <span>Balloons</span>

              {/* Highlight background dot when hovered */}
              <span className="absolute top-2 right-2 w-1.5 h-1.5 rounded-full bg-rose-400 opacity-0 group-hover:opacity-100 transition-opacity duration-300" />
            </button>
          </div>

          {/* Feedback Progress Center (Visualizes the 5-second lifespan) */}
          <div className="mt-8 pt-6 border-t border-slate-100 max-w-md mx-auto transition-all duration-500">
            <div className="flex justify-between items-center text-xs font-mono mb-2 text-slate-400">
              <span className="flex items-center gap-1.5">
                <span className={`w-1.5 h-1.5 rounded-full ${activeEffect !== 'none' ? 'bg-emerald-500 animate-pulse' : 'bg-slate-300'}`} />
                {activeEffect === 'none' && 'SIMULATOR IDLE'}
                {activeEffect === 'snowflakes' && 'SNOWFALL GENERATION'}
                {activeEffect === 'balloons' && 'BALLOON GENERATION'}
              </span>
              <span>
                {activeEffect !== 'none' ? `${secondsRemaining}s remaining` : 'READY'}
              </span>
            </div>

            {/* Premium, smooth progress bar track */}
            <div className="h-1.5 w-full bg-slate-100 rounded-full overflow-hidden relative">
              <div
                className={`h-full rounded-full transition-all duration-100 ease-linear ${
                  activeEffect === 'snowflakes' 
                    ? 'bg-sky-500' 
                    : activeEffect === 'balloons' 
                      ? 'bg-rose-500' 
                      : 'bg-slate-200'
                }`}
                style={{ width: `${progress}%` }}
              />
            </div>
          </div>

        </div>
      </main>

      {/* Corporate Footer */}
      <footer className="w-full max-w-7xl mx-auto flex flex-col sm:flex-row items-center justify-between gap-3 text-[11px] text-slate-400 font-mono z-20 pointer-events-auto border-t border-slate-200/30 pt-4 mt-6">
        <div>
          <span>&copy; 2026 Atmosphere Physics Lab. All rights reserved.</span>
        </div>
        <div className="flex gap-4">
          <span className="hover:text-slate-600 transition-colors cursor-pointer">Security Protocol</span>
          <span className="text-slate-300">|</span>
          <span className="hover:text-slate-600 transition-colors cursor-pointer">Physics Engine API</span>
        </div>
      </footer>
    </div>
  );
}

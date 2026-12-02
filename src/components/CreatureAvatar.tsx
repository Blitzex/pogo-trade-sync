import React, { useState } from 'react';
import { getPokemonSpriteUrl } from '../data/pokedex';

export interface CreatureAvatarProps {
  dexId: number;
  name: string;
  shiny?: boolean;
  /** Optional preset size shorthand ('sm' = 40px, 'md' = 52px, 'lg' = 72px) */
  size?: 'sm' | 'md' | 'lg';
  /** Optional custom sprite URL (forms, costumes, Vivillon, Unown) */
  customSrc?: string | null;
  className?: string;
  imgClassName?: string;
}

const SIZE_CLASSES: Record<'sm' | 'md' | 'lg', string> = {
  sm: 'w-10 h-10',
  md: 'w-13 h-13',
  lg: 'w-18 h-18',
};

/**
 * Bridge component for creature artwork (v3.0 uses current sprites;
 * v4.0 will swap in 100% original copyright-free SVG/WebP assets here without touching any screens).
 */
export const CreatureAvatar: React.FC<CreatureAvatarProps> = React.memo(({
  dexId,
  name,
  shiny = false,
  size,
  customSrc,
  className,
  imgClassName = 'w-full h-full object-contain',
}) => {
  const [loaded, setLoaded] = useState(false);
  const [failed, setFailed] = useState(false);
  const src = customSrc || getPokemonSpriteUrl(dexId, shiny);
  const resolvedClass = className ?? (size ? SIZE_CLASSES[size] : 'w-16 h-16');

  return (
    <div className={`relative flex items-center justify-center shrink-0 ${resolvedClass}`}>
      {!loaded && !failed && (
        <div
          aria-hidden="true"
          className="absolute inset-2 rounded-2xl bg-zinc-200/60 animate-pulse"
        />
      )}
      {failed ? (
        <div className="w-full h-full rounded-2xl bg-zinc-200/70 flex items-center justify-center text-[10px] font-mono font-bold text-zinc-500">
          #{dexId}
        </div>
      ) : (
        <img
          src={src}
          alt={name}
          loading="lazy"
          decoding="async"
          onLoad={() => setLoaded(true)}
          onError={() => {
            setFailed(true);
            setLoaded(true);
          }}
          className={`${imgClassName} transition-opacity duration-200 ${loaded ? 'opacity-100' : 'opacity-0'}`}
        />
      )}
    </div>
  );
});

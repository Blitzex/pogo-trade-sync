import React, { useMemo, useState } from 'react';
import { CheckCircle2, Circle } from 'lucide-react';
import { UNOWN_ALPHABET, getFormAssetUrl } from '../data/pokemonForms';
import { getPokemonSpriteUrl } from '../data/pokedex';
import type { FilterCategory } from '../engine/pogoFilterEngine';

interface UnownPanelProps {
  category: FilterCategory;
  obtained: Record<string, boolean>;
  readOnly: boolean;
  onToggleLetter: (letterId: string, label: string, nextObtained: boolean) => void;
}

export const UnownPanel: React.FC<UnownPanelProps> = ({
  category,
  obtained,
  readOnly,
  onToggleLetter,
}) => {
  const [filterMode, setFilterMode] = useState<'all' | 'missing' | 'obtained'>('all');

  const obtainedCount = useMemo(
    () => UNOWN_ALPHABET.filter((u) => Boolean(obtained[u.id])).length,
    [obtained]
  );

  const visible = useMemo(() => {
    return UNOWN_ALPHABET.filter((u) => {
      const has = Boolean(obtained[u.id]);
      if (filterMode === 'missing') return !has;
      if (filterMode === 'obtained') return has;
      return true;
    });
  }, [obtained, filterMode]);

  const fallbackUrl = getPokemonSpriteUrl(201, category === 'shiny');

  return (
    <div className="space-y-3">
      {/* Compact Pokédex-style Filter Pills */}
      <div className="flex gap-1.5 overflow-x-auto pb-0.5">
        {([
          ['all', `Todas (28)`],
          ['missing', `Me faltan (${28 - obtainedCount})`],
          ['obtained', `Ya tengo (${obtainedCount})`],
        ] as const).map(([key, label]) => (
          <button
            key={key}
            type="button"
            onClick={() => setFilterMode(key)}
            className={`shrink-0 px-3 py-1.5 rounded-full text-xs font-semibold border transition ${
              filterMode === key
                ? category === 'hundo'
                  ? 'bg-cyan-500 text-slate-950 border-cyan-400'
                  : 'bg-amber-400 text-slate-950 border-amber-300'
                : 'bg-slate-900 text-slate-300 border-slate-800'
            }`}
          >
            {label}
          </button>
        ))}
      </div>

      {/* Unified 3-Column Pokédex Card Grid */}
      <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
        {visible.map((letter) => {
          const has = Boolean(obtained[letter.id]);
          const iconUrl =
            getFormAssetUrl(letter.iconFile, letter.shinyIconFile, category === 'shiny') ??
            fallbackUrl;

          return (
            <button
              key={letter.id}
              type="button"
              disabled={readOnly}
              onClick={() => onToggleLetter(letter.id, letter.label, !has)}
              className={`relative rounded-xl border p-2 flex flex-col items-center text-center transition ${
                has
                  ? 'border-emerald-500/60 bg-emerald-950/35 shadow-md'
                  : 'border-slate-800/90 bg-slate-900/60 opacity-85 hover:opacity-100'
              }`}
            >
              <div className="w-full flex items-center justify-between text-[10px] font-mono text-slate-400">
                <span className="font-black text-xs text-slate-200">{letter.label}</span>
                {has ? (
                  <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                ) : (
                  <Circle className="w-3.5 h-3.5 text-slate-600" />
                )}
              </div>

              <div className="w-20 h-20 flex items-center justify-center overflow-hidden my-0.5">
                <img
                  src={iconUrl}
                  alt={`Unown ${letter.label}`}
                  loading="lazy"
                  className="w-20 h-20 object-contain scale-135 select-none"
                  onError={(e) => {
                    const img = e.currentTarget as HTMLImageElement;
                    if (img.src !== fallbackUrl) img.src = fallbackUrl;
                  }}
                />
              </div>

              <div className="text-xs font-semibold leading-tight">Unown {letter.label}</div>
              <div className={`text-[10px] ${has ? 'text-emerald-300' : 'text-slate-400'}`}>
                {has ? 'Ya lo tengo' : 'Me falta'}
              </div>
            </button>
          );
        })}
      </div>
    </div>
  );
};

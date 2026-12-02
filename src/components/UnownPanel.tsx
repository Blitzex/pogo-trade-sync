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
    () => UNOWN_ALPHABET.filter((l) => obtained[l.id]).length,
    [obtained]
  );

  const visible = useMemo(
    () =>
      UNOWN_ALPHABET.filter((l) => {
        const has = Boolean(obtained[l.id]);
        if (filterMode === 'missing') return !has;
        if (filterMode === 'obtained') return has;
        return true;
      }),
    [obtained, filterMode]
  );

  const fallbackSprite = getPokemonSpriteUrl(201, category === 'shiny');

  return (
    <div className="space-y-3">
      {/* Unified Light Filter Pills */}
      <div className="flex gap-1.5 overflow-x-auto no-scrollbar pb-0.5">
        {(
          [
            ['all', `Todas (${UNOWN_ALPHABET.length})`],
            ['missing', `Me faltan (${UNOWN_ALPHABET.length - obtainedCount})`],
            ['obtained', `Obtenidas (${obtainedCount})`],
          ] as const
        ).map(([key, label]) => (
          <button
            key={key}
            type="button"
            onClick={() => setFilterMode(key)}
            className={`shrink-0 px-3.5 py-1.5 rounded-full text-xs font-bold border transition ${
              filterMode === key
                ? 'team-btn border-transparent'
                : 'bg-white border-zinc-200 text-zinc-600'
            }`}
          >
            {label}
          </button>
        ))}
      </div>

      {/* Unified 3-column White Card Grid (large crisp Unown sprites) */}
      <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2.5">
        {visible.map((letter) => {
          const has = Boolean(obtained[letter.id]);
          const imgUrl =
            getFormAssetUrl(letter.iconFile, letter.shinyIconFile, category === 'shiny') ??
            fallbackSprite;

          return (
            <button
              key={letter.id}
              type="button"
              disabled={readOnly}
              onClick={() => onToggleLetter(letter.id, letter.label, !has)}
              className={`rounded-3xl border p-2.5 flex flex-col items-center text-center transition shadow-xs active:scale-95 ${
                has
                  ? 'bg-zinc-100/80 border-zinc-200/70 opacity-65'
                  : 'bg-white border-zinc-200/90'
              }`}
            >
              <div className="w-full flex items-center justify-between text-[10px] text-zinc-400">
                <span className="font-mono">#201</span>
                {has ? (
                  <CheckCircle2 className="w-4 h-4 text-emerald-500" />
                ) : (
                  <Circle className="w-4 h-4 text-zinc-300" />
                )}
              </div>

              <div className="w-20 h-20 my-1 flex items-center justify-center overflow-hidden">
                <img
                  src={imgUrl}
                  alt={`Unown ${letter.label}`}
                  loading="lazy"
                  className="w-20 h-20 object-contain scale-[1.35]"
                  onError={(e) => {
                    const el = e.currentTarget;
                    if (el.src !== fallbackSprite) el.src = fallbackSprite;
                  }}
                />
              </div>

              <div className="text-xs font-bold text-zinc-900">Unown {letter.label}</div>
              <div className="text-[10px] text-zinc-500 mt-0.5">
                {has ? 'Obtenido' : 'Me falta'}
              </div>
            </button>
          );
        })}
      </div>
    </div>
  );
};

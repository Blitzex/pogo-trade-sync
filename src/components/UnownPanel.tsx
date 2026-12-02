import React, { useMemo, useState } from 'react';
import { Check, HelpCircle } from 'lucide-react';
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
    <div className="space-y-4">
      <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-4 space-y-2.5">
        <div className="flex items-start justify-between gap-2">
          <div>
            <h2 className="text-sm font-bold flex items-center gap-2">
              <HelpCircle className="w-4 h-4 text-indigo-400" />
              Abecedario Unown ({category === 'hundo' ? 'Cienes 100%' : 'Shinies'})
            </h2>
            <p className="text-xs text-slate-400 mt-0.5">
              Marca las letras que <strong>ya tienes</strong> para que tu amigo vea cuáles te faltan. Solo visual en la app (no modifica tu código de Pokémon GO).
            </p>
          </div>
          <span className="shrink-0 px-2.5 py-1 rounded-full bg-indigo-500/15 border border-indigo-400/40 text-xs font-bold text-indigo-200">
            {obtainedCount} / 28
          </span>
        </div>

        <div className="flex gap-1.5">
          {([
            ['all', 'Todas (28)'],
            ['missing', `Me faltan (${28 - obtainedCount})`],
            ['obtained', `Ya tengo (${obtainedCount})`],
          ] as const).map(([key, label]) => (
            <button
              key={key}
              type="button"
              onClick={() => setFilterMode(key)}
              className={`px-3 py-1.5 rounded-full text-xs font-semibold border transition ${
                filterMode === key
                  ? 'bg-indigo-500 text-white border-indigo-400'
                  : 'bg-slate-950 text-slate-300 border-slate-800'
              }`}
            >
              {label}
            </button>
          ))}
        </div>
      </div>

      <div className="grid grid-cols-3 sm:grid-cols-5 md:grid-cols-7 gap-2.5">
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
              className={`relative rounded-xl border p-2.5 flex flex-col items-center transition ${
                has
                  ? 'bg-emerald-950/40 border-emerald-500/60 shadow-md shadow-emerald-500/10'
                  : 'bg-slate-900/75 border-slate-800 hover:border-indigo-400/50'
              }`}
            >
              <div className="w-full flex items-center justify-between">
                <span className="text-sm font-black font-mono text-slate-100">{letter.label}</span>
                {has && (
                  <span className="w-4 h-4 rounded-full bg-emerald-500/25 text-emerald-300 flex items-center justify-center">
                    <Check className="w-2.5 h-2.5" />
                  </span>
                )}
              </div>

              <div className="w-20 h-20 flex items-center justify-center overflow-hidden my-0.5">
                <img
                  src={iconUrl}
                  alt={`Unown ${letter.label}`}
                  loading="lazy"
                  className={`w-20 h-20 object-contain scale-135 ${has ? 'opacity-100' : 'opacity-90'}`}
                  onError={(e) => {
                    const img = e.currentTarget as HTMLImageElement;
                    if (img.src !== fallbackUrl) img.src = fallbackUrl;
                  }}
                />
              </div>

              <span
                className={`text-[11px] font-semibold ${
                  has ? 'text-emerald-300' : 'text-slate-400'
                }`}
              >
                {has ? 'Tengo' : 'Falta'}
              </span>
            </button>
          );
        })}
      </div>
    </div>
  );
};

import React, { useMemo, useState } from 'react';
import { CheckCircle2, Circle } from 'lucide-react';
import { UNOWN_ALPHABET, getFormAssetUrl } from '../data/pokemonForms';
import { getPokemonSpriteUrl } from '../data/pokedex';
import type { FilterCategory } from '../engine/pogoFilterEngine';
import { useI18n } from '../i18n/useI18n';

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
  const { t } = useI18n();
  const [filterMode, setFilterMode] = useState<'missing' | 'all' | 'obtained'>(() =>
    UNOWN_ALPHABET.some((l) => !obtained[l.id]) ? 'missing' : 'all'
  );

  const obtainedCount = useMemo(
    () => UNOWN_ALPHABET.filter((l) => obtained[l.id]).length,
    [obtained]
  );

  const visible = useMemo(() => {
    const filtered = UNOWN_ALPHABET.filter((l) => {
      const has = Boolean(obtained[l.id]);
      if (filterMode === 'missing') return !has;
      if (filterMode === 'obtained') return has;
      return true;
    });
    if (filterMode === 'all') {
      return [...filtered].sort((a, b) => {
        const aHas = obtained[a.id] ? 1 : 0;
        const bHas = obtained[b.id] ? 1 : 0;
        return aHas - bHas;
      });
    }
    return filtered;
  }, [obtained, filterMode]);

  const fallbackSprite = getPokemonSpriteUrl(201, category === 'shiny');

  return (
    <div className="space-y-2.5">
      {/* Exact Pokémon HOME Filter Strip: Faltan FIRST (unified with Pokédex) */}
      <div className="rounded-2xl overflow-hidden border border-zinc-200/80 shadow-sm bg-white px-2.5 py-2 flex items-center gap-1.5 overflow-x-auto no-scrollbar">
        {(
          [
            ['missing', t(`Faltan (${UNOWN_ALPHABET.length - obtainedCount})`, `Missing (${UNOWN_ALPHABET.length - obtainedCount})`)],
            ['all', t(`Todas (${UNOWN_ALPHABET.length})`, `All (${UNOWN_ALPHABET.length})`)],
            ['obtained', t(`Tengo (${obtainedCount})`, `Have (${obtainedCount})`)],
          ] as const
        ).map(([key, label]) => (
          <button
            key={key}
            type="button"
            onClick={() => setFilterMode(key)}
            className={`shrink-0 px-3 py-1 rounded-full text-[11px] font-bold border transition ${
              filterMode === key
                ? 'team-pill-active'
                : 'bg-zinc-100 border-transparent text-zinc-500'
            }`}
          >
            {label}
          </button>
        ))}
      </div>

      {/* Exact Pokémon HOME 3-Column Square Cards (enlarged Unown sprites) */}
      {visible.length === 0 ? (
        <div className="soft-card rounded-3xl p-6 text-center text-xs text-zinc-500">
          {filterMode === 'missing'
            ? t(
                '¡Enhorabuena! Tienes las 28 letras de Unown.',
                'Congratulations! You have all 28 Unown letters.'
              )
            : t(
                'Todavía no has marcado ninguna letra de Unown.',
                'You have not marked any Unown letters yet.'
              )}
        </div>
      ) : (
        <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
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
                className={`rounded-xl overflow-hidden border transition flex flex-col active:scale-95 ${
                  has
                    ? 'bg-zinc-100/75 border-zinc-200/60 opacity-60'
                    : 'bg-white border-zinc-200/90 shadow-xs'
                }`}
              >
                <div
                  className={`w-full px-2 py-1 flex items-center justify-between text-[10px] font-extrabold ${
                    !has ? 'team-pill-active border-b' : 'bg-zinc-200/70 text-zinc-500'
                  }`}
                >
                  <span className="font-mono">{t('N.°', 'No.')} 0201</span>
                  {has ? (
                    <CheckCircle2 className="w-3 h-3 text-emerald-500" />
                  ) : (
                    <Circle className="w-3 h-3" />
                  )}
                </div>

                <div className="w-full px-1.5 pt-2 pb-1.5 flex flex-col items-center">
                  <div className="w-20 h-20 flex items-center justify-center overflow-hidden">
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
                  <div className="text-[11px] font-bold text-zinc-900 mt-1">
                    Unown {letter.label}
                  </div>
                </div>
              </button>
            );
          })}
        </div>
      )}
    </div>
  );
};

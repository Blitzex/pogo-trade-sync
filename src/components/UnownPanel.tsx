import React, { useMemo, useState } from 'react';
import { UNOWN_ALPHABET, getFormAssetUrl } from '../data/pokemonForms';
import { getV4UnownSpriteUrl, isV4SpritesEnabled } from '../services/v4SpritesFlagService';
import { getPokemonSpriteUrl } from '../data/pokedex';
import type { FilterCategory } from '../engine/pogoFilterEngine';
import { useI18n } from '../i18n/useI18n';
import { DexSpeciesCard } from './DexSpeciesCard';
import { DexFilterBar } from './DexFilterBar';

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
  const { lang, t } = useI18n();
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
      <DexFilterBar
        filterPills={[
          {
            key: 'missing',
            label: t(
              `Faltan (${UNOWN_ALPHABET.length - obtainedCount})`,
              `Missing (${UNOWN_ALPHABET.length - obtainedCount})`,
              `未所持 (${UNOWN_ALPHABET.length - obtainedCount})`
            ),
          },
          {
            key: 'all',
            label: t(
              `Todas (${UNOWN_ALPHABET.length})`,
              `All (${UNOWN_ALPHABET.length})`,
              `すべて (${UNOWN_ALPHABET.length})`
            ),
          },
          {
            key: 'obtained',
            label: t(
              `Tengo (${obtainedCount})`,
              `Have (${obtainedCount})`,
              `所持 (${obtainedCount})`
            ),
          },
        ]}
        activeFilter={filterMode}
        onFilterChange={setFilterMode}
      />

      {visible.length === 0 ? (
        <div className="soft-card rounded-3xl p-6 text-center text-xs text-zinc-500">
          {filterMode === 'missing'
            ? t(
                '¡Enhorabuena! Tienes las 28 letras de Unown.',
                'Congratulations! You have all 28 Unown letters.',
                'おめでとう！アンノーン全28種をコンプリートしました。'
              )
            : t(
                'Todavía no has marcado ninguna letra de Unown.',
                'You have not marked any Unown letters yet.',
                'まだアンノーンの文字を登録していません。'
              )}
        </div>
      ) : (
        <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
          {visible.map((letter) => {
            const has = Boolean(obtained[letter.id]);
            const imgUrl = isV4SpritesEnabled()
              ? getV4UnownSpriteUrl(letter.id, category === 'shiny')
              : (getFormAssetUrl(letter.iconFile, letter.shinyIconFile, category === 'shiny') ??
                fallbackSprite);

            return (
              <DexSpeciesCard
                key={letter.id}
                dexId={201}
                visualRegion="Johto"
                highlighted={!has}
                checked={has}
                spriteUrl={imgUrl}
                fallbackSpriteUrl={fallbackSprite}
                title={`Unown ${letter.label}`}
                readOnly={readOnly}
                onPress={() => onToggleLetter(letter.id, letter.label, !has)}
                lang={lang}
              />
            );
          })}
        </div>
      )}
    </div>
  );
};

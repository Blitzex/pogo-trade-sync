import React, { useMemo, useState } from 'react';
import {
  GIGA_DEX_CATALOG,
  getGigaDisplayName,
  getGigaSpriteUrl,
  getGigaUnavailableReason,
  type GigaEntry,
} from '../data/megaGigaDex';
import {
  getLocalizedRegionName,
  getLocalizedSpeciesNameById,
  getPokemonSpriteUrl,
  type RegionName,
} from '../data/pokedex';
import { getSpeciesLocationHint } from '../data/regionalLocations';
import { normalizeToken } from '../data/vivillon';
import type { FilterCategory } from '../engine/pogoFilterEngine';
import { useI18n } from '../i18n/useI18n';
import { translateRegionalLocationText } from '../i18n/dynamicTranslator';
import { DexSpeciesCard } from './DexSpeciesCard';
import { DexGenerationAccordion } from './DexGenerationAccordion';
import { DexFilterBar } from './DexFilterBar';

interface GigaDexPanelProps {
  category: FilterCategory;
  obtained: Record<string, boolean>;
  readOnly: boolean;
  onToggleObtained: (gigaId: string, label: string, nextObtained: boolean) => void;
}

type GigaFilterMode = 'missing' | 'all' | 'obtained' | 'activeOnly';
type GigaViewTab = 'generaciones' | 'nacional';

const GIGA_GENERATION_ORDER: ReadonlyArray<{
  id: string;
  gen: number | null;
  region: RegionName;
  rangeLabel: string;
}> = [
  { id: 'kanto', gen: 1, region: 'Kanto', rangeLabel: '#0001 – #0151' },
  { id: 'teselia', gen: 5, region: 'Teselia', rangeLabel: '#0494 – #0649' },
  { id: 'go', gen: null, region: 'Desconocida', rangeLabel: '#0808 – #0809' },
  { id: 'galar', gen: 8, region: 'Galar', rangeLabel: '#0810 – #0898' },
];

export const GigaDexPanel: React.FC<GigaDexPanelProps> = ({
  category,
  obtained,
  readOnly,
  onToggleObtained,
}) => {
  const { lang, t } = useI18n();
  const isShiny = category === 'shiny';
  const [viewTab, setViewTab] = useState<GigaViewTab>('generaciones');
  const [search, setSearch] = useState('');
  const [filterMode, setFilterMode] = useState<GigaFilterMode>(() =>
    GIGA_DEX_CATALOG.some((g) => !obtained[g.id]) ? 'missing' : 'all'
  );
  const [expandedGens, setExpandedGens] = useState<Record<string, boolean>>({
    kanto: true,
    teselia: true,
    go: true,
    galar: true,
  });

  const stats = useMemo(() => {
    let obtainedCount = 0;
    let activeCount = 0;
    for (const g of GIGA_DEX_CATALOG) {
      if (obtained[g.id]) obtainedCount++;
      if (!getGigaUnavailableReason(g, category)) activeCount++;
    }
    return {
      total: GIGA_DEX_CATALOG.length,
      obtainedCount,
      missingCount: GIGA_DEX_CATALOG.length - obtainedCount,
      activeCount,
    };
  }, [obtained, category]);

  const matchesItem = (g: GigaEntry): boolean => {
    const has = Boolean(obtained[g.id]);
    if (filterMode === 'missing' && has) return false;
    if (filterMode === 'obtained' && !has) return false;
    if (filterMode === 'activeOnly' && getGigaUnavailableReason(g, category) !== null) return false;

    const q = normalizeToken(search);
    if (!q) return true;
    const disp = getGigaDisplayName(g, lang);
    const baseEs = getLocalizedSpeciesNameById(g.dexId, 'es');
    const baseJa = getLocalizedSpeciesNameById(g.dexId, 'ja');
    return (
      normalizeToken(disp).includes(q) ||
      normalizeToken(baseEs).includes(q) ||
      baseJa.includes(search.trim()) ||
      String(g.dexId) === q ||
      String(g.dexId).padStart(4, '0').includes(q) ||
      normalizeToken(g.region).includes(q)
    );
  };

  const filteredAll = useMemo(() => {
    const list = GIGA_DEX_CATALOG.filter(matchesItem);
    if (filterMode === 'all') {
      return [...list].sort((a, b) => {
        const aHas = obtained[a.id] ? 1 : 0;
        const bHas = obtained[b.id] ? 1 : 0;
        if (aHas !== bHas) return aHas - bHas;
        return a.dexId - b.dexId;
      });
    }
    return list;
  }, [obtained, filterMode, search, category, lang]);

  const sections = useMemo(
    () =>
      GIGA_GENERATION_ORDER.map((sec) => {
        const allInGen = GIGA_DEX_CATALOG.filter((g) => g.region === sec.region);
        const obtainedInGen = allInGen.filter((g) => Boolean(obtained[g.id])).length;
        const visibleInGen = allInGen.filter(matchesItem);
        const title = sec.gen
          ? lang === 'ja'
            ? `第${sec.gen}世代 · ${getLocalizedRegionName(sec.region, lang)}`
            : `Gen ${sec.gen} · ${getLocalizedRegionName(sec.region, lang)}`
          : t('Desconocida · GO', 'Unknown · GO', '不明 · GO');
        return {
          ...sec,
          title,
          total: allInGen.length,
          obtained: obtainedInGen,
          items: visibleInGen,
        };
      }),
    [obtained, filterMode, search, category, lang]
  );

  const allExpanded = sections.every((s) => expandedGens[s.id]);
  const toggleAllGens = () => {
    const next: Record<string, boolean> = {};
    for (const s of sections) next[s.id] = !allExpanded;
    setExpandedGens(next);
  };

  const renderGigaCard = (g: GigaEntry) => {
    const has = Boolean(obtained[g.id]);
    const isWanted = !has;
    const name = getGigaDisplayName(g, lang);
    const rawGeo = getSpeciesLocationHint(g.dexId);
    const localizedGeo = rawGeo ? translateRegionalLocationText(rawGeo, lang) : undefined;
    const unavailableReason = getGigaUnavailableReason(g, category);

    return (
      <DexSpeciesCard
        key={g.id}
        dexId={g.dexId}
        visualRegion={g.region}
        highlighted={isWanted}
        checked={has}
        spriteUrl={getGigaSpriteUrl(g, isShiny)}
        fallbackSpriteUrl={getPokemonSpriteUrl(g.dexId, isShiny)}
        title={name}
        localizedGeoHint={localizedGeo}
        unavailableReason={unavailableReason}
        readOnly={readOnly}
        onPress={() => onToggleObtained(g.id, name, !has)}
        lang={lang}
      />
    );
  };

  return (
    <div className="space-y-2.5">
      <DexFilterBar<GigaFilterMode, GigaViewTab>
        search={search}
        onSearchChange={setSearch}
        searchPlaceholder={t(
          'Buscar Gigamax...',
          'Search Gigantamax...',
          'キョダイマックスを検索...'
        )}
        showCollapseToggle={viewTab === 'generaciones'}
        allExpanded={allExpanded}
        onToggleExpandAll={toggleAllGens}
        viewTabs={[
          { key: 'generaciones', label: t('Generaciones', 'Generations', '地方別') },
          { key: 'nacional', label: t('Nacional', 'National', '全国') },
        ]}
        activeView={viewTab}
        onViewChange={setViewTab}
        filterPills={[
          { key: 'missing', label: t(`Faltan (${stats.missingCount})`, `Missing (${stats.missingCount})`, `未所持 (${stats.missingCount})`) },
          { key: 'all', label: t(`Todas (${stats.total})`, `All (${stats.total})`, `すべて (${stats.total})`) },
          { key: 'obtained', label: t(`Tengo (${stats.obtainedCount})`, `Have (${stats.obtainedCount})`, `所持 (${stats.obtainedCount})`) },
          { key: 'activeOnly', label: t(`Activos GO (${stats.activeCount})`, `Active in GO (${stats.activeCount})`, `GO実装済 (${stats.activeCount})`) },
        ]}
        activeFilter={filterMode}
        onFilterChange={setFilterMode}
      />

      {viewTab === 'generaciones' ? (
        <div className="space-y-2.5">
          {sections.map((sec) => {
            const isSearching = search.trim().length > 0;
            if (isSearching && sec.items.length === 0) return null;
            const isOpen = isSearching ? sec.items.length > 0 : Boolean(expandedGens[sec.id]);
            return (
              <DexGenerationAccordion
                key={sec.id}
                title={sec.title}
                primaryRegion={sec.region}
                rangeLabel={sec.rangeLabel}
                obtained={sec.obtained}
                total={sec.total}
                isOpen={isOpen}
                onToggle={() =>
                  setExpandedGens((prev) => ({ ...prev, [sec.id]: !prev[sec.id] }))
                }
                hasItems={sec.items.length > 0}
              >
                {sec.items.map(renderGigaCard)}
              </DexGenerationAccordion>
            );
          })}
        </div>
      ) : filteredAll.length === 0 ? (
        <div className="soft-card rounded-3xl p-6 text-center text-xs text-zinc-500">
          {t(
            'No hay Gigamax que coincidan con el filtro actual.',
            'No Gigantamax match the current filter.',
            '現在のフィルターに一致するキョダイマックスはありません。'
          )}
        </div>
      ) : (
        <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
          {filteredAll.map(renderGigaCard)}
        </div>
      )}
    </div>
  );
};

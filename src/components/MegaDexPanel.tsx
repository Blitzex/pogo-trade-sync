import React, { useMemo, useState } from 'react';
import { Sparkles } from 'lucide-react';
import {
  MEGA_DEX_CATALOG,
  getMegaDisplayName,
  getMegaLevelLabel,
  getMegaSpriteUrl,
  getMegaUnavailableReason,
  type MegaEntry,
  type MegaLevel,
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

interface MegaDexPanelProps {
  category: FilterCategory;
  obtained: Record<string, boolean>;
  megaLevels: Record<string, MegaLevel>;
  readOnly: boolean;
  onToggleObtained: (megaId: string, label: string, nextObtained: boolean) => void;
  onChangeMegaLevel: (megaId: string, label: string, nextLevel: MegaLevel) => void;
}

type MegaFilterMode = 'missing' | 'all' | 'obtained' | 'notMaxLevel' | 'level3' | 'level4';
type MegaViewTab = 'generaciones' | 'nacional';

const MEGA_GENERATION_ORDER: ReadonlyArray<{
  id: string;
  gen: number;
  region: RegionName;
  rangeLabel: string;
}> = [
  { id: 'kanto', gen: 1, region: 'Kanto', rangeLabel: '#0001 – #0151' },
  { id: 'johto', gen: 2, region: 'Johto', rangeLabel: '#0152 – #0251' },
  { id: 'hoenn', gen: 3, region: 'Hoenn', rangeLabel: '#0252 – #0386' },
  { id: 'sinnoh', gen: 4, region: 'Sinnoh', rangeLabel: '#0387 – #0493' },
  { id: 'teselia', gen: 5, region: 'Teselia', rangeLabel: '#0494 – #0649' },
  { id: 'kalos', gen: 6, region: 'Kalos', rangeLabel: '#0650 – #0721' },
  { id: 'alola', gen: 7, region: 'Alola', rangeLabel: '#0722 – #0809' },
  { id: 'galar', gen: 8, region: 'Galar', rangeLabel: '#0810 – #0898' },
  { id: 'paldea', gen: 9, region: 'Paldea', rangeLabel: '#0906 – #1025' },
];

const MEGA_LEVEL_STYLES: Readonly<Record<MegaLevel, string>> = {
  0: 'bg-zinc-100 text-zinc-500 border-zinc-200/80',
  1: 'bg-sky-500/15 text-sky-400 border-sky-500/35',
  2: 'bg-violet-500/15 text-violet-400 border-violet-500/35',
  3: 'bg-amber-500/20 text-amber-400 border-amber-500/45',
  4: 'bg-fuchsia-500/20 text-fuchsia-400 border-fuchsia-500/50',
};

export const MegaDexPanel: React.FC<MegaDexPanelProps> = ({
  category,
  obtained,
  megaLevels,
  readOnly,
  onToggleObtained,
  onChangeMegaLevel,
}) => {
  const { lang, t } = useI18n();
  const isShiny = category === 'shiny';
  const [viewTab, setViewTab] = useState<MegaViewTab>('generaciones');
  const [search, setSearch] = useState('');
  const [filterMode, setFilterMode] = useState<MegaFilterMode>(() =>
    MEGA_DEX_CATALOG.some((m) => !obtained[m.id]) ? 'missing' : 'all'
  );
  const [expandedGens, setExpandedGens] = useState<Record<string, boolean>>({
    kanto: true,
    johto: true,
    hoenn: true,
    sinnoh: true,
    teselia: true,
    kalos: true,
    alola: true,
    galar: true,
    paldea: true,
  });

  const stats = useMemo(() => {
    let obtainedCount = 0;
    let level3Count = 0;
    let level4Count = 0;
    let notMaxCount = 0;
    for (const m of MEGA_DEX_CATALOG) {
      if (obtained[m.id]) obtainedCount++;
      const lv = megaLevels[m.id] ?? 0;
      if (lv === 4) level4Count++;
      else if (lv === 3) level3Count++;
      if (lv < 4) notMaxCount++;
    }
    return {
      total: MEGA_DEX_CATALOG.length,
      obtainedCount,
      missingCount: MEGA_DEX_CATALOG.length - obtainedCount,
      level3Count,
      level4Count,
      notMaxCount,
    };
  }, [obtained, megaLevels]);

  const matchesItem = (m: MegaEntry): boolean => {
    const has = Boolean(obtained[m.id]);
    const lv = megaLevels[m.id] ?? 0;
    if (filterMode === 'missing' && has) return false;
    if (filterMode === 'obtained' && !has) return false;
    if (filterMode === 'level4' && lv < 4) return false;
    if (filterMode === 'level3' && lv !== 3) return false;
    if (filterMode === 'notMaxLevel' && lv >= 4) return false;

    const q = normalizeToken(search);
    if (!q) return true;
    const disp = getMegaDisplayName(m, lang);
    const baseEs = getLocalizedSpeciesNameById(m.dexId, 'es');
    const baseJa = getLocalizedSpeciesNameById(m.dexId, 'ja');
    return (
      normalizeToken(disp).includes(q) ||
      normalizeToken(baseEs).includes(q) ||
      baseJa.includes(search.trim()) ||
      String(m.dexId) === q ||
      String(m.dexId).padStart(4, '0').includes(q) ||
      normalizeToken(m.region).includes(q)
    );
  };

  const filteredAll = useMemo(() => {
    const list = MEGA_DEX_CATALOG.filter(matchesItem);
    if (filterMode === 'all') {
      return [...list].sort((a, b) => {
        const aHas = obtained[a.id] ? 1 : 0;
        const bHas = obtained[b.id] ? 1 : 0;
        if (aHas !== bHas) return aHas - bHas;
        return a.dexId - b.dexId;
      });
    }
    return list;
  }, [obtained, megaLevels, filterMode, search, lang]);

  const sections = useMemo(
    () =>
      MEGA_GENERATION_ORDER.map((g) => {
        const allInGen = MEGA_DEX_CATALOG.filter((m) => m.region === g.region);
        const obtainedInGen = allInGen.filter((m) => Boolean(obtained[m.id])).length;
        const visibleInGen = allInGen.filter(matchesItem);
        const title =
          lang === 'ja'
            ? `第${g.gen}世代 · ${getLocalizedRegionName(g.region, lang)}`
            : `Gen ${g.gen} · ${getLocalizedRegionName(g.region, lang)}`;
        return {
          ...g,
          title,
          total: allInGen.length,
          obtained: obtainedInGen,
          items: visibleInGen,
        };
      }),
    [obtained, megaLevels, filterMode, search, lang]
  );

  const allExpanded = sections.every((s) => expandedGens[s.id]);
  const toggleAllGens = () => {
    const next: Record<string, boolean> = {};
    for (const s of sections) next[s.id] = !allExpanded;
    setExpandedGens(next);
  };

  const renderMegaCard = (m: MegaEntry) => {
    const has = Boolean(obtained[m.id]);
    const isWanted = !has;
    const level: MegaLevel = megaLevels[m.id] ?? 0;
    const nextLevel = ((level + 1) % 5) as MegaLevel;
    const name = getMegaDisplayName(m, lang);
    const rawGeo = getSpeciesLocationHint(m.dexId);
    const localizedGeo = rawGeo ? translateRegionalLocationText(rawGeo, lang) : undefined;
    const unavailableReason = getMegaUnavailableReason(m, category);

    return (
      <DexSpeciesCard
        key={m.id}
        dexId={m.dexId}
        visualRegion={m.region}
        highlighted={isWanted}
        checked={has}
        spriteUrl={getMegaSpriteUrl(m, isShiny)}
        fallbackSpriteUrl={getPokemonSpriteUrl(m.dexId, isShiny)}
        title={name}
        localizedGeoHint={localizedGeo}
        unavailableReason={unavailableReason}
        readOnly={readOnly}
        onPress={() => onToggleObtained(m.id, name, !has)}
        lang={lang}
        footer={
          <button
            type="button"
            disabled={readOnly}
            onClick={() => onChangeMegaLevel(m.id, name, nextLevel)}
            title={t(
              'Pulsa para cambiar el Nivel Mega (Sin reg. · Nv.1 · Nv.2 · Nv.3 · Nv.4 Super)',
              'Tap to cycle Mega Level (Unreg. · Lv.1 · Lv.2 · Lv.3 · Lv.4 Super)',
              'タップしてメガレベルを切替（未登録・Lv.1・Lv.2・Lv.3・Lv.4）'
            )}
            className={`w-full px-1.5 py-0.5 rounded-full text-[9px] font-bold border transition active:scale-95 flex items-center justify-center gap-1 whitespace-nowrap truncate ${MEGA_LEVEL_STYLES[level]}`}
          >
            <Sparkles className="w-2.5 h-2.5 shrink-0" />
            <span className="truncate">{getMegaLevelLabel(level, lang)}</span>
          </button>
        }
      />
    );
  };

  return (
    <div className="space-y-2.5">
      <DexFilterBar<MegaFilterMode, MegaViewTab>
        search={search}
        onSearchChange={setSearch}
        searchPlaceholder={t(
          'Buscar Mega o Primigenio...',
          'Search Mega or Primal...',
          'メガシンカ・ゲンシカイキを検索...'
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
          { key: 'notMaxLevel', label: t(`Sin Nv.4 (${stats.notMaxCount})`, `Below Lv.4 (${stats.notMaxCount})`, `Lv.4未満 (${stats.notMaxCount})`) },
          { key: 'level3', label: t(`Nv.3 (${stats.level3Count})`, `Lv.3 (${stats.level3Count})`, `Lv.3 (${stats.level3Count})`) },
          { key: 'level4', label: t(`Nv.4 Super (${stats.level4Count})`, `Lv.4 Super (${stats.level4Count})`, `Lv.4スーパー (${stats.level4Count})`) },
        ]}
        activeFilter={filterMode}
        onFilterChange={setFilterMode}
      />

      {/* Content */}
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
                {sec.items.map(renderMegaCard)}
              </DexGenerationAccordion>
            );
          })}
        </div>
      ) : filteredAll.length === 0 ? (
        <div className="soft-card rounded-3xl p-6 text-center text-xs text-zinc-500">
          {t(
            'No hay Megas que coincidan con el filtro actual.',
            'No Megas match the current filter.',
            '現在のフィルターに一致するメガシンカはありません。'
          )}
        </div>
      ) : (
        <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
          {filteredAll.map(renderMegaCard)}
        </div>
      )}
    </div>
  );
};

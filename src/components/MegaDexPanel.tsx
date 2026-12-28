import React, { useMemo, useState } from 'react';
import { CheckCircle2, Circle, Layers, Sparkles } from 'lucide-react';
import {
  MEGA_DEX_CATALOG,
  getEffectiveMegaLevel,
  getMegaDisplayName,
  getMegaFormDisplayLabel,
  getMegaFormSpriteUrl,
  getMegaLevelLabel,
  getMegaSpriteUrl,
  getMegaUnavailableReason,
  getObtainedMegaFormCount,
  isMegaEntryObtained,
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
import { ModalSheet } from './ModalSheet';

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
  const [activeFormsEntry, setActiveFormsEntry] = useState<MegaEntry | null>(null);
  const [filterMode, setFilterMode] = useState<MegaFilterMode>(() =>
    MEGA_DEX_CATALOG.some((m) => !isMegaEntryObtained(m, obtained)) ? 'missing' : 'all'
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
      if (isMegaEntryObtained(m, obtained)) obtainedCount++;
      const lv = getEffectiveMegaLevel(m, megaLevels);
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
    const has = isMegaEntryObtained(m, obtained);
    const lv = getEffectiveMegaLevel(m, megaLevels);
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
    const matchesForm = Boolean(
      m.forms?.some(
        (f) =>
          normalizeToken(f.label).includes(q) ||
          normalizeToken(getMegaFormDisplayLabel(f.label, lang)).includes(q)
      )
    );
    return (
      normalizeToken(disp).includes(q) ||
      normalizeToken(baseEs).includes(q) ||
      baseJa.includes(search.trim()) ||
      matchesForm ||
      String(m.dexId) === q ||
      String(m.dexId).padStart(4, '0').includes(q) ||
      normalizeToken(m.region).includes(q)
    );
  };

  const filteredAll = useMemo(() => {
    const list = MEGA_DEX_CATALOG.filter(matchesItem);
    if (filterMode === 'all') {
      return [...list].sort((a, b) => {
        const aHas = isMegaEntryObtained(a, obtained) ? 1 : 0;
        const bHas = isMegaEntryObtained(b, obtained) ? 1 : 0;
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
        const obtainedInGen = allInGen.filter((m) => isMegaEntryObtained(m, obtained)).length;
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
    const hasForms = Boolean(m.forms && m.forms.length > 0);
    const has = isMegaEntryObtained(m, obtained);
    const isWanted = !has;
    const level: MegaLevel = getEffectiveMegaLevel(m, megaLevels);
    const nextLevel = ((level + 1) % 5) as MegaLevel;
    const name = getMegaDisplayName(m, lang);
    const rawGeo = getSpeciesLocationHint(m.dexId);
    const localizedGeo = rawGeo ? translateRegionalLocationText(rawGeo, lang) : undefined;
    const unavailableReason = getMegaUnavailableReason(m, category);
    const obtainedFormsCount = hasForms ? getObtainedMegaFormCount(m, obtained) : 0;
    const totalFormsCount = m.forms?.length ?? 0;

    // For multi-form Megas, show the first obtained form sprite (if any), else primary form
    const previewForm = hasForms
      ? m.forms!.find((f) => Boolean(obtained[f.id])) ?? m.forms![0]
      : null;
    const spriteUrl = previewForm
      ? getMegaFormSpriteUrl(previewForm, m.dexId, isShiny)
      : getMegaSpriteUrl(m, isShiny);

    const handleCardPress = () => {
      if (hasForms) {
        setActiveFormsEntry(m);
        return;
      }
      onToggleObtained(m.id, name, !has);
    };

    return (
      <DexSpeciesCard
        key={m.id}
        dexId={m.dexId}
        visualRegion={m.region}
        highlighted={isWanted}
        checked={has}
        spriteUrl={spriteUrl}
        fallbackSpriteUrl={getPokemonSpriteUrl(m.dexId, isShiny)}
        title={name}
        localizedGeoHint={localizedGeo}
        unavailableReason={unavailableReason}
        readOnly={readOnly && !hasForms}
        onPress={handleCardPress}
        lang={lang}
        footer={
          <div className="w-full space-y-1">
            {hasForms && (
              <button
                type="button"
                onClick={() => setActiveFormsEntry(m)}
                className={`w-full px-1.5 py-0.5 rounded-full text-[9px] font-bold border transition active:scale-95 flex items-center justify-center gap-1 whitespace-nowrap truncate ${
                  obtainedFormsCount > 0
                    ? 'bg-emerald-500/15 text-emerald-600 border-emerald-500/35'
                    : 'bg-zinc-100 text-zinc-600 border-zinc-200/80 hover:border-zinc-300'
                }`}
              >
                <Layers className="w-2.5 h-2.5 shrink-0" />
                <span className="truncate">
                  {obtainedFormsCount > 0
                    ? t(
                        `Formas ${obtainedFormsCount}/${totalFormsCount}`,
                        `Forms ${obtainedFormsCount}/${totalFormsCount}`,
                        `フォルム ${obtainedFormsCount}/${totalFormsCount}`
                      )
                    : t('+ Forma', '+ Form', '+ フォルム')}
                </span>
              </button>
            )}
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
          </div>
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

      {activeFormsEntry && activeFormsEntry.forms && (
        <ModalSheet
          title={`${t('N.°', 'No.')} ${String(activeFormsEntry.dexId).padStart(4, '0')} ${getMegaDisplayName(activeFormsEntry, lang)}`}
          subtitle={t(
            'Marca las formas que ya tienes registradas',
            'Mark the forms you have already registered',
            '登録済みのフォルムを選択してください'
          )}
          leadingVisual={
            <img
              src={getMegaSpriteUrl(activeFormsEntry, isShiny)}
              alt={getMegaDisplayName(activeFormsEntry, lang)}
              className="w-11 h-11 object-contain rounded-xl bg-zinc-100 border border-zinc-200 p-1 shrink-0"
            />
          }
          onClose={() => setActiveFormsEntry(null)}
        >
          <div className="grid grid-cols-2 sm:grid-cols-3 gap-2">
            {activeFormsEntry.forms.map((form) => {
              const formHas = Boolean(obtained[form.id]);
              const formLabel = getMegaFormDisplayLabel(form.label, lang);
              const fullLabel = `${getMegaDisplayName(activeFormsEntry, lang)} (${formLabel})`;
              return (
                <button
                  key={form.id}
                  type="button"
                  disabled={readOnly}
                  onClick={() => onToggleObtained(form.id, fullLabel, !formHas)}
                  className={`p-2.5 rounded-2xl border flex flex-col items-center gap-1.5 text-center transition active:scale-95 ${
                    formHas
                      ? 'bg-emerald-500/12 border-emerald-500/45 text-zinc-900'
                      : 'bg-zinc-50 border-zinc-200 text-zinc-700 hover:border-zinc-300'
                  }`}
                >
                  <div className="w-full flex items-center justify-end">
                    {formHas ? (
                      <CheckCircle2 className="w-4 h-4 text-emerald-500 shrink-0" />
                    ) : (
                      <Circle className="w-4 h-4 text-zinc-400 shrink-0" />
                    )}
                  </div>
                  <img
                    src={getMegaFormSpriteUrl(form, activeFormsEntry.dexId, isShiny)}
                    alt={fullLabel}
                    className="w-16 h-16 object-contain"
                    onError={(e) => {
                      const fb = getPokemonSpriteUrl(activeFormsEntry.dexId, isShiny);
                      if (e.currentTarget.src !== fb) e.currentTarget.src = fb;
                    }}
                  />
                  <div className="text-[11px] font-bold leading-tight">{formLabel}</div>
                  <span
                    className={`px-2 py-0.5 rounded-full text-[9.5px] font-extrabold ${
                      formHas
                        ? 'bg-emerald-500/20 text-emerald-600'
                        : 'bg-zinc-200/80 text-zinc-600'
                    }`}
                  >
                    {formHas
                      ? t('Obtenida', 'Obtained', '所持済')
                      : t('Me falta', 'Missing', '未所持')}
                  </span>
                </button>
              );
            })}
          </div>
        </ModalSheet>
      )}
    </div>
  );
};

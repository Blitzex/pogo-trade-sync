import React, { useMemo, useState } from 'react';
import { CheckCircle2, Circle, Layers } from 'lucide-react';
import {
  GIGA_DEX_CATALOG,
  getGigaDisplayName,
  getGigaFormSpriteUrl,
  getGigaSpriteUrl,
  getGigaUnavailableReason,
  getMegaFormDisplayLabel,
  getObtainedGigaFormCount,
  isGigaEntryObtained,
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
import { ModalSheet } from './ModalSheet';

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
  const [activeFormsEntry, setActiveFormsEntry] = useState<GigaEntry | null>(null);
  const [filterMode, setFilterMode] = useState<GigaFilterMode>(() =>
    GIGA_DEX_CATALOG.some((g) => !isGigaEntryObtained(g, obtained)) ? 'missing' : 'all'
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
      if (isGigaEntryObtained(g, obtained)) obtainedCount++;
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
    const has = isGigaEntryObtained(g, obtained);
    if (filterMode === 'missing' && has) return false;
    if (filterMode === 'obtained' && !has) return false;
    if (filterMode === 'activeOnly' && getGigaUnavailableReason(g, category) !== null) return false;

    const q = normalizeToken(search);
    if (!q) return true;
    const disp = getGigaDisplayName(g, lang);
    const baseEs = getLocalizedSpeciesNameById(g.dexId, 'es');
    const baseJa = getLocalizedSpeciesNameById(g.dexId, 'ja');
    const matchesForm = Boolean(
      g.forms?.some(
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
      String(g.dexId) === q ||
      String(g.dexId).padStart(4, '0').includes(q) ||
      normalizeToken(g.region).includes(q)
    );
  };

  const filteredAll = useMemo(() => {
    const list = GIGA_DEX_CATALOG.filter(matchesItem);
    if (filterMode === 'all') {
      return [...list].sort((a, b) => {
        const aHas = isGigaEntryObtained(a, obtained) ? 1 : 0;
        const bHas = isGigaEntryObtained(b, obtained) ? 1 : 0;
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
        const obtainedInGen = allInGen.filter((g) => isGigaEntryObtained(g, obtained)).length;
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
    const hasForms = Boolean(g.forms && g.forms.length > 0);
    const has = isGigaEntryObtained(g, obtained);
    const isWanted = !has;
    const name = getGigaDisplayName(g, lang);
    const rawGeo = getSpeciesLocationHint(g.dexId);
    const localizedGeo = rawGeo ? translateRegionalLocationText(rawGeo, lang) : undefined;
    const unavailableReason = getGigaUnavailableReason(g, category);
    const obtainedFormsCount = hasForms ? getObtainedGigaFormCount(g, obtained) : 0;
    const totalFormsCount = g.forms?.length ?? 0;

    const previewForm = hasForms
      ? g.forms!.find((f) => Boolean(obtained[f.id])) ?? g.forms![0]
      : null;
    const spriteUrl = previewForm
      ? getGigaFormSpriteUrl(previewForm, g.dexId, isShiny)
      : getGigaSpriteUrl(g, isShiny);

    return (
      <DexSpeciesCard
        key={g.id}
        dexId={g.dexId}
        visualRegion={g.region}
        highlighted={isWanted}
        checked={has}
        spriteUrl={spriteUrl}
        fallbackSpriteUrl={getPokemonSpriteUrl(g.dexId, isShiny)}
        title={name}
        localizedGeoHint={localizedGeo}
        unavailableReason={unavailableReason}
        readOnly={readOnly && !hasForms}
        onPress={() => {
          if (hasForms) {
            setActiveFormsEntry(g);
            return;
          }
          onToggleObtained(g.id, name, !has);
        }}
        lang={lang}
        footer={
          hasForms ? (
            <button
              type="button"
              onClick={() => setActiveFormsEntry(g)}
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
          ) : undefined
        }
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

      {activeFormsEntry && activeFormsEntry.forms && (
        <ModalSheet
          title={`${t('N.°', 'No.')} ${String(activeFormsEntry.dexId).padStart(4, '0')} ${getGigaDisplayName(activeFormsEntry, lang)}`}
          subtitle={t(
            'Marca las formas que ya tienes registradas',
            'Mark the forms you have already registered',
            '登録済みのフォルムを選択してください'
          )}
          leadingVisual={
            <img
              src={getGigaSpriteUrl(activeFormsEntry, isShiny)}
              alt={getGigaDisplayName(activeFormsEntry, lang)}
              className="w-11 h-11 object-contain rounded-xl bg-zinc-100 border border-zinc-200 p-1 shrink-0"
            />
          }
          onClose={() => setActiveFormsEntry(null)}
        >
          <div className="grid grid-cols-2 gap-2">
            {activeFormsEntry.forms.map((form) => {
              const formHas = Boolean(obtained[form.id]);
              const formLabel = getMegaFormDisplayLabel(form.label, lang);
              const fullLabel = `${getGigaDisplayName(activeFormsEntry, lang)} (${formLabel})`;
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
                    src={getGigaFormSpriteUrl(form, activeFormsEntry.dexId, isShiny)}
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
                      ? t('Obtenido', 'Obtained', '所持済')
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

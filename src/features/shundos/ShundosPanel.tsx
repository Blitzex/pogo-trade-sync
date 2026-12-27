import React, { useMemo, useState } from 'react';
import {
  Search,
  Sparkles,
  X,
  CheckCircle2,
  Circle,
  Plus,
  ChevronDown,
  ChevronUp,
  ArrowUpDown,
  Layers,
  Copy,
  Check,
  Award,
  Globe,
} from 'lucide-react';
import {
  POKEDEX,
  POKEDEX_BY_ID,
  getLocalizedSpeciesName,
  getPokemonSpriteUrl,
  type PokemonSpecies,
  type RegionName,
} from '../../data/pokedex';
import {
  POKEMON_FORM_GROUPS,
  classifyDexEntryRegionalStatus,
  getSpeciesSpriteForNotes,
  isNoteForRegion,
  type DexRegionalClassification,
} from '../../data/pokemonForms';
import { DEFAULT_COSTUMES, getCostumeIconUrl, type CostumeItem } from '../../data/costumes';
import { normalizeToken } from '../../data/vivillon';
import { getSpeciesLocationHint } from '../../data/regionalLocations';
import {
  GENERATIONS,
  REGION_VISUAL_THEMES,
} from '../../components/PokedexGrid';
import { copyTextToClipboard } from '../../services/storageService';
import { useI18n } from '../../i18n/useI18n';
import {
  translateCostumeName,
  translateRegionalLocationText,
} from '../../i18n/dynamicTranslator';

const COSTUME_NOTE_PREFIX = 'costume:';
const COSTUME_BY_ID = new Map<string, CostumeItem>(DEFAULT_COSTUMES.map((c) => [c.id, c]));
const COSTUMES_BY_DEX = (() => {
  const m = new Map<number, CostumeItem[]>();
  for (const c of DEFAULT_COSTUMES) {
    const arr = m.get(c.dexId) ?? [];
    arr.push(c);
    m.set(c.dexId, arr);
  }
  return m;
})();

function getCostumeFromNote(note: string): CostumeItem | undefined {
  if (!note.startsWith(COSTUME_NOTE_PREFIX)) return undefined;
  return COSTUME_BY_ID.get(note.slice(COSTUME_NOTE_PREFIX.length));
}

function resolveShowcaseSpriteUrl(dexId: number, notes: string[], isShundo: boolean): string {
  for (const n of notes) {
    const costume = getCostumeFromNote(n);
    if (costume) {
      const url = getCostumeIconUrl(costume, isShundo);
      if (url) return url;
    }
  }
  const nonCostumeNotes = notes.filter((n) => !n.startsWith(COSTUME_NOTE_PREFIX));
  if (nonCostumeNotes.length > 0) {
    return getSpeciesSpriteForNotes(dexId, nonCostumeNotes, isShundo);
  }
  return getPokemonSpriteUrl(dexId, isShundo);
}

type CollectionKind = 'shundo' | 'nundo';
type CollectionTab = 'generaciones' | 'nacional' | 'formas';
type CollectionStatusFilter = 'owned' | 'all' | 'missing';

interface CollectionDexPanelProps {
  kind: CollectionKind;
  ownedIds: number[];
  ownedForms?: Record<number, string[]>;
  readOnly: boolean;
  ownerName?: string;
  onChange: (
    nextIds: number[],
    nextForms: Record<number, string[]>,
    summary: string
  ) => void;
  onToast?: (msg: string) => void;
}

const FORM_SUGGESTIONS_BY_DEX: ReadonlyMap<number, string[]> = (() => {
  const map = new Map<number, string[]>();
  for (const g of POKEMON_FORM_GROUPS) {
    const tags: string[] = [];
    for (const v of g.variants) {
      const slug = v.regionTag ? v.regionTag : v.id.replace(/^f-\d+-/, '');
      if (slug && !tags.includes(slug)) tags.push(slug);
    }
    if (tags.length > 0) map.set(g.dexId, tags);
  }
  return map;
})();

function formatHomeNumber(id: number): string {
  return String(id).padStart(4, '0');
}

export interface RegionalCollectionCardItem {
  species: PokemonSpecies;
  regionalContext?: RegionName;
}

export interface RegionalCollectionGenSection {
  id: string;
  gen: number;
  title: string;
  primaryRegion: RegionName;
  regions: readonly RegionName[];
  rangeLabel: string;
  total: number;
  ownedNative: number;
  ownedRegional: number;
  pct: number;
  items: RegionalCollectionCardItem[];
}

/**
 * Pure generation grouping engine shared by Shundos (100% ★) and Nundos (0%).
 * Mirrors `PokedexGrid.tsx`: entries tagged exclusively with an alternate region
 * (e.g. `Raticate //alola`, `Farfetch'd //galar`) are NOT placed or counted in Gen 1 · Kanto,
 * and instead appear & count (`+N reg.`) inside their destination generation (Alola, Galar, Hisui, Paldea).
 */
export function buildRegionalCollectionGenerations(params: {
  ownedIds: readonly number[];
  ownedForms: Readonly<Record<number, string[]>>;
  statusFilter: CollectionStatusFilter;
  search: string;
  sortMode: 'dex' | 'name';
}): RegionalCollectionGenSection[] {
  const { ownedIds, ownedForms, statusFilter, search, sortMode } = params;
  const ownedSet = new Set(ownedIds);
  const q = normalizeToken(search);

  const regionalStatusByDex = new Map<number, DexRegionalClassification>();
  for (const id of ownedIds) {
    const sp = POKEDEX_BY_ID.get(id);
    if (!sp) continue;
    regionalStatusByDex.set(id, classifyDexEntryRegionalStatus(id, sp.region, ownedForms[id]));
  }

  const matchesSearch = (p: PokemonSpecies, extraRegion?: RegionName) => {
    if (!q) return true;
    const forms = ownedForms[p.id] ?? [];
    const jaName = getLocalizedSpeciesName(p, 'ja');
    return (
      normalizeToken(p.name).includes(q) ||
      jaName.includes(search.trim()) ||
      String(p.id) === q ||
      formatHomeNumber(p.id).includes(q) ||
      normalizeToken(p.region).includes(q) ||
      (extraRegion ? normalizeToken(extraRegion).includes(q) : false) ||
      forms.some((f) => normalizeToken(f).includes(q))
    );
  };

  return GENERATIONS.map((g) => {
    const regionSet = new Set<RegionName>(g.regions);
    const allInGen = POKEDEX.filter((p) => regionSet.has(p.region));

    // Native species owned in THIS generation (only when their base/native form is owned)
    const isNativeOwned = (dexId: number) =>
      ownedSet.has(dexId) && Boolean(regionalStatusByDex.get(dexId)?.missingBaseForm);

    const ownedNative = allInGen.filter((p) => isNativeOwned(p.id)).length;

    const nativeItems: RegionalCollectionCardItem[] = allInGen
      .filter((p) => {
        const hasBase = isNativeOwned(p.id);
        if (statusFilter === 'owned' && !hasBase) return false;
        if (statusFilter === 'missing' && hasBase) return false;
        return matchesSearch(p);
      })
      .map((species) => ({ species }));

    // Alternate regional forms from earlier generations that belong to THIS generation
    // (e.g. Raticate //alola -> Gen 7 · Alola, Farfetch'd //galar -> Gen 8 · Galar)
    const regionalAltItems: RegionalCollectionCardItem[] = [];
    let ownedRegional = 0;
    for (const id of ownedIds) {
      const sp = POKEDEX_BY_ID.get(id);
      if (!sp || regionSet.has(sp.region)) continue;
      const cls = regionalStatusByDex.get(id);
      if (!cls) continue;
      for (const altReg of cls.missingAlternateRegions) {
        if (!regionSet.has(altReg)) continue;
        ownedRegional++;
        if (statusFilter === 'missing') continue;
        if (!matchesSearch(sp, altReg)) continue;
        regionalAltItems.push({ species: sp, regionalContext: altReg });
      }
    }

    const combined = [...nativeItems, ...regionalAltItems].sort((a, b) => {
      if (statusFilter === 'all') {
        const aOwned = a.regionalContext ? 0 : isNativeOwned(a.species.id) ? 0 : 1;
        const bOwned = b.regionalContext ? 0 : isNativeOwned(b.species.id) ? 0 : 1;
        if (aOwned !== bOwned) return aOwned - bOwned;
      }
      if (sortMode === 'name') {
        return a.species.name.localeCompare(b.species.name, 'es');
      }
      return a.species.id - b.species.id;
    });

    return {
      ...g,
      total: allInGen.length,
      ownedNative,
      ownedRegional,
      pct: allInGen.length > 0 ? Math.round((ownedNative / allInGen.length) * 100) : 0,
      items: combined,
    };
  });
}

export const CollectionDexPanel: React.FC<CollectionDexPanelProps> = React.memo(
  ({ kind, ownedIds, ownedForms = {}, readOnly, ownerName, onChange, onToast }) => {
    const { lang, isEn, t, strings } = useI18n();
    const isShundo = kind === 'shundo';
    const [activeTab, setActiveTab] = useState<CollectionTab>('nacional');
    const [statusFilter, setStatusFilter] = useState<CollectionStatusFilter>('owned');
    const [search, setSearch] = useState('');
    const [sortMode, setSortMode] = useState<'dex' | 'name'>('dex');
    const [expandedGens, setExpandedGens] = useState<Record<string, boolean>>({
      kanto: true,
    });
    const [editingDex, setEditingDex] = useState<number | null>(null);
    const [customNoteInput, setCustomNoteInput] = useState('');
    const [copiedFilter, setCopiedFilter] = useState(false);

    const ownedSet = useMemo(() => new Set(ownedIds), [ownedIds]);

    const formatRegionLabel = (region: string) => {
      if (lang === 'ja') {
        const jaMap: Record<string, string> = {
          Kanto: 'カントー',
          Johto: 'ジョウト',
          Hoenn: 'ホウエン',
          Sinnoh: 'シンオウ',
          Teselia: 'イッシュ',
          Kalos: 'カロス',
          Alola: 'アローラ',
          Galar: 'ガラル',
          Hisui: 'ヒスイ',
          Paldea: 'パルデア',
          Desconocida: 'GO図鑑',
        };
        return jaMap[region] ?? region;
      }
      return isEn && region === 'Teselia' ? 'Unova' : region;
    };

    const formatGenTitle = (gen: { id: string; title: string }) => {
      if (lang === 'ja') {
        const jaMap: Record<string, string> = {
          kanto: '第1世代 · カントー',
          johto: '第2世代 · ジョウト',
          hoenn: '第3世代 · ホウエン',
          sinnoh: '第4世代 · シンオウ',
          teselia: '第5世代 · イッシュ',
          kalos: '第6世代 · カロス',
          alola: '第7世代 · アローラ',
          galar: '第8世代 · ガラル / ヒスイ',
          paldea: '第9世代 · パルデア',
          desconocida: 'GO図鑑 · メルタン',
        };
        return jaMap[gen.id] ?? gen.title;
      }
      return isEn ? gen.title.replace('Teselia', 'Unova') : gen.title;
    };

    const matchesSearch = (p: PokemonSpecies, q: string) => {
      if (!q) return true;
      const forms = ownedForms[p.id] ?? [];
      const locHint = getSpeciesLocationHint(p.id);
      const localizedLocHint = locHint ? translateRegionalLocationText(locHint, lang) : undefined;
      const jaName = getLocalizedSpeciesName(p, 'ja');
      return (
        normalizeToken(p.name).includes(q) ||
        jaName.includes(search.trim()) ||
        String(p.id) === q ||
        formatHomeNumber(p.id).includes(q) ||
        forms.some((f) => normalizeToken(f).includes(q)) ||
        Boolean(
          locHint &&
            (normalizeToken(locHint).includes(q) ||
              (localizedLocHint ? normalizeToken(localizedLocHint).includes(q) : false) ||
              q === 'regional' ||
              q === 'regionales' ||
              q === 'regionals')
        )
      );
    };

    const matchesStatus = (dexId: number) => {
      const has = ownedSet.has(dexId);
      if (statusFilter === 'owned') return has;
      if (statusFilter === 'missing') return !has;
      return true;
    };

    const sortedAll = useMemo(() => {
      const q = normalizeToken(search);
      return POKEDEX.filter((p) => matchesStatus(p.id) && matchesSearch(p, q)).sort((a, b) => {
        if (sortMode === 'name') {
          return getLocalizedSpeciesName(a, lang).localeCompare(
            getLocalizedSpeciesName(b, lang),
            lang
          );
        }
        // Owned float first only when viewing "Todos" with no search so user immediately sees their collection
        if (statusFilter === 'all' && !q && activeTab === 'nacional') {
          const ah = ownedSet.has(a.id) ? 0 : 1;
          const bh = ownedSet.has(b.id) ? 0 : 1;
          if (ah !== bh) return ah - bh;
        }
        return a.id - b.id;
      });
    }, [search, statusFilter, sortMode, ownedSet, ownedForms, activeTab, lang]);

    const formsSpecies = useMemo(() => {
      const q = normalizeToken(search);
      return POKEDEX.filter((p) => {
        const hasSuggestions = FORM_SUGGESTIONS_BY_DEX.has(p.id);
        const hasCustom = (ownedForms[p.id]?.length ?? 0) > 0;
        if (!hasSuggestions && !hasCustom) return false;
        return matchesStatus(p.id) && matchesSearch(p, q);
      }).sort((a, b) => {
        const ah = ownedSet.has(a.id) ? 0 : 1;
        const bh = ownedSet.has(b.id) ? 0 : 1;
        if (ah !== bh) return ah - bh;
        return a.id - b.id;
      });
    }, [search, statusFilter, ownedSet, ownedForms, lang]);

    const allGensExpanded = useMemo(
      () => GENERATIONS.every((g) => Boolean(expandedGens[g.id])),
      [expandedGens]
    );

    const toggleAllGenerations = () => {
      if (allGensExpanded) {
        setExpandedGens({});
      } else {
        const next: Record<string, boolean> = {};
        for (const g of GENERATIONS) next[g.id] = true;
        setExpandedGens(next);
      }
    };

    const generationSections = useMemo(
      () =>
        buildRegionalCollectionGenerations({
          ownedIds,
          ownedForms,
          statusFilter,
          search,
          sortMode,
        }),
      [ownedIds, ownedForms, statusFilter, search, sortMode]
    );

    const toggleOwned = (p: PokemonSpecies, regionalContext?: RegionName) => {
      if (readOnly) return;
      const label = isShundo ? 'Shundo 100% ★' : 'Nundo 0%';

      // Toggling an alternate regional form card inside its destination generation (e.g. Raticate //alola in Alola)
      if (regionalContext && ownedSet.has(p.id)) {
        const currentNotes = ownedForms[p.id] ?? [];
        const cls = classifyDexEntryRegionalStatus(p.id, p.region, currentNotes);
        const remainingNotes = currentNotes.filter((n) => !isNoteForRegion(n, regionalContext));
        const nextForms = { ...ownedForms };
        if (remainingNotes.length > 0) {
          nextForms[p.id] = remainingNotes;
        } else {
          delete nextForms[p.id];
        }
        const keepSpecies = cls.missingBaseForm || remainingNotes.length > 0;
        const nextIds = keepSpecies ? ownedIds : ownedIds.filter((id) => id !== p.id);
        onChange(
          nextIds,
          nextForms,
          t(
            `Quitado ${label}: ${p.name} (${regionalContext})`,
            `Removed ${label}: ${p.name} (${formatRegionLabel(regionalContext)})`
          )
        );
        return;
      }

      const has = ownedSet.has(p.id);
      const nextIds = has
        ? ownedIds.filter((id) => id !== p.id)
        : [...ownedIds, p.id].sort((a, b) => a - b);
      const nextForms = { ...ownedForms };
      if (has) {
        delete nextForms[p.id];
      }
      onChange(
        nextIds,
        nextForms,
        has
          ? t(`Quitado ${label}: ${p.name}`, `Removed ${label}: ${p.name}`)
          : t(`Añadido ${label}: ${p.name}`, `Added ${label}: ${p.name}`)
      );
    };

    const toggleFormTag = (dexId: number, rawTag: string) => {
      if (readOnly) return;
      const clean = rawTag.trim().toLowerCase().replace(/^\/+/, '');
      if (!clean) return;
      const current = ownedForms[dexId] ?? [];
      const exists = current.some((t) => normalizeToken(t) === normalizeToken(clean));
      const nextList = exists
        ? current.filter((t) => normalizeToken(t) !== normalizeToken(clean))
        : [...current, clean];
      const nextForms = { ...ownedForms };
      if (nextList.length > 0) {
        nextForms[dexId] = nextList;
      } else {
        delete nextForms[dexId];
      }
      // Adding a form tag automatically marks the species as owned in the collection
      const nextIds =
        nextList.length > 0 && !ownedSet.has(dexId)
          ? [...ownedIds, dexId].sort((a, b) => a - b)
          : ownedIds;
      const pName = POKEDEX_BY_ID.get(dexId)?.name ?? `#${dexId}`;
      onChange(
        nextIds,
        nextForms,
        exists
          ? t(`Forma //${clean} quitada en ${pName}`, `Form //${clean} removed from ${pName}`)
          : t(`Forma //${clean} añadida en ${pName}`, `Form //${clean} added to ${pName}`)
      );
    };

    const handleCopyNundoFilter = async () => {
      const filterStr =
        lang === 'ja'
          ? '0こうげき&0ぼうぎょ&0HP'
          : isEn
            ? '0attack&0defense&0hp'
            : '0ataque&0defensa&0salud';
      await copyTextToClipboard(filterStr);
      setCopiedFilter(true);
      setTimeout(() => setCopiedFilter(false), 1800);
      onToast?.(
        lang === 'ja'
          ? `個体値0%フィルターをコピーしました: ${filterStr}`
          : t(
              'Filtro 0% copiado: 0ataque&0defensa&0salud',
              '0% filter copied: 0attack&0defense&0hp'
            )
      );
    };

    const formatNoteBadge = (note: string): string => {
      const costume = getCostumeFromNote(note);
      if (costume) return `🎭 ${translateCostumeName(costume.costumeName, lang)}`;
      return `//${note}`;
    };

    const renderCard = (
      p: PokemonSpecies,
      options?: { regionalContext?: RegionName; inNativeGen?: boolean; costumeOverride?: CostumeItem }
    ) => {
      const regionalContext = options?.regionalContext;
      const costumeOverride = options?.costumeOverride;
      const notes = ownedForms[p.id] ?? [];
      const cls = ownedSet.has(p.id)
        ? classifyDexEntryRegionalStatus(p.id, p.region, notes)
        : null;
      const has = regionalContext || costumeOverride
        ? true
        : options?.inNativeGen
          ? ownedSet.has(p.id) && Boolean(cls?.missingBaseForm)
          : ownedSet.has(p.id);

      const displayNotes = costumeOverride
        ? [`${COSTUME_NOTE_PREFIX}${costumeOverride.id}`]
        : regionalContext
          ? notes.filter((n) => isNoteForRegion(n, regionalContext))
          : options?.inNativeGen
            ? notes.filter((n) => !cls?.missingAlternateRegions.some((r) => isNoteForRegion(n, r)))
            : notes;

      const cardRegion = regionalContext ?? p.region;
      const genTheme = REGION_VISUAL_THEMES[cardRegion] ?? REGION_VISUAL_THEMES.Kanto;
      const spriteNotes = costumeOverride
        ? [`${COSTUME_NOTE_PREFIX}${costumeOverride.id}`]
        : regionalContext
          ? [regionalContext.toLowerCase()]
          : options?.inNativeGen
            ? displayNotes
            : notes;
      const spriteUrl =
        spriteNotes.length > 0
          ? resolveShowcaseSpriteUrl(p.id, spriteNotes, isShundo)
          : getPokemonSpriteUrl(p.id, isShundo);
      const fallbackUrl = getPokemonSpriteUrl(p.id, isShundo);
      const cardKey = costumeOverride
        ? `${p.id}-costume-${costumeOverride.id}`
        : regionalContext
          ? `${p.id}-${regionalContext}`
          : String(p.id);
      const hasAvailableCostumes = (COSTUMES_BY_DEX.get(p.id)?.length ?? 0) > 0;
      const rawGeoHint = getSpeciesLocationHint(p.id);
      const geoHint = rawGeoHint ? translateRegionalLocationText(rawGeoHint, lang) : undefined;

      return (
        <div
          key={cardKey}
          style={
            has
              ? { borderColor: isShundo ? 'rgba(245, 158, 11, 0.72)' : genTheme.borderColor }
              : { borderColor: 'var(--app-border-subtle)' }
          }
          className={`rounded-xl overflow-hidden border transition flex flex-col ${
            has
              ? 'bg-white shadow-xs'
              : 'bg-zinc-100/75 opacity-65'
          }`}
        >
          {/* Visible 3px generation game-color accent bar */}
          <div
            className="h-[3px] w-full shrink-0"
            style={{
              background: genTheme.barGradient,
              opacity: has ? 1 : 0.35,
            }}
          />

          {/* Top strip: ● N.° 0001 + clean compact check icon (zero overlap/clipping) */}
          <div
            style={
              has
                ? { background: genTheme.stripGradient, borderBottomColor: genTheme.borderColor }
                : undefined
            }
            className={`px-2 py-1 flex items-center justify-between gap-1 text-[10px] font-extrabold ${
              has ? 'text-zinc-900 border-b' : 'bg-zinc-200/70 text-zinc-500'
            }`}
          >
            <span className="font-mono flex items-center gap-1 whitespace-nowrap">
              <span
                style={{ background: genTheme.barGradient }}
                className="w-2 h-2 rounded-full shrink-0"
              />
              {t('N.°', 'No.')} {formatHomeNumber(p.id)}
            </span>
            <span className="flex items-center gap-0.5 shrink-0">
              {geoHint && (
                <span
                  title={t(`Exclusivo regional: ${geoHint}`, `Regional exclusive: ${geoHint}`)}
                  aria-label={t(`Regional: ${geoHint}`, `Regional: ${geoHint}`)}
                >
                  <Globe className="w-2.5 h-2.5 text-sky-600 shrink-0" />
                </span>
              )}
              {has ? (
                <CheckCircle2
                  className={`w-3.5 h-3.5 shrink-0 ${
                    isShundo ? 'text-amber-500' : 'text-rose-500'
                  }`}
                />
              ) : (
                <Circle className="w-3 h-3 shrink-0 opacity-45" />
              )}
            </span>
          </div>

          {/* Sprite body */}
          <button
            type="button"
            disabled={readOnly}
            onClick={() => toggleOwned(p, regionalContext)}
            className="px-1 pt-1 pb-1 flex-1 flex flex-col items-center justify-center text-center active:scale-95 transition"
          >
            <img
              src={spriteUrl}
              alt={getLocalizedSpeciesName(p, lang)}
              loading="lazy"
              decoding="async"
              className="w-[72px] h-[72px] object-contain"
              onError={(e) => {
                const el = e.currentTarget;
                if (el.src !== fallbackUrl) el.src = fallbackUrl;
              }}
            />
            <div className="text-[11px] font-bold text-zinc-900 truncate w-full mt-0.5 px-0.5">
              {getLocalizedSpeciesName(p, lang)}
            </div>
          </button>

          {/* Unified tappable + Forma / active form tags bar */}
          {(!readOnly || displayNotes.length > 0) && (
            <div className="px-1.5 pb-1.5 pt-0.5 flex flex-wrap items-center justify-center gap-1">
              {displayNotes.length > 0 ? (
                <button
                  type="button"
                  disabled={readOnly}
                  onClick={() => {
                    setEditingDex(p.id);
                    setCustomNoteInput('');
                  }}
                  style={{ background: genTheme.pillBg, color: genTheme.pillText }}
                  className="w-full px-2 py-0.5 rounded-full text-[9px] font-mono font-bold truncate border border-current/25 hover:brightness-110 active:scale-95 transition text-center"
                >
                  {displayNotes.slice(0, 2).map((n) => formatNoteBadge(n)).join(' ')}
                  {displayNotes.length > 2 ? ` +${displayNotes.length - 2}` : ''}
                </button>
              ) : (
                !readOnly && (
                  <button
                    type="button"
                    onClick={() => {
                      setEditingDex(p.id);
                      setCustomNoteInput('');
                    }}
                    className="w-full px-2 py-0.5 rounded-full bg-zinc-200 border border-zinc-300 text-zinc-900 text-[9px] font-bold flex items-center justify-center gap-0.5 active:scale-95 transition"
                  >
                    <Plus className="w-2.5 h-2.5 shrink-0" />
                    <span>
                      {hasAvailableCostumes
                        ? t('Forma / Disfraz', 'Form / Costume')
                        : t('Forma', 'Form')}
                    </span>
                  </button>
                )
              )}
            </div>
          )}
        </div>
      );
    };

    const editingSpecies = editingDex ? POKEDEX_BY_ID.get(editingDex) : null;
    const editingTags = editingDex ? ownedForms[editingDex] ?? [] : [];
    const editingSuggestions = editingDex ? FORM_SUGGESTIONS_BY_DEX.get(editingDex) ?? [] : [];
    const editingCostumes = editingDex ? COSTUMES_BY_DEX.get(editingDex) ?? [] : [];

    return (
      <div className="space-y-3">
        {/* Compact Collection Summary Header */}
        <div className="soft-card rounded-2xl p-3 flex items-center justify-between gap-2 luxury-accent-border">
          <div className="flex items-center gap-2.5 min-w-0">
            <div
              className={`w-9 h-9 rounded-xl flex items-center justify-center shrink-0 ${
                isShundo
                  ? 'bg-amber-400/20 text-amber-400'
                  : 'bg-rose-500/20 text-rose-400'
              }`}
            >
              {isShundo ? <Sparkles className="w-4 h-4" /> : <Award className="w-4 h-4" />}
            </div>
            <div className="min-w-0">
              <div className="text-xs font-black text-zinc-900 truncate">
                {ownerName
                  ? isShundo
                    ? t(`Shundos de ${ownerName}`, `${ownerName}'s Shundos`)
                    : t(`Nundos 0% de ${ownerName}`, `${ownerName}'s 0% Nundos`)
                  : isShundo
                    ? strings.shundos.title
                    : strings.nundos.title}
              </div>
              <div className="text-[10.5px] text-zinc-500 truncate">
                {isShundo ? strings.shundos.subtitle : strings.nundos.subtitle}
              </div>
            </div>
          </div>
          <div className="flex items-center gap-1.5 shrink-0">
            {!isShundo && (
              <button
                type="button"
                onClick={handleCopyNundoFilter}
                className="px-2.5 py-1.5 rounded-full bg-zinc-200 text-zinc-900 text-[10px] font-bold flex items-center gap-1"
                title={t(
                  'Copiar 0ataque&0defensa&0salud para Pokémon GO',
                  'Copy 0attack&0defense&0hp for Pokémon GO'
                )}
              >
                {copiedFilter ? <Check className="w-3 h-3 text-emerald-500" /> : <Copy className="w-3 h-3" />}
                <span>0% GO</span>
              </button>
            )}
            <span
              className={`px-2.5 py-1 rounded-full text-[11px] font-black ${
                isShundo
                  ? 'bg-amber-400/20 text-amber-400 border border-amber-400/35'
                  : 'bg-rose-500/20 text-rose-400 border border-rose-500/35'
              }`}
            >
              {ownedIds.length}
            </span>
          </div>
        </div>

        {/* Unified 3-tab Pokémon HOME bar: Generaciones | Nacional | Formas */}
        <div className="grid grid-cols-3 border-b border-zinc-200/80">
          {(
            [
              ['generaciones', t('Generaciones', 'Generations')],
              ['nacional', t('Nacional', 'National')],
              ['formas', t('Formas', 'Forms')],
            ] as [CollectionTab, string][]
          ).map(([key, label]) => (
            <button
              key={key}
              type="button"
              onClick={() => setActiveTab(key)}
              className={`py-2 text-xs font-bold border-b-2 transition ${
                activeTab === key ? 'team-ring team-text' : 'border-transparent text-zinc-500'
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        {/* Unified Search + Filter Bar (identical to Pokédex) */}
        <div className="rounded-2xl overflow-hidden border luxury-accent-border shadow-sm bg-white">
          <div className="px-3 py-2 flex items-center gap-2 border-b border-zinc-200/80 bg-zinc-50">
            <Search className="w-4 h-4 shrink-0 text-rose-500" />
            <input
              type="text"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder={
                isShundo
                  ? strings.shundos.searchPlaceholder
                  : strings.nundos.searchPlaceholder
              }
              className="flex-1 bg-transparent text-xs font-semibold text-zinc-900 placeholder:text-zinc-500 focus:outline-none min-w-0"
            />
            {search && (
              <button
                type="button"
                aria-label={t('Limpiar búsqueda', 'Clear search')}
                onClick={() => setSearch('')}
                className="p-0.5 rounded-full bg-zinc-200 text-zinc-700"
              >
                <X className="w-3.5 h-3.5" />
              </button>
            )}
            <button
              type="button"
              onClick={() => setSortMode((s) => (s === 'dex' ? 'name' : 'dex'))}
              className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-900 text-[10px] font-bold flex items-center gap-1 shrink-0"
            >
              <ArrowUpDown className="w-3 h-3" />
              {sortMode === 'dex' ? t('N.°', 'No.') : 'A-Z'}
            </button>
            {activeTab === 'generaciones' ? (
              <button
                type="button"
                onClick={toggleAllGenerations}
                className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-900 text-[10px] font-bold shrink-0"
              >
                {allGensExpanded ? t('Plegar', 'Collapse') : t('Desplegar', 'Expand')}
              </button>
            ) : (
              <button
                type="button"
                onClick={() => setActiveTab('generaciones')}
                className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-900 text-[10px] font-bold flex items-center gap-1 shrink-0"
              >
                <Layers className="w-3 h-3" />
                Gen
              </button>
            )}
          </div>

          <div className="bg-white px-2.5 py-2 flex items-center gap-1.5 overflow-x-auto no-scrollbar">
            {(
              [
                ['owned', t(`Tengo (${ownedIds.length})`, `Owned (${ownedIds.length})`)],
                ['all', t(`Todos (${POKEDEX.length})`, `All (${POKEDEX.length})`)],
                [
                  'missing',
                  t(
                    `Faltan (${POKEDEX.length - ownedIds.length})`,
                    `Missing (${POKEDEX.length - ownedIds.length})`
                  ),
                ],
              ] as [CollectionStatusFilter, string][]
            ).map(([k, label]) => (
              <button
                key={k}
                type="button"
                onClick={() => setStatusFilter(k)}
                className={`px-3 py-1 rounded-full text-[11px] font-bold border shrink-0 transition ${
                  statusFilter === k
                    ? 'team-pill-active'
                    : 'bg-zinc-100 border-transparent text-zinc-500'
                }`}
              >
                {label}
              </button>
            ))}
          </div>
        </div>

        {/* TAB 1: GENERACIONES (Regional-aware collapsible game-color accordions — identical logic to Pokédex) */}
        {activeTab === 'generaciones' && (
          <div className="space-y-2.5">
            {generationSections.map((gen) => {
              const genTheme = REGION_VISUAL_THEMES[gen.primaryRegion];
              const q = normalizeToken(search);
              const isOpen = Boolean(expandedGens[gen.id]) || Boolean(q);

              if (q && gen.items.length === 0) return null;

              return (
                <div
                  key={gen.id}
                  style={{
                    borderColor: genTheme.borderColor,
                    background: genTheme.accordionWash,
                  }}
                  className="soft-card rounded-2xl overflow-hidden border"
                >
                  <div className="h-[3px] w-full" style={{ background: genTheme.barGradient }} />
                  <button
                    type="button"
                    onClick={() =>
                      setExpandedGens((prev) => ({ ...prev, [gen.id]: !prev[gen.id] }))
                    }
                    className="w-full px-3 py-2.5 text-left space-y-1.5"
                  >
                    <div className="flex items-center justify-between gap-2">
                      <div className="flex items-center gap-1.5 min-w-0">
                        <span
                          className="w-2.5 h-2.5 rounded-full shrink-0"
                          style={{ background: genTheme.barGradient }}
                        />
                        <span className="text-xs font-extrabold text-zinc-900 truncate">
                          {formatGenTitle(gen)}
                        </span>
                        <span className="text-[10px] font-mono text-zinc-500 shrink-0">
                          {gen.rangeLabel}
                        </span>
                      </div>
                      <div className="flex items-center gap-1.5 shrink-0">
                        {gen.ownedRegional > 0 && (
                          <span className="px-1.5 py-0.5 rounded-full bg-zinc-200/80 text-zinc-800 text-[9px] font-bold">
                            +{gen.ownedRegional} reg.
                          </span>
                        )}
                        <span
                          style={{ background: genTheme.pillBg, color: genTheme.pillText }}
                          className="px-2 py-0.5 rounded-full text-[10px] font-black"
                        >
                          {gen.ownedNative}/{gen.total}
                        </span>
                        {isOpen ? (
                          <ChevronUp className="w-4 h-4 text-zinc-500" />
                        ) : (
                          <ChevronDown className="w-4 h-4 text-zinc-500" />
                        )}
                      </div>
                    </div>
                    <div className="h-1.5 w-full rounded-full bg-zinc-200/70 overflow-hidden">
                      <div
                        className="h-full rounded-full transition-all"
                        style={{ width: `${gen.pct}%`, background: genTheme.barGradient }}
                      />
                    </div>
                  </button>

                  {isOpen && (
                    <div className="px-2.5 pb-2.5 pt-1">
                      {gen.items.length === 0 ? (
                        <div className="py-4 text-center text-[11px] text-zinc-500">
                          {t(
                            'Ningún Pokémon en esta generación con el filtro actual.',
                            'No Pokémon in this generation match the current filter.'
                          )}
                        </div>
                      ) : (
                        <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
                          {gen.items.map((item) =>
                            renderCard(item.species, {
                              regionalContext: item.regionalContext,
                              inNativeGen: !item.regionalContext,
                            })
                          )}
                        </div>
                      )}
                    </div>
                  )}
                </div>
              );
            })}
          </div>
        )}

        {/* TAB 2: NACIONAL (all filtered species directly without artificial cut) */}
        {activeTab === 'nacional' && (
          <>
            {sortedAll.length === 0 ? (
              <div className="soft-card rounded-3xl p-6 text-center space-y-3">
                <div className="text-xs text-zinc-500">
                  {isShundo ? strings.shundos.empty : strings.nundos.empty}
                </div>
                {statusFilter === 'owned' && (
                  <button
                    type="button"
                    onClick={() => setStatusFilter('all')}
                    className="px-4 py-2 rounded-full team-btn text-xs font-bold"
                  >
                    {t(
                      `Ver los ${POKEDEX.length} Pokémon para marcar`,
                      `View all ${POKEDEX.length} Pokémon to mark`
                    )}
                  </button>
                )}
              </div>
            ) : (
              <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
                {sortedAll.flatMap((p) => {
                  if (statusFilter === 'owned') {
                    const costumesForSpecies = (ownedForms[p.id] ?? [])
                      .map((n) => getCostumeFromNote(n))
                      .filter((c): c is CostumeItem => Boolean(c));
                    if (costumesForSpecies.length > 1) {
                      return costumesForSpecies.map((c) =>
                        renderCard(p, { costumeOverride: c })
                      );
                    }
                  }
                  return [renderCard(p)];
                })}
              </div>
            )}
          </>
        )}

        {/* TAB 3: FORMAS (species with regional/form variants) */}
        {activeTab === 'formas' && (
          <>
            {formsSpecies.length === 0 ? (
              <div className="soft-card rounded-3xl p-6 text-center text-xs text-zinc-500">
                {t(
                  'No hay formas que coincidan con el filtro actual.',
                  'No forms match the current filter.'
                )}
              </div>
            ) : (
              <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
                {formsSpecies.map((p) => renderCard(p))}
              </div>
            )}
          </>
        )}

        {/* Form & Regional Tag Modal (identical UX to Pokédex) */}
        {editingSpecies && (
          <div
            className="fixed inset-0 z-50 bg-black/70 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
            onClick={() => setEditingDex(null)}
          >
            <div
              onClick={(e) => e.stopPropagation()}
              className="w-full max-w-md bg-white border luxury-accent-border rounded-3xl p-4 space-y-3 shadow-2xl"
            >
              <div className="flex items-center justify-between gap-2">
                <div className="flex items-center gap-2.5 min-w-0">
                  <img
                    src={
                      editingTags.length > 0
                        ? resolveShowcaseSpriteUrl(editingSpecies.id, editingTags, isShundo)
                        : getPokemonSpriteUrl(editingSpecies.id, isShundo)
                    }
                    alt={getLocalizedSpeciesName(editingSpecies, lang)}
                    className="w-12 h-12 object-contain shrink-0"
                  />
                  <div className="min-w-0">
                    <div className="text-sm font-black text-zinc-900 truncate">
                      {t('N.°', 'No.')} {formatHomeNumber(editingSpecies.id)}{' '}
                      {getLocalizedSpeciesName(editingSpecies, lang)}
                    </div>
                    <div className="text-[11px] text-zinc-500">
                      {t(
                        `Formas y etiquetas en ${isShundo ? 'Shundos (100% ★)' : 'Nundos (0%)'}`,
                        `Forms & tags in ${isShundo ? 'Shundos (100% ★)' : 'Nundos (0%)'}`
                      )}
                    </div>
                  </div>
                </div>
                <button
                  type="button"
                  aria-label={t('Cerrar', 'Close')}
                  onClick={() => setEditingDex(null)}
                  className="p-2 rounded-full bg-zinc-200 text-zinc-900"
                >
                  <X className="w-4 h-4" />
                </button>
              </div>

              <button
                type="button"
                disabled={readOnly}
                onClick={() => toggleOwned(editingSpecies)}
                className={`w-full py-2 rounded-full text-xs font-bold flex items-center justify-center gap-1.5 ${
                  ownedSet.has(editingSpecies.id)
                    ? 'bg-zinc-200 text-zinc-900'
                    : 'team-btn'
                }`}
              >
                <CheckCircle2 className="w-4 h-4" />
                {ownedSet.has(editingSpecies.id)
                  ? t(
                      `Quitar de ${isShundo ? 'Shundos' : '0%'}`,
                      `Remove from ${isShundo ? 'Shundos' : '0%'}`
                    )
                  : t(
                      `Marcar como ${isShundo ? 'Shundo 100% ★' : 'Nundo 0%'}`,
                      `Mark as ${isShundo ? 'Shundo 100% ★' : 'Nundo 0%'}`
                    )}
              </button>

              {editingSuggestions.length > 0 && (
                <div className="space-y-1.5">
                  <div className="text-[11px] font-bold text-zinc-600">
                    {t('Formas disponibles (//etiqueta)', 'Available forms (//tag)')}
                  </div>
                  <div className="flex flex-wrap gap-1.5">
                    {editingSuggestions.map((tag) => {
                      const active = editingTags.some(
                        (t) => normalizeToken(t) === normalizeToken(tag)
                      );
                      return (
                        <button
                          key={tag}
                          type="button"
                          disabled={readOnly}
                          onClick={() => toggleFormTag(editingSpecies.id, tag)}
                          className={`px-3 py-1 rounded-full text-xs font-mono font-bold border transition ${
                            active
                              ? 'team-pill-active'
                              : 'bg-zinc-100 border-zinc-200 text-zinc-700'
                          }`}
                        >
                          //{tag}
                        </button>
                      );
                    })}
                  </div>
                </div>
              )}

              {editingCostumes.length > 0 && (
                <div className="space-y-1.5">
                  <div className="text-[11px] font-bold text-zinc-600">
                    {t(
                      `Disfraces para exhibir en vitrina (${editingCostumes.length})`,
                      `Costumes to showcase (${editingCostumes.length})`
                    )}
                  </div>
                  <div className="grid grid-cols-3 gap-1.5 max-h-48 overflow-y-auto pr-0.5">
                    {editingCostumes.map((costume) => {
                      const noteKey = `${COSTUME_NOTE_PREFIX}${costume.id}`;
                      const active = editingTags.some(
                        (tag) => normalizeToken(tag) === normalizeToken(noteKey)
                      );
                      const cSprite =
                        getCostumeIconUrl(costume, isShundo) ??
                        getPokemonSpriteUrl(editingSpecies.id, isShundo);
                      const fallback = getPokemonSpriteUrl(editingSpecies.id, isShundo);
                      const cLabel = translateCostumeName(costume.costumeName, lang);
                      return (
                        <button
                          key={costume.id}
                          type="button"
                          disabled={readOnly}
                          onClick={() => toggleFormTag(editingSpecies.id, noteKey)}
                          className={`p-1.5 rounded-xl border flex flex-col items-center text-center transition ${
                            active
                              ? 'team-pill-active'
                              : 'bg-zinc-100 border-zinc-200 text-zinc-700'
                          }`}
                        >
                          <img
                            src={cSprite}
                            alt={cLabel}
                            loading="lazy"
                            onError={(e) => {
                              const el = e.currentTarget;
                              if (el.src !== fallback) el.src = fallback;
                            }}
                            className="w-11 h-11 object-contain"
                          />
                          <span className="text-[9.5px] font-bold leading-tight line-clamp-2 mt-0.5">
                            {cLabel}
                          </span>
                        </button>
                      );
                    })}
                  </div>
                </div>
              )}

              {editingTags.filter(
                (t) =>
                  !t.startsWith(COSTUME_NOTE_PREFIX) &&
                  !editingSuggestions.some((s) => normalizeToken(s) === normalizeToken(t))
              ).length > 0 && (
                <div className="flex flex-wrap gap-1.5">
                  {editingTags
                    .filter(
                      (t) =>
                        !t.startsWith(COSTUME_NOTE_PREFIX) &&
                        !editingSuggestions.some((s) => normalizeToken(s) === normalizeToken(t))
                    )
                    .map((t) => (
                      <button
                        key={t}
                        type="button"
                        disabled={readOnly}
                        onClick={() => toggleFormTag(editingSpecies.id, t)}
                        className="px-2.5 py-1 rounded-full team-pill-active text-xs font-mono font-bold flex items-center gap-1"
                      >
                        //{t}
                        <X className="w-3 h-3" />
                      </button>
                    ))}
                </div>
              )}

              {!readOnly && (
                <form
                  onSubmit={(e) => {
                    e.preventDefault();
                    if (!customNoteInput.trim()) return;
                    toggleFormTag(editingSpecies.id, customNoteInput);
                    setCustomNoteInput('');
                  }}
                  className="flex gap-2"
                >
                  <input
                    type="text"
                    value={customNoteInput}
                    onChange={(e) => setCustomNoteInput(e.target.value)}
                    placeholder={t(
                      'Otra forma o nota (ej: disfraz, fondo, oscuro)...',
                      'Other form or note (e.g. costume, background, shadow)...'
                    )}
                    className="flex-1 px-3 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900 placeholder:text-zinc-500 focus:outline-none"
                  />
                  <button
                    type="submit"
                    className="px-4 py-2 rounded-full team-btn text-xs font-bold shrink-0"
                  >
                    {t('Añadir', 'Add')}
                  </button>
                </form>
              )}
            </div>
          </div>
        )}
      </div>
    );
  }
);
CollectionDexPanel.displayName = 'CollectionDexPanel';

interface ShundosPanelProps {
  shundos: number[];
  shundoForms?: Record<number, string[]>;
  readOnly: boolean;
  ownerName?: string;
  onChange: (next: number[], summary: string, nextForms?: Record<number, string[]>) => void;
}

export const ShundosPanel: React.FC<ShundosPanelProps> = React.memo(
  ({ shundos, shundoForms, readOnly, ownerName, onChange }) => (
    <CollectionDexPanel
      kind="shundo"
      ownedIds={shundos}
      ownedForms={shundoForms}
      readOnly={readOnly}
      ownerName={ownerName}
      onChange={(nextIds, nextForms, summary) => onChange(nextIds, summary, nextForms)}
    />
  )
);
ShundosPanel.displayName = 'ShundosPanel';

interface NundosPanelProps {
  nundos: number[];
  nundoForms?: Record<number, string[]>;
  readOnly: boolean;
  ownerName?: string;
  onChange: (next: number[], summary: string, nextForms?: Record<number, string[]>) => void;
  onToast?: (msg: string) => void;
}

export const NundosPanel: React.FC<NundosPanelProps> = React.memo(
  ({ nundos, nundoForms, readOnly, ownerName, onChange, onToast }) => (
    <CollectionDexPanel
      kind="nundo"
      ownedIds={nundos}
      ownedForms={nundoForms}
      readOnly={readOnly}
      ownerName={ownerName}
      onChange={(nextIds, nextForms, summary) => onChange(nextIds, summary, nextForms)}
      onToast={onToast}
    />
  )
);
NundosPanel.displayName = 'NundosPanel';

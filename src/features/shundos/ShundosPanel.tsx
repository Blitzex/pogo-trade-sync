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
} from 'lucide-react';
import {
  POKEDEX,
  POKEDEX_BY_ID,
  getPokemonSpriteUrl,
  type PokemonSpecies,
} from '../../data/pokedex';
import {
  POKEMON_FORM_GROUPS,
  getSpeciesSpriteForNotes,
} from '../../data/pokemonForms';
import { normalizeToken } from '../../data/vivillon';
import {
  GENERATIONS,
  REGION_VISUAL_THEMES,
} from '../../components/PokedexGrid';
import { copyTextToClipboard } from '../../services/storageService';
import { ES_STRINGS } from '../../i18n/es';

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

export const CollectionDexPanel: React.FC<CollectionDexPanelProps> = React.memo(
  ({ kind, ownedIds, ownedForms = {}, readOnly, ownerName, onChange, onToast }) => {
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

    const matchesSearch = (p: PokemonSpecies, q: string) => {
      if (!q) return true;
      const forms = ownedForms[p.id] ?? [];
      return (
        normalizeToken(p.name).includes(q) ||
        String(p.id) === q ||
        formatHomeNumber(p.id).includes(q) ||
        forms.some((f) => normalizeToken(f).includes(q))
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
        if (sortMode === 'name') return a.name.localeCompare(b.name, 'es');
        // Owned float first only when viewing "Todos" with no search so user immediately sees their collection
        if (statusFilter === 'all' && !q && activeTab === 'nacional') {
          const ah = ownedSet.has(a.id) ? 0 : 1;
          const bh = ownedSet.has(b.id) ? 0 : 1;
          if (ah !== bh) return ah - bh;
        }
        return a.id - b.id;
      });
    }, [search, statusFilter, sortMode, ownedSet, ownedForms, activeTab]);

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
    }, [search, statusFilter, ownedSet, ownedForms]);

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

    const toggleOwned = (p: PokemonSpecies) => {
      if (readOnly) return;
      const has = ownedSet.has(p.id);
      const nextIds = has
        ? ownedIds.filter((id) => id !== p.id)
        : [...ownedIds, p.id].sort((a, b) => a - b);
      const nextForms = { ...ownedForms };
      if (has) {
        delete nextForms[p.id];
      }
      const label = isShundo ? 'Shundo 100% ★' : 'Nundo 0%';
      onChange(
        nextIds,
        nextForms,
        has ? `Quitado ${label}: ${p.name}` : `Añadido ${label}: ${p.name}`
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
          ? `Forma //${clean} quitada en ${pName}`
          : `Forma //${clean} añadida en ${pName}`
      );
    };

    const handleCopyNundoFilter = async () => {
      await copyTextToClipboard('0ataque&0defensa&0salud');
      setCopiedFilter(true);
      setTimeout(() => setCopiedFilter(false), 1800);
      onToast?.('Filtro 0% copiado: 0ataque&0defensa&0salud');
    };

    const renderCard = (p: PokemonSpecies) => {
      const has = ownedSet.has(p.id);
      const notes = ownedForms[p.id] ?? [];
      const genTheme = REGION_VISUAL_THEMES[p.region] ?? REGION_VISUAL_THEMES.Kanto;
      const spriteUrl =
        notes.length > 0
          ? getSpeciesSpriteForNotes(p.id, notes, isShundo)
          : getPokemonSpriteUrl(p.id, isShundo);
      const fallbackUrl = getPokemonSpriteUrl(p.id, isShundo);

      return (
        <div
          key={p.id}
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

          {/* Top strip: ● N.° 0001 + owned badge */}
          <div
            style={
              has
                ? { background: genTheme.stripGradient, borderBottomColor: genTheme.borderColor }
                : undefined
            }
            className={`px-2 py-1 flex items-center justify-between text-[10px] font-extrabold ${
              has ? 'text-zinc-900 border-b' : 'bg-zinc-200/70 text-zinc-500'
            }`}
          >
            <span className="font-mono flex items-center gap-1 truncate">
              <span
                style={{ background: genTheme.barGradient }}
                className="w-2 h-2 rounded-full shrink-0"
              />
              N.° {formatHomeNumber(p.id)}
            </span>
            {has ? (
              <span
                className={`px-1.5 py-0.5 rounded-full text-[8px] font-black shrink-0 ${
                  isShundo
                    ? 'bg-amber-400 text-zinc-950'
                    : 'bg-rose-600 text-white'
                }`}
              >
                {isShundo ? '100% ★' : '0%'}
              </span>
            ) : (
              <Circle className="w-2.5 h-2.5 shrink-0 opacity-45" />
            )}
          </div>

          {/* Sprite body */}
          <button
            type="button"
            disabled={readOnly}
            onClick={() => toggleOwned(p)}
            className="px-1 pt-1 pb-1 flex-1 flex flex-col items-center justify-center text-center active:scale-95 transition"
          >
            <img
              src={spriteUrl}
              alt={p.name}
              loading="lazy"
              decoding="async"
              className="w-[72px] h-[72px] object-contain"
              onError={(e) => {
                const el = e.currentTarget;
                if (el.src !== fallbackUrl) el.src = fallbackUrl;
              }}
            />
            <div className="text-[11px] font-bold text-zinc-900 truncate w-full mt-0.5 px-0.5">
              {p.name}
            </div>
          </button>

          {/* Unified tappable + Forma / active form tags bar */}
          {(!readOnly || notes.length > 0) && (
            <div className="px-1.5 pb-1.5 pt-0.5 flex flex-wrap items-center justify-center gap-1">
              {notes.length > 0 ? (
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
                  {notes.slice(0, 2).map((n) => `//${n}`).join(' ')}
                  {notes.length > 2 ? ` +${notes.length - 2}` : ''}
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
                    <span>Forma</span>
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
                  ? `${isShundo ? 'Shundos' : 'Nundos 0%'} de ${ownerName}`
                  : isShundo
                    ? ES_STRINGS.shundos.title
                    : ES_STRINGS.nundos.title}
              </div>
              <div className="text-[10.5px] text-zinc-500 truncate">
                {isShundo ? ES_STRINGS.shundos.subtitle : ES_STRINGS.nundos.subtitle}
              </div>
            </div>
          </div>
          <div className="flex items-center gap-1.5 shrink-0">
            {!isShundo && (
              <button
                type="button"
                onClick={handleCopyNundoFilter}
                className="px-2.5 py-1.5 rounded-full bg-zinc-200 text-zinc-900 text-[10px] font-bold flex items-center gap-1"
                title="Copiar 0ataque&0defensa&0salud para Pokémon GO"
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
              ['generaciones', 'Generaciones'],
              ['nacional', 'Nacional'],
              ['formas', 'Formas'],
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
                  ? ES_STRINGS.shundos.searchPlaceholder
                  : ES_STRINGS.nundos.searchPlaceholder
              }
              className="flex-1 bg-transparent text-xs font-semibold text-zinc-900 placeholder:text-zinc-500 focus:outline-none min-w-0"
            />
            {search && (
              <button
                type="button"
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
              {sortMode === 'dex' ? 'N.°' : 'A-Z'}
            </button>
            {activeTab === 'generaciones' ? (
              <button
                type="button"
                onClick={toggleAllGenerations}
                className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-900 text-[10px] font-bold shrink-0"
              >
                {allGensExpanded ? 'Plegar' : 'Desplegar'}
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
                ['owned', `Tengo (${ownedIds.length})`],
                ['all', `Todos (${POKEDEX.length})`],
                ['missing', `Faltan (${POKEDEX.length - ownedIds.length})`],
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

        {/* TAB 1: GENERACIONES (Collapsible game-color accordions — ALL species visible, zero pagination cut) */}
        {activeTab === 'generaciones' && (
          <div className="space-y-2.5">
            {GENERATIONS.map((gen) => {
              const genTheme = REGION_VISUAL_THEMES[gen.primaryRegion];
              const q = normalizeToken(search);
              const genSpecies = POKEDEX.filter(
                (p) =>
                  gen.regions.includes(p.region) &&
                  matchesStatus(p.id) &&
                  matchesSearch(p, q)
              ).sort((a, b) =>
                sortMode === 'name'
                  ? a.name.localeCompare(b.name, 'es')
                  : a.id - b.id
              );

              const totalInGen = POKEDEX.filter((p) => gen.regions.includes(p.region)).length;
              const ownedInGen = POKEDEX.filter(
                (p) => gen.regions.includes(p.region) && ownedSet.has(p.id)
              ).length;
              const pct = totalInGen > 0 ? Math.round((ownedInGen / totalInGen) * 100) : 0;
              const isOpen = Boolean(expandedGens[gen.id]) || Boolean(q);

              if (q && genSpecies.length === 0) return null;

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
                          {gen.title}
                        </span>
                        <span className="text-[10px] font-mono text-zinc-500 shrink-0">
                          {gen.rangeLabel}
                        </span>
                      </div>
                      <div className="flex items-center gap-1.5 shrink-0">
                        <span
                          style={{ background: genTheme.pillBg, color: genTheme.pillText }}
                          className="px-2 py-0.5 rounded-full text-[10px] font-black"
                        >
                          {ownedInGen}/{totalInGen}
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
                        style={{ width: `${pct}%`, background: genTheme.barGradient }}
                      />
                    </div>
                  </button>

                  {isOpen && (
                    <div className="px-2.5 pb-2.5 pt-1">
                      {genSpecies.length === 0 ? (
                        <div className="py-4 text-center text-[11px] text-zinc-500">
                          Ningún Pokémon en esta generación con el filtro actual.
                        </div>
                      ) : (
                        <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
                          {genSpecies.map((p) => renderCard(p))}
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
                  {isShundo ? ES_STRINGS.shundos.empty : ES_STRINGS.nundos.empty}
                </div>
                {statusFilter === 'owned' && (
                  <button
                    type="button"
                    onClick={() => setStatusFilter('all')}
                    className="px-4 py-2 rounded-full team-btn text-xs font-bold"
                  >
                    Ver los {POKEDEX.length} Pokémon para marcar
                  </button>
                )}
              </div>
            ) : (
              <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
                {sortedAll.map((p) => renderCard(p))}
              </div>
            )}
          </>
        )}

        {/* TAB 3: FORMAS (species with regional/form variants) */}
        {activeTab === 'formas' && (
          <>
            {formsSpecies.length === 0 ? (
              <div className="soft-card rounded-3xl p-6 text-center text-xs text-zinc-500">
                No hay formas que coincidan con el filtro actual.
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
                        ? getSpeciesSpriteForNotes(editingSpecies.id, editingTags, isShundo)
                        : getPokemonSpriteUrl(editingSpecies.id, isShundo)
                    }
                    alt={editingSpecies.name}
                    className="w-12 h-12 object-contain shrink-0"
                  />
                  <div className="min-w-0">
                    <div className="text-sm font-black text-zinc-900 truncate">
                      N.° {formatHomeNumber(editingSpecies.id)} {editingSpecies.name}
                    </div>
                    <div className="text-[11px] text-zinc-500">
                      Formas y etiquetas en {isShundo ? 'Shundos (100% ★)' : 'Nundos (0%)'}
                    </div>
                  </div>
                </div>
                <button
                  type="button"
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
                  ? `Quitar de ${isShundo ? 'Shundos' : '0%'}`
                  : `Marcar como ${isShundo ? 'Shundo 100% ★' : 'Nundo 0%'}`}
              </button>

              {editingSuggestions.length > 0 && (
                <div className="space-y-1.5">
                  <div className="text-[11px] font-bold text-zinc-600">
                    Formas disponibles (//etiqueta)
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

              {editingTags.filter(
                (t) => !editingSuggestions.some((s) => normalizeToken(s) === normalizeToken(t))
              ).length > 0 && (
                <div className="flex flex-wrap gap-1.5">
                  {editingTags
                    .filter(
                      (t) => !editingSuggestions.some((s) => normalizeToken(s) === normalizeToken(t))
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
                    placeholder="Otra forma o nota (ej: disfraz, fondo, oscuro)..."
                    className="flex-1 px-3 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900 placeholder:text-zinc-500 focus:outline-none"
                  />
                  <button
                    type="submit"
                    className="px-4 py-2 rounded-full team-btn text-xs font-bold shrink-0"
                  >
                    Añadir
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

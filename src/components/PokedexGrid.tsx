import React, { useEffect, useMemo, useRef, useState } from 'react';
import {
  Search,
  Tag,
  Plus,
  X,
  CheckCircle2,
  Circle,
  GitBranch,
  Trash2,
  ClipboardPaste,
  ChevronDown,
  ChevronUp,
  Crown,
  ArrowUpDown,
} from 'lucide-react';
import {
  EVOLUTION_CHAINS,
  POKEDEX,
  POKEDEX_BY_ID,
  REGIONS,
  formatDexNumber,
  getPokemonSpriteUrl,
  type PokemonSpecies,
  type RegionName,
} from '../data/pokedex';
import type {
  DexFilterEntry,
  FilterCategory,
  FilterConfig,
  NamedFilterEntry,
} from '../engine/pogoFilterEngine';
import { normalizeToken } from '../data/vivillon';
import { getSpeciesLocationHint } from '../data/regionalLocations';
import { POKEMON_FORM_GROUPS } from '../data/pokemonForms';

const FORM_SUGGESTIONS_BY_DEX: ReadonlyMap<number, string[]> = (() => {
  const map = new Map<number, string[]>();
  for (const g of POKEMON_FORM_GROUPS) {
    const tags: string[] = [];
    for (const v of g.variants) {
      const slug = v.regionTag
        ? v.regionTag
        : v.id.replace(/^f-\d+-/, '');
      if (slug && !tags.includes(slug)) {
        tags.push(slug);
      }
    }
    if (tags.length > 0) {
      map.set(g.dexId, tags);
    }
  }
  return map;
})();

// Pokémon with notable visual gender differences or gender-gated evolutions in Pokémon GO
const NOTABLE_GENDER_DEX_IDS = new Set<number>([
  25,  // Pikachu (cola)
  133, // Eevee (cola)
  202, // Wobbuffet
  281, // Kirlia (macho -> Gallade)
  361, // Snorunt (hembra -> Froslass)
  412, // Burmy (macho -> Mothim, hembra -> Wormadam)
  415, // Combee (hembra -> Vespiquen)
  449, // Hippopotas (color distinto)
  450, // Hippowdon (color distinto)
  521, // Unfezant (máscara macho/hembra)
  592, // Frillish (azul/rosa)
  593, // Jellicent (azul/rosa)
  667, // Litleo (evolución Pyroar)
  668, // Pyroar (melena)
  677, // Espurr (evolución Meowstic)
  678, // Meowstic (azul/blanco)
  757, // Salandit (hembra -> Salazzle)
  876, // Indeedee (macho/hembra)
  902, // Basculegion (rojo/blanco)
  915, // Lechonk (evolución Oinkologne)
  916, // Oinkologne (macho/hembra)
]);

export function getFormTagSuggestionsForSpecies(species: PokemonSpecies): string[] {
  // Alcremie (#869) has 63 cream×sweet combinations; surface concise cream & sweet tags in Pokédex notes
  if (species.id === 869) {
    return [
      'vainilla',
      'rosa',
      'te',
      'menta',
      'limon',
      'salada',
      'mezcla-rosa',
      'mezcla-caramelo',
      'tres-sabores',
      'fresa',
      'baya',
      'corazon',
      'estrella',
      'trebol',
      'flor',
      'lazo',
    ];
  }
  const merged: string[] = [];
  const seenNorm = new Set<string>();
  const addUnique = (tag: string) => {
    const norm = normalizeToken(tag);
    if (!norm || seenNorm.has(norm)) return;
    seenNorm.add(norm);
    merged.push(tag);
  };
  if (species.formSuggestions) {
    for (const s of species.formSuggestions) addUnique(s);
  }
  const fromCatalog = FORM_SUGGESTIONS_BY_DEX.get(species.id);
  if (fromCatalog) {
    for (const s of fromCatalog) addUnique(s);
  }
  if (NOTABLE_GENDER_DEX_IDS.has(species.id)) {
    addUnique('macho');
    addUnique('hembra');
  }
  return merged;
}

interface PokedexGridProps {
  config: FilterConfig;
  category: FilterCategory;
  readOnly: boolean;
  onChange: (next: FilterConfig, changeSummary: string) => void;
  onRequestImportCode?: () => void;
}

type HomeDexTab = 'regiones' | 'nacional' | 'otros';
type StatusFilter = 'all' | 'wanted' | 'noted' | 'obtained';
type SortMode = 'dex' | 'name';

function formatHomeNumber(id: number): string {
  return String(id).padStart(4, '0');
}

export const PokedexGrid: React.FC<PokedexGridProps> = React.memo(({
  config,
  category,
  readOnly,
  onChange,
  onRequestImportCode,
}) => {
  const [homeTab, setHomeTab] = useState<HomeDexTab>('nacional');
  const [search, setSearch] = useState('');
  const [region, setRegion] = useState<RegionName | 'Todas'>('Todas');
  const [statusFilter, setStatusFilter] = useState<StatusFilter>(
    config.dexEntries.length === 0 && !readOnly ? 'all' : 'wanted'
  );
  const [sortMode, setSortMode] = useState<SortMode>('dex');
  const [filtersOpen, setFiltersOpen] = useState(false);
  const [visibleLimit, setVisibleLimit] = useState(60);
  const [editingDex, setEditingDex] = useState<number | null>(null);
  const [customNoteInput, setCustomNoteInput] = useState('');
  const [newNamedToken, setNewNamedToken] = useState('');
  const [newNamedNote, setNewNamedNote] = useState('');
  const loadMoreRef = useRef<HTMLDivElement | null>(null);

  useEffect(() => {
    setStatusFilter(config.dexEntries.length === 0 && !readOnly ? 'all' : 'wanted');
    setVisibleLimit(60);
  }, [category, readOnly]);

  // Infinite scroll via IntersectionObserver (loads +60 Pokémon automatically on scroll)
  useEffect(() => {
    const el = loadMoreRef.current;
    if (!el || typeof IntersectionObserver === 'undefined') return;
    const observer = new IntersectionObserver(
      (entries) => {
        if (entries[0]?.isIntersecting) {
          setVisibleLimit((n) => n + 60);
        }
      },
      { rootMargin: '220px' }
    );
    observer.observe(el);
    return () => observer.disconnect();
  }, [homeTab, statusFilter, region, search]);

  const wantedMap = useMemo(() => {
    const map = new Map<number, DexFilterEntry>();
    for (const e of config.dexEntries) {
      map.set(e.dexId, e);
    }
    return map;
  }, [config.dexEntries]);

  const regionStats = useMemo(() => {
    return REGIONS.map((r) => {
      const mons = POKEDEX.filter((p) => p.region === r);
      const missing = mons.filter((p) => wantedMap.has(p.id)).length;
      const obtained = mons.length - missing;
      return {
        region: r,
        total: mons.length,
        obtained,
        missing,
        pct: mons.length > 0 ? Math.round((obtained / mons.length) * 100) : 0,
        complete: missing === 0,
      };
    });
  }, [wantedMap]);

  const filteredList = useMemo(() => {
    const q = normalizeToken(search);
    const list = POKEDEX.filter((p) => {
      if (region !== 'Todas' && p.region !== region) return false;
      const entry = wantedMap.get(p.id);
      if (statusFilter === 'wanted' && !entry) return false;
      if (statusFilter === 'obtained' && entry) return false;
      if (statusFilter === 'noted' && (!entry || entry.notes.length === 0)) return false;

      if (!q) return true;
      const dexStr = formatDexNumber(p.id);
      if (dexStr.includes(q) || formatHomeNumber(p.id).includes(q) || String(p.id) === q)
        return true;
      if (normalizeToken(p.name).includes(q)) return true;
      if (normalizeToken(p.region).includes(q)) return true;
      if (entry?.notes.some((n) => normalizeToken(n).includes(q))) return true;
      return false;
    });

    if (sortMode === 'name') {
      return [...list].sort((a, b) => a.name.localeCompare(b.name, 'es'));
    }
    return list;
  }, [search, region, statusFilter, sortMode, wantedMap]);

  const notedEntries = useMemo(
    () => config.dexEntries.filter((e) => e.notes.length > 0),
    [config.dexEntries]
  );

  const togglePokemon = (species: PokemonSpecies) => {
    if (readOnly) return;
    const exists = wantedMap.has(species.id);
    let nextEntries: DexFilterEntry[];
    if (exists) {
      nextEntries = config.dexEntries.filter((e) => e.dexId !== species.id);
    } else {
      nextEntries = [...config.dexEntries, { dexId: species.id, notes: [] }].sort(
        (a, b) => a.dexId - b.dexId
      );
    }
    onChange(
      { ...config, dexEntries: nextEntries },
      exists
        ? `Obtenido #${formatDexNumber(species.id)} ${species.name}`
        : `Añadido #${formatDexNumber(species.id)} ${species.name}`
    );
  };

  const toggleFamily = (species: PokemonSpecies) => {
    if (readOnly) return;
    const familyIds = EVOLUTION_CHAINS.get(species.chainId) ?? [species.id];
    const allWanted = familyIds.every((id) => wantedMap.has(id));
    let nextEntries: DexFilterEntry[];
    if (allWanted) {
      const removeSet = new Set(familyIds);
      nextEntries = config.dexEntries.filter((e) => !removeSet.has(e.dexId));
    } else {
      const map = new Map(wantedMap);
      for (const id of familyIds) {
        if (!map.has(id)) map.set(id, { dexId: id, notes: [] });
      }
      nextEntries = Array.from(map.values()).sort((a, b) => a.dexId - b.dexId);
    }
    onChange(
      { ...config, dexEntries: nextEntries },
      allWanted
        ? `Quitada familia de ${species.name}`
        : `Añadida familia de ${species.name}`
    );
  };

  const toggleNoteForDex = (dexId: number, noteText: string) => {
    if (readOnly) return;
    const clean = noteText.replace(/^\/+/, '').trim();
    if (!clean) return;
    const map = new Map(wantedMap);
    const existing = map.get(dexId) ?? { dexId, notes: [] };
    const hasNote = existing.notes.some((n) => normalizeToken(n) === normalizeToken(clean));
    const nextNotes = hasNote
      ? existing.notes.filter((n) => normalizeToken(n) !== normalizeToken(clean))
      : [...existing.notes, clean];
    map.set(dexId, { dexId, notes: nextNotes });
    const nextEntries = Array.from(map.values()).sort((a, b) => a.dexId - b.dexId);
    onChange(
      { ...config, dexEntries: nextEntries },
      `${hasNote ? 'Quitada' : 'Añadida'} nota //${clean} en #${formatDexNumber(dexId)}`
    );
  };

  const handleAddNamed = (e: React.FormEvent) => {
    e.preventDefault();
    if (readOnly) return;
    const token = newNamedToken.trim();
    if (!token) return;
    const notes = newNamedNote
      .split(',')
      .map((n) => n.replace(/^\/+/, '').trim())
      .filter(Boolean);
    const entry: NamedFilterEntry = { token, notes };
    onChange(
      { ...config, namedEntries: [...config.namedEntries, entry] },
      `Añadida entrada especial ${token}`
    );
    setNewNamedToken('');
    setNewNamedNote('');
  };

  const removeNamed = (idx: number) => {
    if (readOnly) return;
    const target = config.namedEntries[idx];
    const next = config.namedEntries.filter((_, i) => i !== idx);
    onChange(
      { ...config, namedEntries: next },
      `Quitada entrada especial ${target?.token ?? ''}`
    );
  };

  const editingSpecies = editingDex ? POKEDEX_BY_ID.get(editingDex) ?? null : null;
  const editingEntry = editingDex ? wantedMap.get(editingDex) : undefined;
  const editingLocation = editingDex ? getSpeciesLocationHint(editingDex) : undefined;

  return (
    <div className="space-y-3">
      {/* Pokémon HOME exact 3-tab underline bar: Regiones | Nacional | Otros */}
      <div className="grid grid-cols-3 border-b border-zinc-200/80">
        {(
          [
            ['regiones', 'Regiones'],
            ['nacional', 'Nacional'],
            ['otros', 'Otros'],
          ] as [HomeDexTab, string][]
        ).map(([key, label]) => (
          <button
            key={key}
            type="button"
            onClick={() => setHomeTab(key)}
            className={`py-2 text-xs font-bold border-b-2 transition ${
              homeTab === key
                ? 'team-ring team-text'
                : 'border-transparent text-zinc-500'
            }`}
          >
            {label}
          </button>
        ))}
      </div>

      {/* TAB 1: REGIONES (Exact Pokémon HOME pill rows + progress bars + crowns!) */}
      {homeTab === 'regiones' && (
        <div className="space-y-2">
          {regionStats.map((st) => (
            <button
              key={st.region}
              type="button"
              onClick={() => {
                setRegion(st.region);
                setHomeTab('nacional');
                setVisibleLimit(60);
              }}
              className="w-full soft-card rounded-full px-4 py-3 text-left transition active:scale-[0.99] overflow-hidden relative"
            >
              <div className="flex items-center justify-between gap-2">
                <div className="flex items-center gap-2.5 min-w-0">
                  <span className="w-2.5 h-2.5 rounded-full team-btn shrink-0" />
                  <span className="text-sm font-bold text-zinc-900 truncate">
                    Pokédex de {st.region}
                  </span>
                </div>
                <div className="flex items-center gap-1.5 shrink-0 font-mono text-xs font-bold">
                  {st.complete && <Crown className="w-4 h-4 text-amber-400" />}
                  <span className="text-zinc-900">{st.obtained}</span>
                  <span className="text-zinc-500">/{st.total}</span>
                </div>
              </div>
              {/* Slim Pokémon HOME progress bar along bottom of pill */}
              <div className="mt-2 h-1 w-full rounded-full bg-zinc-200/80 overflow-hidden">
                <div
                  className="h-full rounded-full team-btn transition-all"
                  style={{ width: `${st.pct}%` }}
                />
              </div>
            </button>
          ))}
        </div>
      )}

      {/* TAB 2: NACIONAL (Exact Pokémon HOME full-width Buscar bar + 3-col N.° 0001 cards!) */}
      {homeTab === 'nacional' && (
        <div className="space-y-2.5">
          {/* Pokémon HOME Full-Width Team-Colored Search & Filter Bar */}
          <div className="rounded-2xl overflow-hidden border border-zinc-200/80 shadow-sm">
            <div className="team-btn px-3 py-2 flex items-center gap-2">
              <Search className="w-4 h-4 shrink-0 opacity-90" />
              <input
                type="text"
                value={search}
                onChange={(e) => {
                  setSearch(e.target.value);
                  setVisibleLimit(60);
                }}
                placeholder="Buscar Pokémon, nº (083) o nota..."
                className="flex-1 bg-transparent text-xs font-semibold placeholder:opacity-75 focus:outline-none min-w-0"
              />
              {search && (
                <button
                  type="button"
                  onClick={() => setSearch('')}
                  className="p-0.5 rounded-full hover:bg-black/15"
                >
                  <X className="w-3.5 h-3.5" />
                </button>
              )}
              <button
                type="button"
                aria-label="Ordenar"
                onClick={() => setSortMode((s) => (s === 'dex' ? 'name' : 'dex'))}
                className="px-2 py-0.5 rounded-full bg-black/15 text-[10px] font-bold flex items-center gap-1 shrink-0"
                title="Cambiar orden N.° / A-Z"
              >
                <ArrowUpDown className="w-3 h-3" />
                {sortMode === 'dex' ? 'N.°' : 'A-Z'}
              </button>
              <button
                type="button"
                aria-label="Desplegar filtros"
                onClick={() => setFiltersOpen((v) => !v)}
                className="w-6 h-6 rounded-full border border-current/40 flex items-center justify-center shrink-0"
              >
                {filtersOpen ? (
                  <ChevronUp className="w-3.5 h-3.5" />
                ) : (
                  <ChevronDown className="w-3.5 h-3.5" />
                )}
              </button>
            </div>

            {/* Active quick strip */}
            <div className="bg-white px-2.5 py-2 flex items-center gap-1.5 overflow-x-auto no-scrollbar">
              {(
                [
                  ['wanted', `Faltan (${config.dexEntries.length})`],
                  ['all', `Todos (${POKEDEX.length})`],
                  ['obtained', `Tengo (${POKEDEX.length - config.dexEntries.length})`],
                  ['noted', `Notas (${notedEntries.length})`],
                ] as [StatusFilter, string][]
              ).map(([key, label]) => (
                <button
                  key={key}
                  type="button"
                  onClick={() => {
                    setStatusFilter(key);
                    setVisibleLimit(60);
                  }}
                  className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-bold border transition ${
                    statusFilter === key
                      ? 'team-pill-active'
                      : 'bg-zinc-100 border-transparent text-zinc-500'
                  }`}
                >
                  {label}
                </button>
              ))}

              {region !== 'Todas' && (
                <button
                  type="button"
                  onClick={() => setRegion('Todas')}
                  className="shrink-0 px-2.5 py-1 rounded-full text-[11px] font-bold team-btn flex items-center gap-1"
                >
                  {region}
                  <X className="w-3 h-3" />
                </button>
              )}
            </div>

            {filtersOpen && (
              <div className="bg-zinc-50 px-2.5 py-2 border-t border-zinc-200/80 flex gap-1.5 overflow-x-auto no-scrollbar">
                {(['Todas', ...REGIONS] as const).map((r) => (
                  <button
                    key={r}
                    type="button"
                    onClick={() => {
                      setRegion(r);
                      setVisibleLimit(60);
                    }}
                    className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-semibold border transition ${
                      region === r
                        ? 'team-pill-active'
                        : 'bg-white border-zinc-200 text-zinc-500'
                    }`}
                  >
                    {r}
                  </button>
                ))}
              </div>
            )}
          </div>

          {/* Empty state CTA */}
          {!readOnly && config.dexEntries.length === 0 && onRequestImportCode && (
            <div className="soft-card rounded-2xl p-3.5 flex flex-col sm:flex-row items-center justify-between gap-2">
              <div className="text-xs text-zinc-700 text-center sm:text-left">
                <strong>Tu lista está vacía (0 Pokémon).</strong> Pega tu código o toca los que buscas.
              </div>
              <button
                type="button"
                onClick={onRequestImportCode}
                className="shrink-0 px-3.5 py-1.5 rounded-full team-btn text-xs font-bold flex items-center gap-1.5"
              >
                <ClipboardPaste className="w-3.5 h-3.5" />
                Pegar mi código personalizado de Pokémon GO
              </button>
            </div>
          )}

          {/* EXACT Pokémon HOME National Pokédex 3-Column Grid */}
          <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
            {filteredList.slice(0, visibleLimit).map((p) => {
              const entry = wantedMap.get(p.id);
              const isWanted = Boolean(entry);

              return (
                <div
                  key={p.id}
                  className={`rounded-xl overflow-hidden border transition flex flex-col ${
                    isWanted
                      ? 'bg-white border-zinc-200/90 shadow-xs'
                      : 'bg-zinc-100/75 border-zinc-200/60 opacity-60'
                  }`}
                >
                  {/* Pokémon HOME colored top strip: ● N.° 0001 + note icon */}
                  <div
                    className={`px-2 py-1 flex items-center justify-between text-[10px] font-extrabold ${
                      isWanted ? 'team-pill-active border-b' : 'bg-zinc-200/70 text-zinc-500'
                    }`}
                  >
                    <span className="font-mono flex items-center gap-1 truncate">
                      <span
                        className={`w-2 h-2 rounded-full shrink-0 ${
                          isWanted ? 'team-btn' : 'bg-emerald-500'
                        }`}
                      />
                      N.° {formatHomeNumber(p.id)}
                    </span>
                    {!readOnly ? (
                      <button
                        type="button"
                        aria-label={`Notas de ${p.name}`}
                        onClick={() => {
                          setEditingDex(p.id);
                          setCustomNoteInput('');
                        }}
                        className="p-0.5 rounded hover:bg-black/15 shrink-0"
                        title="Notas y familia"
                      >
                        <Tag className="w-2.5 h-2.5" />
                      </button>
                    ) : isWanted ? (
                      <Circle className="w-3 h-3 shrink-0" />
                    ) : (
                      <CheckCircle2 className="w-3 h-3 text-emerald-500 shrink-0" />
                    )}
                  </div>

                  {/* Tall Clean Pokémon HOME Sprite Body */}
                  <button
                    type="button"
                    disabled={readOnly}
                    onClick={() => togglePokemon(p)}
                    className="px-1.5 pt-2 pb-1.5 flex-1 flex flex-col items-center justify-center text-center active:scale-95 transition"
                  >
                    <img
                      src={getPokemonSpriteUrl(p.id, category === 'shiny')}
                      alt={p.name}
                      loading="lazy"
                      decoding="async"
                      className="w-20 h-20 object-contain"
                    />
                    <div className="text-[11px] font-bold text-zinc-900 truncate w-full mt-1">
                      {p.name}
                    </div>
                    {entry && entry.notes.length > 0 && (
                      <div className="flex flex-wrap justify-center gap-0.5 mt-0.5">
                        {entry.notes.slice(0, 2).map((n) => (
                          <span
                            key={n}
                            className="px-1.5 rounded-full team-pill-active text-[9px] font-mono font-semibold"
                          >
                            //{n}
                          </span>
                        ))}
                      </div>
                    )}
                  </button>
                </div>
              );
            })}
          </div>

          {filteredList.length > visibleLimit && (
            <div ref={loadMoreRef} className="pt-1">
              <button
                type="button"
                onClick={() => setVisibleLimit((n) => n + 90)}
                className="w-full py-2.5 rounded-full bg-white border border-zinc-200 text-xs font-bold text-zinc-700"
              >
                Mostrar más ({filteredList.length - visibleLimit} restantes)
              </button>
            </div>
          )}
        </div>
      )}

      {/* TAB 3: OTROS (Pokémon HOME pill rows for Special Named Entries & Notes!) */}
      {homeTab === 'otros' && (
        <div className="space-y-3">
          {!readOnly && (
            <form onSubmit={handleAddNamed} className="soft-card rounded-2xl p-3 space-y-2">
              <div className="text-xs font-bold text-zinc-800">
                Añadir entrada especial (+mr.mime, raichu, disfraz...)
              </div>
              <div className="flex gap-1.5">
                <input
                  type="text"
                  value={newNamedToken}
                  onChange={(e) => setNewNamedToken(e.target.value)}
                  placeholder="Ej: +mr.mime"
                  className="flex-1 px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900"
                />
                <input
                  type="text"
                  value={newNamedNote}
                  onChange={(e) => setNewNamedNote(e.target.value)}
                  placeholder="Nota (galar)"
                  className="flex-1 px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900"
                />
                <button
                  type="submit"
                  className="px-3.5 py-1.5 rounded-full team-btn text-xs font-bold flex items-center gap-1"
                >
                  <Plus className="w-3.5 h-3.5" />
                  OK
                </button>
              </div>
            </form>
          )}

          <div className="space-y-1.5">
            {config.namedEntries.map((ne, idx) => (
              <div
                key={`${ne.token}-${idx}`}
                className="soft-card rounded-full px-4 py-2.5 flex items-center justify-between gap-2"
              >
                <div className="flex items-center gap-2 min-w-0">
                  <span className="w-2.5 h-2.5 rounded-full team-btn shrink-0" />
                  <span className="text-xs font-mono font-bold text-zinc-900 truncate">
                    {ne.token}
                  </span>
                  {ne.notes.map((n) => (
                    <span
                      key={n}
                      className="px-2 py-0.5 rounded-full team-pill-active text-[10px] font-mono font-semibold"
                    >
                      //{n}
                    </span>
                  ))}
                </div>
                {!readOnly && (
                  <button
                    type="button"
                    onClick={() => removeNamed(idx)}
                    className="text-zinc-400 hover:text-rose-500 p-1"
                  >
                    <Trash2 className="w-3.5 h-3.5" />
                  </button>
                )}
              </div>
            ))}

            {notedEntries.map((e) => {
              const sp = POKEDEX_BY_ID.get(e.dexId);
              return (
                <button
                  key={e.dexId}
                  type="button"
                  onClick={() => {
                    setEditingDex(e.dexId);
                    setCustomNoteInput('');
                  }}
                  className="w-full soft-card rounded-full px-4 py-2 flex items-center justify-between gap-2 text-left"
                >
                  <div className="flex items-center gap-2 min-w-0">
                    <img
                      src={getPokemonSpriteUrl(e.dexId, category === 'shiny')}
                      alt={sp?.name ?? ''}
                      loading="lazy"
                      decoding="async"
                      className="w-7 h-7 object-contain shrink-0"
                    />
                    <span className="text-xs font-bold text-zinc-900 truncate">
                      N.° {formatHomeNumber(e.dexId)} {sp?.name}
                    </span>
                  </div>
                  <div className="flex gap-1 shrink-0">
                    {e.notes.map((n) => (
                      <span
                        key={n}
                        className="px-2 py-0.5 rounded-full team-pill-active text-[10px] font-mono font-semibold"
                      >
                        //{n}
                      </span>
                    ))}
                  </div>
                </button>
              );
            })}

            {config.namedEntries.length === 0 && notedEntries.length === 0 && (
              <div className="text-center py-8 text-xs text-zinc-500">
                No tienes notas ni entradas especiales todavía.
              </div>
            )}
          </div>
        </div>
      )}

      {/* Detail & Notes Modal */}
      {editingSpecies && (
        <div
          className="fixed inset-0 z-50 bg-black/60 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
          onClick={() => setEditingDex(null)}
        >
          <div
            className="w-full max-w-md bg-white border border-zinc-200 rounded-3xl p-5 space-y-4 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-3">
                <img
                  src={getPokemonSpriteUrl(editingSpecies.id, category === 'shiny')}
                  alt={editingSpecies.name}
                  className="w-12 h-12 object-contain"
                />
                <div>
                  <h3 className="text-base font-extrabold text-zinc-900">
                    N.° {formatHomeNumber(editingSpecies.id)} {editingSpecies.name}
                  </h3>
                  <p className="text-xs text-zinc-500">
                    {editingSpecies.region}
                    {editingLocation ? ` · ${editingLocation}` : ''}
                  </p>
                </div>
              </div>
              <button
                type="button"
                onClick={() => setEditingDex(null)}
                className="p-2 rounded-full bg-zinc-100 text-zinc-600"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <div className="flex gap-2">
              <button
                type="button"
                onClick={() => togglePokemon(editingSpecies)}
                className={`flex-1 py-2.5 rounded-full text-xs font-bold ${
                  editingEntry ? 'bg-zinc-100 text-zinc-800' : 'team-btn'
                }`}
              >
                {editingEntry ? 'Marcar obtenido (quitar)' : 'Añadir a mi lista'}
              </button>
              <button
                type="button"
                onClick={() => toggleFamily(editingSpecies)}
                className="px-3.5 py-2.5 rounded-full bg-zinc-100 text-zinc-800 text-xs font-bold flex items-center gap-1"
              >
                <GitBranch className="w-3.5 h-3.5" />
                Familia
              </button>
            </div>

            {(() => {
              const speciesForms = getFormTagSuggestionsForSpecies(editingSpecies);
              const existingNotes = editingEntry?.notes ?? [];
              const extraNotes = existingNotes.filter(
                (n) => !speciesForms.some((s) => normalizeToken(s) === normalizeToken(n))
              );
              return (
                <div className="space-y-2">
                  {speciesForms.length > 0 ? (
                    <>
                      <div className="text-xs font-bold text-zinc-700">
                        Formas disponibles (//etiqueta)
                      </div>
                      <div className="flex flex-wrap gap-1.5">
                        {speciesForms.map((sug) => {
                          const active = existingNotes.some(
                            (n) => normalizeToken(n) === normalizeToken(sug)
                          );
                          return (
                            <button
                              key={sug}
                              type="button"
                              onClick={() => toggleNoteForDex(editingSpecies.id, sug)}
                              className={`px-3 py-1 rounded-full text-xs font-mono font-semibold border ${
                                active
                                  ? 'team-pill-active'
                                  : 'bg-zinc-50 border-zinc-200 text-zinc-600'
                              }`}
                            >
                              //{sug}
                            </button>
                          );
                        })}
                      </div>
                    </>
                  ) : (
                    <div className="text-xs font-bold text-zinc-700">
                      Notas personales en código (sin formas alternas)
                    </div>
                  )}

                  {extraNotes.length > 0 && (
                    <div className="flex flex-wrap gap-1.5">
                      {extraNotes.map((note) => (
                        <button
                          key={note}
                          type="button"
                          onClick={() => toggleNoteForDex(editingSpecies.id, note)}
                          className="px-3 py-1 rounded-full text-xs font-mono font-semibold border team-pill-active"
                        >
                          //{note} ✕
                        </button>
                      ))}
                    </div>
                  )}

                  <div className="flex gap-1.5 pt-1">
                    <input
                      type="text"
                      value={customNoteInput}
                      onChange={(e) => setCustomNoteInput(e.target.value)}
                      placeholder="Otra nota (ej: disfraz, fondo)..."
                      className="flex-1 px-3 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900"
                    />
                    <button
                      type="button"
                      onClick={() => {
                        if (customNoteInput.trim()) {
                          toggleNoteForDex(editingSpecies.id, customNoteInput);
                          setCustomNoteInput('');
                        }
                      }}
                      className="px-4 py-2 rounded-full team-btn text-xs font-bold"
                    >
                      Añadir
                    </button>
                  </div>
                </div>
              );
            })()}
          </div>
        </div>
      )}
    </div>
  );
});

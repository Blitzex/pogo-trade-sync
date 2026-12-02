import React, { useEffect, useMemo, useState } from 'react';
import {
  Search,
  Tag,
  Plus,
  X,
  CheckCircle2,
  Circle,
  GitBranch,
  Sparkles,
  Trash2,
  ClipboardPaste,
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

interface PokedexGridProps {
  config: FilterConfig;
  category: FilterCategory;
  readOnly: boolean;
  onChange: (next: FilterConfig, changeSummary: string) => void;
  onRequestImportCode?: () => void;
}

type StatusFilter = 'all' | 'wanted' | 'noted' | 'obtained';

export const PokedexGrid: React.FC<PokedexGridProps> = ({
  config,
  category,
  readOnly,
  onChange,
  onRequestImportCode,
}) => {
  const [search, setSearch] = useState('');
  const [region, setRegion] = useState<RegionName | 'Todas'>('Todas');
  const [statusFilter, setStatusFilter] = useState<StatusFilter>(
    config.dexEntries.length === 0 && !readOnly ? 'all' : 'wanted'
  );
  const [visibleLimit, setVisibleLimit] = useState(60);
  const [editingDex, setEditingDex] = useState<number | null>(null);
  const [customNoteInput, setCustomNoteInput] = useState('');
  const [showAddNamed, setShowAddNamed] = useState(false);
  const [newNamedToken, setNewNamedToken] = useState('');
  const [newNamedNote, setNewNamedNote] = useState('');

  useEffect(() => {
    setStatusFilter(config.dexEntries.length === 0 && !readOnly ? 'all' : 'wanted');
    setVisibleLimit(60);
  }, [category, readOnly]);

  const wantedMap = useMemo(() => {
    const map = new Map<number, DexFilterEntry>();
    for (const e of config.dexEntries) {
      map.set(e.dex, e);
    }
    return map;
  }, [config.dexEntries]);

  const filteredList = useMemo(() => {
    const q = normalizeToken(search);
    return POKEDEX.filter((p) => {
      if (region !== 'Todas' && p.region !== region) return false;
      const entry = wantedMap.get(p.id);
      if (statusFilter === 'wanted' && !entry) return false;
      if (statusFilter === 'obtained' && entry) return false;
      if (statusFilter === 'noted' && (!entry || entry.notes.length === 0)) return false;

      if (!q) return true;
      const dexStr = formatDexNumber(p.id);
      if (dexStr.includes(q) || String(p.id) === q) return true;
      if (normalizeToken(p.name).includes(q)) return true;
      if (normalizeToken(p.region).includes(q)) return true;
      if (entry?.notes.some((n) => normalizeToken(n).includes(q))) return true;
      return false;
    });
  }, [search, region, statusFilter, wantedMap]);

  const togglePokemon = (species: PokemonSpecies) => {
    if (readOnly) return;
    const exists = wantedMap.has(species.id);
    let nextEntries: DexFilterEntry[];
    if (exists) {
      nextEntries = config.dexEntries.filter((e) => e.dex !== species.id);
    } else {
      nextEntries = [...config.dexEntries, { dex: species.id, notes: [] }].sort(
        (a, b) => a.dex - b.dex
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
      nextEntries = config.dexEntries.filter((e) => !removeSet.has(e.dex));
    } else {
      const map = new Map(wantedMap);
      for (const id of familyIds) {
        if (!map.has(id)) map.set(id, { dex: id, notes: [] });
      }
      nextEntries = Array.from(map.values()).sort((a, b) => a.dex - b.dex);
    }
    onChange(
      { ...config, dexEntries: nextEntries },
      allWanted
        ? `Quitada familia de ${species.name}`
        : `Añadida familia de ${species.name}`
    );
  };

  const toggleNoteForDex = (dex: number, noteText: string) => {
    if (readOnly) return;
    const clean = noteText.replace(/^\/+/, '').trim();
    if (!clean) return;
    const map = new Map(wantedMap);
    const existing = map.get(dex) ?? { dex, notes: [] };
    const hasNote = existing.notes.some((n) => normalizeToken(n) === normalizeToken(clean));
    const nextNotes = hasNote
      ? existing.notes.filter((n) => normalizeToken(n) !== normalizeToken(clean))
      : [...existing.notes, clean];
    map.set(dex, { dex, notes: nextNotes });
    const nextEntries = Array.from(map.values()).sort((a, b) => a.dex - b.dex);
    onChange(
      { ...config, dexEntries: nextEntries },
      `${hasNote ? 'Quitada' : 'Añadida'} nota //${clean} en #${formatDexNumber(dex)}`
    );
  };

  const handleAddNamed = () => {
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
    setShowAddNamed(false);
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

  const notedCount = useMemo(
    () => config.dexEntries.filter((e) => e.notes.length > 0).length,
    [config.dexEntries]
  );

  return (
    <div className="space-y-3">
      {/* Clean Search + Pill Filters (Pokémon HOME style) */}
      <div className="space-y-2.5">
        <div className="relative">
          <Search className="w-4 h-4 text-zinc-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={search}
            onChange={(e) => {
              setSearch(e.target.value);
              setVisibleLimit(60);
            }}
            placeholder="Buscar Pokémon, nº (083) o nota..."
            className="w-full pl-10 pr-10 py-2.5 rounded-full bg-white border border-zinc-200/90 text-sm text-zinc-900 placeholder:text-zinc-400 shadow-xs focus:outline-none focus:border-zinc-400"
          />
          {search && (
            <button
              type="button"
              onClick={() => setSearch('')}
              className="absolute right-3.5 top-1/2 -translate-y-1/2 text-zinc-400"
            >
              <X className="w-4 h-4" />
            </button>
          )}
        </div>

        <div className="flex gap-1.5 overflow-x-auto no-scrollbar pb-0.5">
          {(
            [
              ['wanted', `Me faltan (${config.dexEntries.length})`],
              ['noted', `Con notas (${notedCount})`],
              ['all', `Todos (${POKEDEX.length})`],
              ['obtained', `Ya tengo (${POKEDEX.length - config.dexEntries.length})`],
            ] as [StatusFilter, string][]
          ).map(([key, label]) => (
            <button
              key={key}
              type="button"
              onClick={() => {
                setStatusFilter(key);
                setVisibleLimit(60);
              }}
              className={`shrink-0 px-3.5 py-1.5 rounded-full text-xs font-bold border transition ${
                statusFilter === key
                  ? 'team-btn border-transparent'
                  : 'bg-white border-zinc-200 text-zinc-600'
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        <div className="flex gap-1.5 overflow-x-auto no-scrollbar">
          {(['Todas', ...REGIONS] as const).map((r) => (
            <button
              key={r}
              type="button"
              onClick={() => {
                setRegion(r);
                setVisibleLimit(60);
              }}
              className={`shrink-0 px-3 py-1 rounded-full text-[11px] font-semibold border transition ${
                region === r
                  ? 'team-pill-active'
                  : 'bg-white border-zinc-200 text-zinc-500'
              }`}
            >
              {r}
            </button>
          ))}
        </div>
      </div>

      {/* Special Named Entries (compact white card, only when present or adding) */}
      {(config.namedEntries.length > 0 || showAddNamed) && (
        <div className="soft-card rounded-3xl p-3 space-y-2">
          <div className="flex items-center justify-between">
            <span className="text-xs font-bold text-zinc-700 flex items-center gap-1.5">
              <Sparkles className="w-3.5 h-3.5 team-text" />
              Entradas especiales ({config.namedEntries.length})
            </span>
            {!readOnly && (
              <button
                type="button"
                onClick={() => setShowAddNamed((v) => !v)}
                className="text-xs font-bold team-text flex items-center gap-0.5"
              >
                <Plus className="w-3.5 h-3.5" />
                Añadir
              </button>
            )}
          </div>

          {showAddNamed && !readOnly && (
            <div className="flex flex-wrap gap-1.5">
              <input
                type="text"
                value={newNamedToken}
                onChange={(e) => setNewNamedToken(e.target.value)}
                placeholder="Ej: +mr.mime, raichu"
                className="flex-1 min-w-[120px] px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900"
              />
              <input
                type="text"
                value={newNamedNote}
                onChange={(e) => setNewNamedNote(e.target.value)}
                placeholder="Nota (galar, alola)"
                className="flex-1 min-w-[100px] px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900"
              />
              <button
                type="button"
                onClick={handleAddNamed}
                className="px-3.5 py-1.5 rounded-full team-btn text-xs font-bold"
              >
                OK
              </button>
            </div>
          )}

          <div className="flex flex-wrap gap-1.5">
            {config.namedEntries.map((ne, idx) => (
              <span
                key={`${ne.token}-${idx}`}
                className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-zinc-100 text-xs font-mono text-zinc-800"
              >
                <span>{ne.token}</span>
                {ne.notes.map((n) => (
                  <span
                    key={n}
                    className="text-[10px] px-1.5 py-0.5 rounded-full team-pill-active font-semibold"
                  >
                    //{n}
                  </span>
                ))}
                {!readOnly && (
                  <button
                    type="button"
                    onClick={() => removeNamed(idx)}
                    className="text-zinc-400 hover:text-rose-500"
                  >
                    <Trash2 className="w-3 h-3" />
                  </button>
                )}
              </span>
            ))}
          </div>
        </div>
      )}

      {/* Empty state CTA */}
      {!readOnly && config.dexEntries.length === 0 && onRequestImportCode && (
        <div className="soft-card rounded-3xl p-4 flex flex-col sm:flex-row items-center justify-between gap-2.5">
          <div className="text-xs text-zinc-700 text-center sm:text-left">
            <strong>Tu lista está vacía (0 Pokémon).</strong> Pega tu código o toca los Pokémon que buscas.
          </div>
          <button
            type="button"
            onClick={onRequestImportCode}
            className="shrink-0 px-4 py-2 rounded-full team-btn text-xs font-bold flex items-center gap-1.5"
          >
            <ClipboardPaste className="w-3.5 h-3.5" />
            Pegar mi código personalizado de Pokémon GO
          </button>
        </div>
      )}

      {/* Pokémon HOME-style 3-Column Clean Square Cards */}
      <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2.5">
        {filteredList.slice(0, visibleLimit).map((p) => {
          const entry = wantedMap.get(p.id);
          const isWanted = Boolean(entry);
          const locHint = getSpeciesLocationHint(p.id);

          return (
            <div
              key={p.id}
              className={`rounded-2xl overflow-hidden border transition shadow-xs flex flex-col ${
                isWanted
                  ? 'bg-white border-zinc-200/90'
                  : 'bg-zinc-100/75 border-zinc-200/60 opacity-65'
              }`}
            >
              {/* Pokémon HOME pastel top strip: N.° 001 + status + tiny note icon */}
              <div
                className={`px-2 py-1 flex items-center justify-between text-[10px] font-bold ${
                  isWanted ? 'team-pill-active border-b' : 'bg-zinc-200/70 text-zinc-500'
                }`}
              >
                <span className="font-mono">N.° {formatDexNumber(p.id)}</span>
                <div className="flex items-center gap-1">
                  {!readOnly && (
                    <button
                      type="button"
                      aria-label={`Notas de ${p.name}`}
                      onClick={() => {
                        setEditingDex(p.id);
                        setCustomNoteInput('');
                      }}
                      className="p-0.5 rounded hover:bg-black/10"
                      title="Notas y familia evolutiva"
                    >
                      <Tag className="w-3 h-3" />
                    </button>
                  )}
                  {isWanted ? (
                    <Circle className="w-3.5 h-3.5" />
                  ) : (
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600" />
                  )}
                </div>
              </div>

              {/* Clean Sprite + Name tap area */}
              <button
                type="button"
                disabled={readOnly}
                onClick={() => togglePokemon(p)}
                className="p-2 flex-1 flex flex-col items-center justify-center text-center active:scale-95 transition"
              >
                <img
                  src={getPokemonSpriteUrl(p.id, category === 'shiny')}
                  alt={p.name}
                  loading="lazy"
                  className="w-16 h-16 object-contain"
                />
                <div className="text-xs font-bold text-zinc-900 truncate w-full mt-1">
                  {p.name}
                </div>
                {entry && entry.notes.length > 0 ? (
                  <div className="flex flex-wrap justify-center gap-0.5 mt-0.5">
                    {entry.notes.slice(0, 2).map((n) => (
                      <span
                        key={n}
                        className="px-1.5 py-0.2 rounded-full bg-zinc-100 text-[9px] font-mono text-zinc-600"
                      >
                        //{n}
                      </span>
                    ))}
                  </div>
                ) : locHint ? (
                  <div className="text-[9px] text-zinc-400 truncate w-full mt-0.5">
                    {locHint}
                  </div>
                ) : null}
              </button>
            </div>
          );
        })}
      </div>

      {filteredList.length > visibleLimit && (
        <button
          type="button"
          onClick={() => setVisibleLimit((n) => n + 90)}
          className="w-full py-2.5 rounded-full bg-white border border-zinc-200 text-xs font-bold text-zinc-700 shadow-xs"
        >
          Mostrar más ({filteredList.length - visibleLimit} restantes)
        </button>
      )}

      {/* Clean Light Detail & Notes Modal */}
      {editingSpecies && (
        <div
          className="fixed inset-0 z-50 bg-zinc-950/45 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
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
                    #{formatDexNumber(editingSpecies.id)} {editingSpecies.name}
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

            <div className="space-y-2">
              <div className="text-xs font-bold text-zinc-700">Notas en código (//región)</div>
              <div className="flex flex-wrap gap-1.5">
                {(editingSpecies.formSuggestions ?? ['kanto', 'alola', 'galar', 'hisui', 'paldea', 'hembra', 'macho']).map(
                  (sug) => {
                    const active = editingEntry?.notes.some(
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
                  }
                )}
              </div>

              <div className="flex gap-1.5 pt-1">
                <input
                  type="text"
                  value={customNoteInput}
                  onChange={(e) => setCustomNoteInput(e.target.value)}
                  placeholder="Otra nota (ej: arena, disfraz)..."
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
          </div>
        </div>
      )}
    </div>
  );
};

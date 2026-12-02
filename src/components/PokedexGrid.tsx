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

  // Keep status filter sensible when switching between Cienes/Shinies or Mi lista/Amigo
  useEffect(() => {
    setStatusFilter(config.dexEntries.length === 0 && !readOnly ? 'all' : 'wanted');
    setVisibleLimit(60);
  }, [category, readOnly]);
  const [editingDex, setEditingDex] = useState<number | null>(null);
  const [customNoteInput, setCustomNoteInput] = useState('');
  const [showAddNamed, setShowAddNamed] = useState(false);
  const [newNamedToken, setNewNamedToken] = useState('');
  const [newNamedNote, setNewNamedNote] = useState('');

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

  const editingSpecies = editingDex ? POKEDEX_BY_ID.get(editingDex) : null;
  const editingEntry = editingDex ? wantedMap.get(editingDex) : null;
  const accentWanted =
    category === 'hundo'
      ? 'border-cyan-500/60 bg-cyan-950/35 shadow-cyan-500/10'
      : 'border-amber-400/60 bg-amber-950/30 shadow-amber-500/10';

  return (
    <div className="space-y-3">
      {/* Search + Quick Filters */}
      <div className="space-y-2">
        <div className="relative">
          <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={search}
            onChange={(e) => {
              setSearch(e.target.value);
              setVisibleLimit(60);
            }}
            placeholder="Buscar Pokémon, nº (083) o nota (galar, hembra, arena)..."
            className="w-full pl-9 pr-9 py-2.5 rounded-xl bg-slate-900 border border-slate-800 text-sm focus:outline-none focus:border-cyan-400"
          />
          {search && (
            <button
              type="button"
              onClick={() => setSearch('')}
              aria-label="Limpiar búsqueda"
              className="absolute right-2.5 top-1/2 -translate-y-1/2 text-slate-400 hover:text-white"
            >
              <X className="w-4 h-4" />
            </button>
          )}
        </div>

        <div className="flex gap-1.5 overflow-x-auto pb-1 no-scrollbar">
          {([
            ['wanted', `Me faltan (${config.dexEntries.length})`],
            ['noted', `Con notas // (${config.dexEntries.filter((e) => e.notes.length > 0).length})`],
            ['all', 'Todos (1025)'],
            ['obtained', `Ya tengo (${1025 - config.dexEntries.length})`],
          ] as [StatusFilter, string][]).map(([key, label]) => (
            <button
              key={key}
              type="button"
              onClick={() => {
                setStatusFilter(key);
                setVisibleLimit(60);
              }}
              className={`shrink-0 px-3 py-1.5 rounded-full text-xs font-semibold border transition ${
                statusFilter === key
                  ? category === 'hundo'
                    ? 'bg-cyan-500 text-slate-950 border-cyan-400'
                    : 'bg-amber-400 text-slate-950 border-amber-300'
                  : 'bg-slate-900 text-slate-300 border-slate-800 hover:border-slate-700'
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        <div className="flex gap-1.5 overflow-x-auto pb-1">
          {(['Todas', ...REGIONS] as const).map((r) => (
            <button
              key={r}
              type="button"
              onClick={() => {
                setRegion(r);
                setVisibleLimit(60);
              }}
              className={`shrink-0 px-2.5 py-1 rounded-lg text-[11px] font-medium transition ${
                region === r
                  ? 'bg-slate-700 text-white'
                  : 'bg-slate-900/70 text-slate-400 hover:text-slate-200'
              }`}
            >
              {r}
            </button>
          ))}
        </div>
      </div>

      {/* Special Named / Family Entries (raichu,//alola, +mr.mime,//galar, +yamask,//galar) */}
      {(config.namedEntries.length > 0 || !readOnly) && (
        <div className="bg-slate-900/70 border border-slate-800 rounded-2xl p-3 space-y-2">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold text-slate-300 flex items-center gap-1.5">
              <Sparkles className="w-3.5 h-3.5 text-purple-400" />
              Entradas por nombre / familia (+mr.mime, raichu...)
            </span>
            {!readOnly && (
              <button
                type="button"
                onClick={() => setShowAddNamed((v) => !v)}
                className="text-xs text-cyan-400 hover:text-cyan-300 font-semibold flex items-center gap-1"
              >
                <Plus className="w-3.5 h-3.5" />
                Añadir
              </button>
            )}
          </div>

          {config.namedEntries.length > 0 && (
            <div className="flex flex-wrap gap-1.5">
              {config.namedEntries.map((n, idx) => (
                <div
                  key={`${n.token}-${idx}`}
                  className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg bg-purple-500/15 border border-purple-500/35 text-xs text-purple-200"
                >
                  <span className="font-mono font-semibold">{n.token}</span>
                  {n.notes.map((note) => (
                    <span
                      key={note}
                      className="px-1.5 py-0.5 rounded bg-purple-950/80 text-[10px] text-purple-300 font-mono"
                    >
                      //{note}
                    </span>
                  ))}
                  {!readOnly && (
                    <button
                      type="button"
                      onClick={() => removeNamed(idx)}
                      className="text-purple-300/70 hover:text-red-300 ml-0.5"
                      aria-label={`Eliminar ${n.token}`}
                    >
                      <Trash2 className="w-3 h-3" />
                    </button>
                  )}
                </div>
              ))}
            </div>
          )}

          {showAddNamed && !readOnly && (
            <div className="grid grid-cols-1 sm:grid-cols-3 gap-2 pt-1">
              <input
                type="text"
                value={newNamedToken}
                onChange={(e) => setNewNamedToken(e.target.value)}
                placeholder="Ej: +yamask o raichu"
                className="px-2.5 py-1.5 rounded-lg bg-slate-950 border border-slate-700 text-xs font-mono"
              />
              <input
                type="text"
                value={newNamedNote}
                onChange={(e) => setNewNamedNote(e.target.value)}
                placeholder="Notas (ej: galar, alola)"
                className="px-2.5 py-1.5 rounded-lg bg-slate-950 border border-slate-700 text-xs"
              />
              <button
                type="button"
                onClick={handleAddNamed}
                className="py-1.5 px-3 rounded-lg bg-purple-600 hover:bg-purple-500 text-white text-xs font-semibold"
              >
                Guardar entrada
              </button>
            </div>
          )}
        </div>
      )}

      {/* Grid of Pokémon Cards */}
      {!readOnly && config.dexEntries.length === 0 && (
        <div className="p-3.5 rounded-2xl bg-cyan-950/30 border border-cyan-500/35 text-xs text-cyan-100 space-y-2.5">
          <p>
            Tu lista está vacía (0 Pokémon). Toca los Pokémon que te falten en la cuadrícula o pega directamente tu código personalizado de Pokémon GO:
          </p>
          {onRequestImportCode && (
            <button
              type="button"
              onClick={onRequestImportCode}
              className="w-full py-2 px-3 rounded-xl bg-purple-600 hover:bg-purple-500 text-white font-bold text-xs transition"
            >
              Pegar mi código personalizado de Pokémon GO
            </button>
          )}
        </div>
      )}

      <div className="text-[11px] text-slate-400 flex items-center justify-between px-0.5">
        <span>Mostrando {Math.min(visibleLimit, filteredList.length)} de {filteredList.length}</span>
        {!readOnly && <span>Toca un Pokémon para marcar/desmarcar</span>}
      </div>

      {filteredList.length === 0 ? (
        <div className="text-center py-10 bg-slate-900/50 rounded-2xl border border-slate-800 text-sm text-slate-400">
          No hay Pokémon que coincidan con este filtro.
        </div>
      ) : (
        <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
          {filteredList.slice(0, visibleLimit).map((p) => {
            const entry = wantedMap.get(p.id);
            const isWanted = Boolean(entry);
            return (
              <div
                key={p.id}
                className={`relative rounded-xl border p-2 flex flex-col items-center transition ${
                  isWanted
                    ? `${accentWanted} shadow-md`
                    : 'border-slate-800/90 bg-slate-900/50 opacity-75 hover:opacity-100'
                }`}
              >
                <button
                  type="button"
                  disabled={readOnly}
                  onClick={() => togglePokemon(p)}
                  className="w-full flex flex-col items-center text-center focus:outline-none"
                >
                  <div className="w-full flex items-center justify-between text-[10px] font-mono text-slate-400">
                    <span>#{formatDexNumber(p.id)}</span>
                    {isWanted ? (
                      <CheckCircle2
                        className={`w-3.5 h-3.5 ${
                          category === 'hundo' ? 'text-cyan-400' : 'text-amber-400'
                        }`}
                      />
                    ) : (
                      <Circle className="w-3.5 h-3.5 text-slate-600" />
                    )}
                  </div>

                  <img
                    src={getPokemonSpriteUrl(p.id, category === 'shiny')}
                    alt={p.name}
                    loading="lazy"
                    className="w-14 h-14 object-contain my-0.5 select-none"
                    onError={(e) => {
                      (e.currentTarget as HTMLImageElement).style.opacity = '0.2';
                    }}
                  />

                  <div className="text-xs font-semibold truncate w-full leading-tight">
                    {p.name}
                  </div>
                  <div className="text-[10px] text-slate-400">{p.region}</div>
                  {getSpeciesLocationHint(p.id) && (
                    <div
                      title={getSpeciesLocationHint(p.id)}
                      className="text-[9px] text-cyan-300/90 leading-tight line-clamp-2 mt-0.5"
                    >
                      📍 {getSpeciesLocationHint(p.id)}
                    </div>
                  )}
                </button>

                {entry && entry.notes.length > 0 && (
                  <div className="flex flex-wrap justify-center gap-1 mt-1">
                    {entry.notes.map((n) => (
                      <span
                        key={n}
                        className="px-1.5 py-0.5 rounded bg-indigo-500/25 border border-indigo-400/40 text-[9px] font-mono text-indigo-200 leading-none"
                      >
                        //{n}
                      </span>
                    ))}
                  </div>
                )}

                {!readOnly && (
                  <button
                    type="button"
                    onClick={() => {
                      setEditingDex(p.id);
                      setCustomNoteInput('');
                    }}
                    className="mt-1.5 w-full py-1 rounded-lg bg-slate-950/70 hover:bg-slate-800 text-[10px] text-slate-300 flex items-center justify-center gap-1 border border-slate-800"
                  >
                    <Tag className="w-2.5 h-2.5" />
                    Notas //
                  </button>
                )}
              </div>
            );
          })}
        </div>
      )}

      {visibleLimit < filteredList.length && (
        <button
          type="button"
          onClick={() => setVisibleLimit((n) => n + 90)}
          className="w-full py-2.5 rounded-xl bg-slate-900 hover:bg-slate-800 border border-slate-800 text-xs font-semibold text-cyan-400"
        >
          Mostrar más ({filteredList.length - visibleLimit} restantes)
        </button>
      )}

      {/* Note & Evolution Family Modal */}
      {editingSpecies && !readOnly && (
        <div
          className="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
          onClick={() => setEditingDex(null)}
        >
          <div
            className="w-full max-w-md bg-slate-900 border border-slate-700 rounded-2xl p-4 space-y-4 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2.5">
                <img
                  src={getPokemonSpriteUrl(editingSpecies.id, category === 'shiny')}
                  alt={editingSpecies.name}
                  className="w-12 h-12 object-contain bg-slate-950 rounded-xl p-1"
                />
                <div>
                  <h3 className="font-bold text-sm">
                    #{formatDexNumber(editingSpecies.id)} {editingSpecies.name}
                  </h3>
                  <p className="text-xs text-slate-400">
                    Notas de forma (//kanto, //galar, //hembra...) y familia
                  </p>
                </div>
              </div>
              <button
                type="button"
                onClick={() => setEditingDex(null)}
                className="p-1.5 rounded-lg bg-slate-800 text-slate-300"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <div className="flex gap-2">
              <button
                type="button"
                onClick={() => togglePokemon(editingSpecies)}
                className={`flex-1 py-2 rounded-xl text-xs font-bold border ${
                  editingEntry
                    ? 'bg-emerald-500/20 border-emerald-500/50 text-emerald-200'
                    : 'bg-cyan-500 text-slate-950 border-cyan-400'
                }`}
              >
                {editingEntry ? 'Marcar como Ya obtenido (quitar)' : 'Añadir a Me faltan'}
              </button>
              <button
                type="button"
                onClick={() => toggleFamily(editingSpecies)}
                className="px-3 py-2 rounded-xl bg-slate-800 hover:bg-slate-700 text-xs font-semibold flex items-center gap-1.5"
              >
                <GitBranch className="w-3.5 h-3.5 text-cyan-400" />
                Familia
              </button>
            </div>

            {editingSpecies.formSuggestions && editingSpecies.formSuggestions.length > 0 && (
              <div className="space-y-1.5">
                <p className="text-xs font-semibold text-slate-300">Formas habituales:</p>
                <div className="flex flex-wrap gap-1.5">
                  {editingSpecies.formSuggestions.map((form) => {
                    const active = editingEntry?.notes.some(
                      (n) => normalizeToken(n) === normalizeToken(form)
                    );
                    return (
                      <button
                        key={form}
                        type="button"
                        onClick={() => toggleNoteForDex(editingSpecies.id, form)}
                        className={`px-2.5 py-1 rounded-lg text-xs font-mono border transition ${
                          active
                            ? 'bg-indigo-500 text-white border-indigo-400'
                            : 'bg-slate-950 border-slate-700 text-slate-300 hover:border-indigo-400'
                        }`}
                      >
                        //{form}
                      </button>
                    );
                  })}
                </div>
              </div>
            )}

            <div className="space-y-1.5">
              <p className="text-xs font-semibold text-slate-300">Nota personalizada (se exporta como //nota):</p>
              <div className="flex gap-2">
                <input
                  type="text"
                  value={customNoteInput}
                  onChange={(e) => setCustomNoteInput(e.target.value)}
                  onKeyDown={(e) => {
                    if (e.key === 'Enter') {
                      e.preventDefault();
                      toggleNoteForDex(editingSpecies.id, customNoteInput);
                      setCustomNoteInput('');
                    }
                  }}
                  placeholder="Ej: galar, hielo, hembra, arena..."
                  className="flex-1 px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-xs font-mono"
                />
                <button
                  type="button"
                  onClick={() => {
                    toggleNoteForDex(editingSpecies.id, customNoteInput);
                    setCustomNoteInput('');
                  }}
                  className="px-3 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-500 text-white text-xs font-semibold"
                >
                  Añadir
                </button>
              </div>
            </div>

            {editingEntry && editingEntry.notes.length > 0 && (
              <div className="space-y-1">
                <p className="text-xs text-slate-400">Notas activas (toca para quitar):</p>
                <div className="flex flex-wrap gap-1.5">
                  {editingEntry.notes.map((n) => (
                    <button
                      key={n}
                      type="button"
                      onClick={() => toggleNoteForDex(editingSpecies.id, n)}
                      className="px-2.5 py-1 rounded-lg bg-indigo-500/20 border border-indigo-400/50 text-xs font-mono text-indigo-200 flex items-center gap-1"
                    >
                      //{n}
                      <X className="w-3 h-3" />
                    </button>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
};

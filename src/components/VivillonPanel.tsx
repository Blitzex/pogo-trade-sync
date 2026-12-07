import React, { useMemo, useState } from 'react';
import { CheckCircle2, Circle, Edit3, Search, X } from 'lucide-react';
import {
  VIVILLON_PATTERNS,
  getVivillonSpriteUrl,
  normalizeToken,
  type VivillonPattern,
} from '../data/vivillon';
import { getPokemonSpriteUrl } from '../data/pokedex';
import type { FilterCategory, FilterConfig } from '../engine/pogoFilterEngine';

interface VivillonPanelProps {
  category?: FilterCategory;
  config: FilterConfig;
  readOnly: boolean;
  onChange: (next: FilterConfig, changeSummary: string) => void;
}

export const VivillonPanel: React.FC<VivillonPanelProps> = ({
  category = 'hundo',
  config,
  readOnly,
  onChange,
}) => {
  const [search, setSearch] = useState('');
  const [filterMode, setFilterMode] = useState<'missing' | 'all' | 'obtained'>(() =>
    Object.keys(config.excludedVivillon).length < VIVILLON_PATTERNS.length ? 'missing' : 'all'
  );
  const [editingTagId, setEditingTagId] = useState<string | null>(null);
  const [customTagText, setCustomTagText] = useState('');

  const hasScatterbugFamily = config.dexEntries.some(
    (e) => e.dexId === 664 || e.dexId === 665 || e.dexId === 666
  );
  const excludedCount = Object.keys(config.excludedVivillon).length;

  const visiblePatterns = useMemo(() => {
    const q = normalizeToken(search);
    const filtered = VIVILLON_PATTERNS.filter((p) => {
      const has = Boolean(config.excludedVivillon[p.id]);
      if (filterMode === 'missing' && has) return false;
      if (filterMode === 'obtained' && !has) return false;
      if (!q) return true;
      return (
        normalizeToken(p.name).includes(q) ||
        normalizeToken(p.regionHint).includes(q) ||
        normalizeToken(p.defaultTag).includes(q)
      );
    });
    if (filterMode === 'all') {
      return [...filtered].sort((a, b) => {
        const aHas = config.excludedVivillon[a.id] ? 1 : 0;
        const bHas = config.excludedVivillon[b.id] ? 1 : 0;
        return aHas - bHas;
      });
    }
    return filtered;
  }, [search, filterMode, config.excludedVivillon]);

  const togglePattern = (pattern: VivillonPattern) => {
    if (readOnly) return;
    const nextMap = { ...config.excludedVivillon };
    const wasExcluded = Boolean(nextMap[pattern.id]);
    if (wasExcluded) {
      delete nextMap[pattern.id];
    } else {
      nextMap[pattern.id] = pattern.defaultTag;
    }
    onChange(
      { ...config, excludedVivillon: nextMap },
      wasExcluded
        ? `Vivillon ${pattern.name} vuelve a buscarse (quitado !${pattern.defaultTag})`
        : `Vivillon ${pattern.name} obtenido (añadido !${pattern.defaultTag})`
    );
  };

  const saveCustomTag = (pattern: VivillonPattern) => {
    if (readOnly) return;
    const clean = customTagText.replace(/^!+/, '').trim();
    if (!clean) return;
    const nextMap = { ...config.excludedVivillon, [pattern.id]: clean };
    onChange(
      { ...config, excludedVivillon: nextMap },
      `Etiqueta de Vivillon ${pattern.name} actualizada a !${clean}`
    );
    setEditingTagId(null);
    setCustomTagText('');
  };

  const toggleScatterbugDex = () => {
    if (readOnly) return;
    let nextEntries;
    if (hasScatterbugFamily) {
      nextEntries = config.dexEntries.filter(
        (e) => e.dexId !== 664 && e.dexId !== 665 && e.dexId !== 666
      );
    } else {
      const existing = new Set(config.dexEntries.map((e) => e.dexId));
      const additions = [664, 665, 666]
        .filter((id) => !existing.has(id))
        .map((dexId) => ({ dexId, notes: [] }));
      nextEntries = [...config.dexEntries, ...additions].sort((a, b) => a.dexId - b.dexId);
    }
    onChange(
      { ...config, dexEntries: nextEntries },
      hasScatterbugFamily
        ? 'Quitados Scatterbug/Spewpa/Vivillon (664-666)'
        : 'Añadidos Scatterbug/Spewpa/Vivillon (664-666)'
    );
  };

  return (
    <div className="space-y-2.5">
      {/* Exact Pokémon HOME Search + Filter Bar */}
      <div className="rounded-2xl overflow-hidden border border-zinc-200/80 shadow-sm">
        <div className="team-btn px-3 py-2 flex items-center gap-2">
          <Search className="w-4 h-4 shrink-0 opacity-90" />
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Buscar motivo Vivillon o país..."
            className="flex-1 bg-transparent text-xs font-semibold placeholder:opacity-75 focus:outline-none min-w-0"
          />
          {search && (
            <button type="button" onClick={() => setSearch('')} className="p-0.5">
              <X className="w-3.5 h-3.5" />
            </button>
          )}
        </div>

        <div className="bg-white px-2.5 py-2 flex items-center gap-1.5 overflow-x-auto no-scrollbar">
          {(
            [
              ['missing', `Faltan (${VIVILLON_PATTERNS.length - excludedCount})`],
              ['all', `Todos (${VIVILLON_PATTERNS.length})`],
              ['obtained', `Tengo (${excludedCount})`],
            ] as const
          ).map(([key, label]) => (
            <button
              key={key}
              type="button"
              onClick={() => setFilterMode(key)}
              className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-bold border transition ${
                filterMode === key
                  ? 'team-pill-active'
                  : 'bg-zinc-100 border-transparent text-zinc-500'
              }`}
            >
              {label}
            </button>
          ))}
          {!readOnly && (
            <button
              type="button"
              onClick={toggleScatterbugDex}
              className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-bold border transition ${
                hasScatterbugFamily
                  ? 'bg-emerald-50 border-emerald-200 text-emerald-700'
                  : 'bg-zinc-100 border-transparent text-zinc-500'
              }`}
            >
              {hasScatterbugFamily ? '664–666 ✓' : '+ 664–666'}
            </button>
          )}
        </div>
      </div>

      {/* Exact Pokémon HOME 3-Column Square Cards */}
      <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
        {visiblePatterns.map((p) => {
          const activeTag = config.excludedVivillon[p.id];
          const isObtained = Boolean(activeTag);
          const isEditing = editingTagId === p.id;

          return (
            <div
              key={p.id}
              className={`rounded-xl overflow-hidden border transition flex flex-col ${
                isObtained
                  ? 'bg-zinc-100/75 border-zinc-200/60 opacity-60'
                  : 'bg-white border-zinc-200/90 shadow-xs'
              }`}
            >
              <div
                className={`px-2 py-1 flex items-center justify-between text-[10px] font-extrabold ${
                  !isObtained ? 'team-pill-active border-b' : 'bg-zinc-200/70 text-zinc-500'
                }`}
              >
                <span className="font-mono truncate">
                  {isObtained ? `!${activeTag}` : 'N.° 0666'}
                </span>
                {isObtained ? (
                  <CheckCircle2 className="w-3 h-3 text-emerald-500 shrink-0" />
                ) : (
                  <Circle className="w-3 h-3 shrink-0" />
                )}
              </div>

              <button
                type="button"
                disabled={readOnly}
                onClick={() => togglePattern(p)}
                className="px-1.5 pt-2 pb-1.5 flex-1 flex flex-col items-center justify-center text-center active:scale-95 transition"
              >
                <img
                  src={getVivillonSpriteUrl(p, category === 'shiny')}
                  alt={`Vivillon ${p.name}`}
                  loading="lazy"
                  decoding="async"
                  className="w-20 h-20 object-contain"
                  onError={(e) => {
                    const el = e.currentTarget;
                    const fallback = getPokemonSpriteUrl(666, category === 'shiny');
                    if (el.src !== fallback) el.src = fallback;
                  }}
                />
                <div className="text-[11px] font-bold text-zinc-900 truncate w-full mt-1">
                  {p.name}
                </div>
                <div className="text-[9px] text-zinc-500 line-clamp-1 w-full">
                  {p.regionHint}
                </div>
              </button>

              {isObtained && !readOnly && !isEditing && (
                <button
                  type="button"
                  onClick={() => {
                    setEditingTagId(p.id);
                    setCustomTagText(activeTag);
                  }}
                  className="mx-1.5 mb-1.5 py-0.5 rounded-full bg-zinc-100 text-[9px] font-semibold text-zinc-600 flex items-center justify-center gap-1"
                >
                  <Edit3 className="w-2.5 h-2.5" />
                  !{activeTag}
                </button>
              )}

              {isEditing && !readOnly && (
                <div className="mx-1.5 mb-1.5 flex gap-1">
                  <input
                    type="text"
                    value={customTagText}
                    onChange={(e) => setCustomTagText(e.target.value)}
                    className="min-w-0 flex-1 px-2 py-0.5 rounded-full bg-zinc-100 text-[10px] font-mono"
                  />
                  <button
                    type="button"
                    onClick={() => saveCustomTag(p)}
                    className="px-2 py-0.5 rounded-full team-btn text-[10px] font-bold"
                  >
                    OK
                  </button>
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
};

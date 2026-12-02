import React, { useMemo, useState } from 'react';
import { CheckCircle2, Circle, Edit3, Search, X } from 'lucide-react';
import { VIVILLON_PATTERNS, normalizeToken, type VivillonPattern } from '../data/vivillon';
import type { FilterConfig } from '../engine/pogoFilterEngine';

interface VivillonPanelProps {
  config: FilterConfig;
  readOnly: boolean;
  onChange: (next: FilterConfig, changeSummary: string) => void;
}

export const VivillonPanel: React.FC<VivillonPanelProps> = ({
  config,
  readOnly,
  onChange,
}) => {
  const [search, setSearch] = useState('');
  const [filterMode, setFilterMode] = useState<'all' | 'missing' | 'obtained'>('all');
  const [editingTagId, setEditingTagId] = useState<string | null>(null);
  const [customTagText, setCustomTagText] = useState('');

  const hasScatterbugFamily = config.dexEntries.some(
    (e) => e.dex === 664 || e.dex === 665 || e.dex === 666
  );
  const excludedCount = Object.keys(config.excludedVivillon).length;

  const visiblePatterns = useMemo(() => {
    const q = normalizeToken(search);
    return VIVILLON_PATTERNS.filter((p) => {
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
        (e) => e.dex !== 664 && e.dex !== 665 && e.dex !== 666
      );
    } else {
      const existing = new Set(config.dexEntries.map((e) => e.dex));
      const additions = [664, 665, 666]
        .filter((id) => !existing.has(id))
        .map((dex) => ({ dex, notes: [] }));
      nextEntries = [...config.dexEntries, ...additions].sort((a, b) => a.dex - b.dex);
    }
    onChange(
      { ...config, dexEntries: nextEntries },
      hasScatterbugFamily
        ? 'Quitados Scatterbug/Spewpa/Vivillon (664-666)'
        : 'Añadidos Scatterbug/Spewpa/Vivillon (664-666)'
    );
  };

  return (
    <div className="space-y-3">
      {/* Unified Light Search + Filter Pills */}
      <div className="space-y-2.5">
        <div className="relative">
          <Search className="w-4 h-4 text-zinc-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Buscar motivo Vivillon o país..."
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
              ['all', `Todos (${VIVILLON_PATTERNS.length})`],
              ['missing', `Me faltan (${VIVILLON_PATTERNS.length - excludedCount})`],
              ['obtained', `Obtenidos (${excludedCount})`],
            ] as const
          ).map(([key, label]) => (
            <button
              key={key}
              type="button"
              onClick={() => setFilterMode(key)}
              className={`shrink-0 px-3.5 py-1.5 rounded-full text-xs font-bold border transition ${
                filterMode === key
                  ? 'team-btn border-transparent'
                  : 'bg-white border-zinc-200 text-zinc-600'
              }`}
            >
              {label}
            </button>
          ))}

          {!readOnly && (
            <button
              type="button"
              onClick={toggleScatterbugDex}
              className={`shrink-0 px-3.5 py-1.5 rounded-full text-xs font-bold border transition ${
                hasScatterbugFamily
                  ? 'bg-emerald-50 border-emerald-200 text-emerald-700'
                  : 'bg-white border-zinc-200 text-zinc-500'
              }`}
            >
              {hasScatterbugFamily ? '664–666 ✓' : '+ 664–666'}
            </button>
          )}
        </div>
      </div>

      {/* Unified 3-column White Card Grid */}
      <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2.5">
        {visiblePatterns.map((p) => {
          const activeTag = config.excludedVivillon[p.id];
          const isObtained = Boolean(activeTag);
          const isEditing = editingTagId === p.id;

          return (
            <div
              key={p.id}
              className={`rounded-3xl border p-2.5 flex flex-col items-center text-center transition shadow-xs ${
                isObtained
                  ? 'bg-zinc-100/80 border-zinc-200/70 opacity-65'
                  : 'bg-white border-zinc-200/90'
              }`}
            >
              <button
                type="button"
                disabled={readOnly}
                onClick={() => togglePattern(p)}
                className="w-full flex flex-col items-center"
              >
                <div className="w-full flex items-center justify-between text-[10px]">
                  <span className="font-mono text-zinc-400">
                    {isObtained ? `!${activeTag}` : '#666'}
                  </span>
                  {isObtained ? (
                    <CheckCircle2 className="w-4 h-4 text-emerald-500" />
                  ) : (
                    <Circle className="w-4 h-4 text-zinc-300" />
                  )}
                </div>

                <div
                  className="w-12 h-12 rounded-2xl my-2 flex items-center justify-center shadow-xs border border-black/5"
                  style={{
                    background: `linear-gradient(135deg, ${p.colors[0]}, ${p.colors[1]})`,
                  }}
                >
                  <span className="text-lg drop-shadow">🦋</span>
                </div>

                <div className="text-xs font-bold truncate w-full text-zinc-900">{p.name}</div>
                <div className="text-[10px] text-zinc-500 line-clamp-1 w-full mt-0.5">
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
                  className="mt-1.5 w-full py-1 rounded-full bg-white border border-zinc-200 text-[10px] font-semibold text-zinc-600 flex items-center justify-center gap-1"
                >
                  <Edit3 className="w-2.5 h-2.5" />
                  !{activeTag}
                </button>
              )}

              {isEditing && !readOnly && (
                <div className="mt-1.5 flex gap-1 w-full">
                  <input
                    type="text"
                    value={customTagText}
                    onChange={(e) => setCustomTagText(e.target.value)}
                    className="min-w-0 flex-1 px-2 py-0.5 rounded-full bg-white border border-zinc-300 text-[10px] font-mono"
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

import React, { useMemo, useState } from 'react';
import { CheckCircle2, Circle, Edit3, Search, Sparkles, X } from 'lucide-react';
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
      {/* Unified Pokédex-style Search + Compact Pills */}
      <div className="space-y-2">
        <div className="relative">
          <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Buscar motivo Vivillon o país (Floral, España, Japón...)"
            className="w-full pl-9 pr-9 py-2.5 rounded-xl bg-slate-900 border border-slate-800 text-sm focus:outline-none focus:border-cyan-400"
          />
          {search && (
            <button
              type="button"
              onClick={() => setSearch('')}
              className="absolute right-2.5 top-1/2 -translate-y-1/2 text-slate-400"
            >
              <X className="w-4 h-4" />
            </button>
          )}
        </div>

        <div className="flex gap-1.5 overflow-x-auto pb-0.5">
          {([
            ['all', `Todos (${VIVILLON_PATTERNS.length})`],
            ['missing', `Me faltan (${VIVILLON_PATTERNS.length - excludedCount})`],
            ['obtained', `Ya tengo (${excludedCount})`],
          ] as const).map(([key, label]) => (
            <button
              key={key}
              type="button"
              onClick={() => setFilterMode(key)}
              className={`shrink-0 px-3 py-1.5 rounded-full text-xs font-semibold border transition ${
                filterMode === key
                  ? 'bg-cyan-500 text-slate-950 border-cyan-400'
                  : 'bg-slate-900 text-slate-300 border-slate-800'
              }`}
            >
              {label}
            </button>
          ))}

          {!readOnly && (
            <button
              type="button"
              onClick={toggleScatterbugDex}
              className={`shrink-0 px-3 py-1.5 rounded-full text-xs font-semibold border flex items-center gap-1 transition ${
                hasScatterbugFamily
                  ? 'bg-emerald-500/20 border-emerald-400/50 text-emerald-200'
                  : 'bg-slate-900 border-slate-800 text-slate-400'
              }`}
            >
              <Sparkles className="w-3 h-3" />
              {hasScatterbugFamily ? '664-666 activos' : '+ Activar 664-666'}
            </button>
          )}
        </div>
      </div>

      {/* Unified 3-Column Pokédex Card Grid */}
      <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
        {visiblePatterns.map((pattern) => {
          const activeTag = config.excludedVivillon[pattern.id];
          const isExcluded = Boolean(activeTag);
          const isEditing = editingTagId === pattern.id;

          return (
            <div
              key={pattern.id}
              className={`relative rounded-xl border p-2 flex flex-col items-center transition ${
                isExcluded
                  ? 'border-emerald-500/60 bg-emerald-950/35 shadow-md'
                  : 'border-slate-800/90 bg-slate-900/60'
              }`}
            >
              <button
                type="button"
                disabled={readOnly}
                onClick={() => togglePattern(pattern)}
                className="w-full flex flex-col items-center text-center focus:outline-none"
              >
                <div className="w-full flex items-center justify-between text-[10px] font-mono">
                  <span className={isExcluded ? 'text-emerald-300 font-bold' : 'text-slate-400'}>
                    {isExcluded ? `!${activeTag}` : pattern.isEvent ? 'Evento' : 'Falta'}
                  </span>
                  {isExcluded ? (
                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                  ) : (
                    <Circle className="w-3.5 h-3.5 text-slate-600" />
                  )}
                </div>

                <div
                  className="w-12 h-12 rounded-2xl border border-white/20 my-1.5 shadow-inner flex items-center justify-center"
                  style={{
                    background: `linear-gradient(135deg, ${pattern.colors[0]}, ${pattern.colors[1]})`,
                  }}
                >
                  <span className="text-[10px] font-black text-white drop-shadow">
                    {pattern.name.slice(0, 3).toUpperCase()}
                  </span>
                </div>

                <div className="text-xs font-semibold truncate w-full leading-tight">
                  {pattern.name}
                </div>
                <div className="text-[9px] text-slate-400 line-clamp-2 leading-tight mt-0.5">
                  {pattern.regionHint}
                </div>
              </button>

              {isExcluded && !readOnly && !isEditing && (
                <button
                  type="button"
                  onClick={() => {
                    setEditingTagId(pattern.id);
                    setCustomTagText(activeTag);
                  }}
                  className="mt-1.5 w-full py-1 rounded-lg bg-slate-950/70 hover:bg-slate-800 text-[9px] text-slate-300 flex items-center justify-center gap-1 border border-slate-800"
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
                    className="w-full px-1.5 py-1 rounded bg-slate-950 border border-cyan-500/50 text-[10px] font-mono"
                    placeholder="Tag"
                  />
                  <button
                    type="button"
                    onClick={() => saveCustomTag(pattern)}
                    className="px-1.5 py-1 rounded bg-cyan-500 text-slate-950 text-[10px] font-bold"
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

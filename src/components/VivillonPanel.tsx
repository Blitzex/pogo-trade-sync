import React, { useState } from 'react';
import { Check, Bug, Edit3, Sparkles } from 'lucide-react';
import { VIVILLON_PATTERNS, type VivillonPattern } from '../data/vivillon';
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
  const [editingTagId, setEditingTagId] = useState<string | null>(null);
  const [customTagText, setCustomTagText] = useState('');

  const hasScatterbugFamily = config.dexEntries.some(
    (e) => e.dex === 664 || e.dex === 665 || e.dex === 666
  );
  const excludedCount = Object.keys(config.excludedVivillon).length;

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
    <div className="space-y-4">
      <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-4 space-y-3">
        <div className="flex items-start justify-between gap-3">
          <div>
            <h2 className="text-sm font-bold flex items-center gap-2">
              <Bug className="w-4 h-4 text-pink-400" />
              Patrones de Scatterbug / Vivillon
            </h2>
            <p className="text-xs text-slate-400 mt-0.5">
              Marca los patrones que <strong>YA TIENES</strong> para añadir automáticamente su excepción (<code className="text-pink-300">!Floral</code>, <code className="text-pink-300">!Estepa</code>...) y que los Scatterbug nombrados así por tu amigo no aparezcan en el filtro.
            </p>
          </div>
          <span className="shrink-0 px-2.5 py-1 rounded-full bg-pink-500/15 border border-pink-500/35 text-xs font-bold text-pink-300">
            {excludedCount} / {VIVILLON_PATTERNS.length}
          </span>
        </div>

        {!readOnly && (
          <button
            type="button"
            onClick={toggleScatterbugDex}
            className={`w-full py-2 px-3 rounded-xl text-xs font-semibold border transition flex items-center justify-center gap-2 ${
              hasScatterbugFamily
                ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-200 hover:bg-emerald-500/25'
                : 'bg-slate-950 border-slate-700 text-slate-300 hover:border-cyan-400'
            }`}
          >
            <Sparkles className="w-3.5 h-3.5" />
            {hasScatterbugFamily
              ? '664, 665, 666 activos en la búsqueda (toca para quitar si ya tienes todos)'
              : 'Activar Scatterbug, Spewpa y Vivillon (664, 665, 666)'}
          </button>
        )}
      </div>

      <div className="grid grid-cols-2 sm:grid-cols-3 gap-2.5">
        {VIVILLON_PATTERNS.map((pattern) => {
          const activeTag = config.excludedVivillon[pattern.id];
          const isExcluded = Boolean(activeTag);
          const isEditing = editingTagId === pattern.id;

          return (
            <div
              key={pattern.id}
              className={`rounded-xl border p-3 transition ${
                isExcluded
                  ? 'bg-emerald-950/35 border-emerald-500/50'
                  : 'bg-slate-900/70 border-slate-800'
              }`}
            >
              <button
                type="button"
                disabled={readOnly}
                onClick={() => togglePattern(pattern)}
                className="w-full text-left space-y-1.5"
              >
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-2">
                    <span
                      className="w-4 h-4 rounded-full border border-white/20 shrink-0"
                      style={{
                        background: `linear-gradient(135deg, ${pattern.colors[0]}, ${pattern.colors[1]})`,
                      }}
                    />
                    <span className="text-xs font-bold leading-tight">{pattern.name}</span>
                    {pattern.isEvent && (
                      <span className="px-1 py-0.5 rounded bg-amber-500/20 text-amber-300 text-[9px] font-semibold">
                        Evento
                      </span>
                    )}
                  </div>
                  {isExcluded && (
                    <span className="w-5 h-5 rounded-full bg-emerald-500/20 text-emerald-300 flex items-center justify-center">
                      <Check className="w-3 h-3" />
                    </span>
                  )}
                </div>

                <div className="text-[10px] text-slate-400">{pattern.regionHint}</div>

                <div className="flex items-center justify-between pt-0.5">
                  <span
                    className={`text-[10px] font-mono px-1.5 py-0.5 rounded ${
                      isExcluded
                        ? 'bg-emerald-500/20 text-emerald-200'
                        : 'bg-slate-800 text-slate-400'
                    }`}
                  >
                    {isExcluded ? `!${activeTag}` : 'Buscando'}
                  </span>
                </div>
              </button>

              {isExcluded && !readOnly && !isEditing && (
                <button
                  type="button"
                  onClick={() => {
                    setEditingTagId(pattern.id);
                    setCustomTagText(activeTag);
                  }}
                  className="mt-2 text-[10px] text-slate-400 hover:text-cyan-300 flex items-center gap-1"
                >
                  <Edit3 className="w-2.5 h-2.5" />
                  Cambiar texto (!{activeTag})
                </button>
              )}

              {isEditing && !readOnly && (
                <div className="mt-2 flex gap-1">
                  <input
                    type="text"
                    value={customTagText}
                    onChange={(e) => setCustomTagText(e.target.value)}
                    className="w-full px-2 py-1 rounded bg-slate-950 border border-cyan-500/50 text-[11px] font-mono"
                    placeholder="Ej: Floral"
                  />
                  <button
                    type="button"
                    onClick={() => saveCustomTag(pattern)}
                    className="px-2 py-1 rounded bg-cyan-500 text-slate-950 text-[10px] font-bold"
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

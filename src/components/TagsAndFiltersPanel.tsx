import React, { useMemo, useState } from 'react';
import { Plus, X, AlertTriangle, ChevronDown, ChevronUp, CheckCircle2, XCircle } from 'lucide-react';
import {
  BUILT_IN_FILTERS,
  analyzeFilter,
  evaluatePogoSearch,
  serializePogoFilter,
  type FilterConfig,
  type SimulatedPokemon,
} from '../engine/pogoFilterEngine';
import { normalizeToken } from '../data/vivillon';

interface TagsAndFiltersPanelProps {
  config: FilterConfig;
  readOnly: boolean;
  onChange: (next: FilterConfig, changeSummary: string) => void;
}

const SIMULATOR_PRESETS: { label: string; mon: SimulatedPokemon }[] = [
  { label: 'Scatterbug "Floral"', mon: { dex: 664, nickname: 'Floral' } },
  { label: 'Farfetch’d (083)', mon: { dex: 83 } },
  { label: 'Raichu Shiny', mon: { dex: 26, shiny: true } },
  { label: 'Poliwag 100%', mon: { dex: 60, iv100: true } },
];

export const TagsAndFiltersPanel: React.FC<TagsAndFiltersPanelProps> = ({
  config,
  readOnly,
  onChange,
}) => {
  const [newTag, setNewTag] = useState('');
  const [showSim, setShowSim] = useState(false);
  const [testDex, setTestDex] = useState('664');
  const [testNickname, setTestNickname] = useState('Floral');
  const [testTags, setTestTags] = useState('');

  const warnings = useMemo(() => analyzeFilter(config), [config]);
  const generatedCode = useMemo(() => serializePogoFilter(config), [config]);

  const activeBuiltIns = useMemo(
    () => new Set(config.builtInFilters.map(normalizeToken)),
    [config.builtInFilters]
  );

  const toggleBuiltIn = (token: string) => {
    if (readOnly) return;
    const norm = normalizeToken(token);
    const has = activeBuiltIns.has(norm);
    const next = has
      ? config.builtInFilters.filter((f) => normalizeToken(f) !== norm)
      : [...config.builtInFilters, token];
    onChange(
      { ...config, builtInFilters: next },
      `${has ? 'Desactivado' : 'Activado'} filtro ${token}`
    );
  };

  const addCustomTag = (e: React.FormEvent) => {
    e.preventDefault();
    if (readOnly) return;
    const clean = newTag.replace(/^!+/, '').trim();
    if (!clean) return;
    if (config.customTags.some((t) => normalizeToken(t) === normalizeToken(clean))) {
      setNewTag('');
      return;
    }
    onChange(
      { ...config, customTags: [...config.customTags, clean] },
      `Añadida etiqueta !${clean}`
    );
    setNewTag('');
  };

  const removeCustomTag = (tag: string) => {
    if (readOnly) return;
    onChange(
      { ...config, customTags: config.customTags.filter((t) => t !== tag) },
      `Quitada etiqueta !${tag}`
    );
  };

  const simResult = useMemo(() => {
    const mon: SimulatedPokemon = {
      dex: parseInt(testDex, 10) || 1,
      nickname: testNickname.trim() || undefined,
      tags: testTags
        .split(',')
        .map((t) => t.trim())
        .filter(Boolean),
    };
    return evaluatePogoSearch(generatedCode, mon);
  }, [generatedCode, testDex, testNickname, testTags]);

  return (
    <div className="space-y-3">
      {warnings.length > 0 && (
        <div className="p-3 rounded-2xl bg-slate-900 border border-amber-500/35 space-y-1">
          {warnings.map((w, idx) => (
            <div key={idx} className="text-xs text-amber-200 flex items-start gap-2">
              <AlertTriangle className="w-3.5 h-3.5 text-amber-400 shrink-0 mt-0.5" />
              <span>{w.message}</span>
            </div>
          ))}
        </div>
      )}

      {/* Built-in Pokémon GO Filters */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-3.5 space-y-2.5">
        <div className="text-xs font-semibold text-slate-200">Filtros excluidos del código</div>
        <div className="flex flex-wrap gap-1.5">
          {BUILT_IN_FILTERS.map((f) => {
            const active = activeBuiltIns.has(normalizeToken(f.token));
            return (
              <button
                key={f.token}
                type="button"
                disabled={readOnly}
                onClick={() => toggleBuiltIn(f.token)}
                className={`px-2.5 py-1.5 rounded-xl text-xs font-medium border transition ${
                  active
                    ? 'bg-cyan-500/20 border-cyan-400 text-cyan-200'
                    : 'bg-slate-950 border-slate-800 text-slate-400'
                }`}
              >
                {f.label}
              </button>
            );
          })}
        </div>
      </div>

      {/* Custom Excluded Tags */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-3.5 space-y-2.5">
        <div className="text-xs font-semibold text-slate-200">
          Etiquetas excluidas ({config.customTags.length})
        </div>

        {!readOnly && (
          <form onSubmit={addCustomTag} className="flex gap-2">
            <input
              type="text"
              value={newTag}
              onChange={(e) => setNewTag(e.target.value)}
              placeholder="Ej: pvp, alfredo, lucky..."
              className="flex-1 px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs focus:outline-none focus:border-cyan-400"
            />
            <button
              type="submit"
              className="px-3.5 py-2 rounded-xl bg-cyan-500 text-slate-950 font-bold text-xs flex items-center gap-1"
            >
              <Plus className="w-3.5 h-3.5" />
              Añadir
            </button>
          </form>
        )}

        <div className="flex flex-wrap gap-1.5">
          {config.customTags.length === 0 ? (
            <span className="text-xs text-slate-500">Sin etiquetas personalizadas.</span>
          ) : (
            config.customTags.map((tag) => (
              <span
                key={tag}
                className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-slate-950 border border-slate-800 text-xs font-mono text-slate-200"
              >
                !{tag}
                {!readOnly && (
                  <button
                    type="button"
                    onClick={() => removeCustomTag(tag)}
                    className="text-slate-400 hover:text-rose-400"
                  >
                    <X className="w-3 h-3" />
                  </button>
                )}
              </span>
            ))
          )}
        </div>
      </div>

      {/* Collapsible Filter Simulator */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden">
        <button
          type="button"
          onClick={() => setShowSim((v) => !v)}
          className="w-full px-3.5 py-2.5 flex items-center justify-between text-xs font-medium text-slate-300"
        >
          <span>Probar código con un Pokémon</span>
          {showSim ? (
            <ChevronUp className="w-4 h-4 text-slate-400" />
          ) : (
            <ChevronDown className="w-4 h-4 text-slate-400" />
          )}
        </button>

        {showSim && (
          <div className="px-3.5 pb-3.5 pt-2.5 border-t border-slate-800 space-y-2.5">
            <div className="flex flex-wrap gap-1.5">
              {SIMULATOR_PRESETS.map((p) => (
                <button
                  key={p.label}
                  type="button"
                  onClick={() => {
                    setTestDex(String(p.mon.dex));
                    setTestNickname(p.mon.nickname ?? '');
                    setTestTags((p.mon.tags ?? []).join(','));
                  }}
                  className="px-2 py-1 rounded-lg bg-slate-950 border border-slate-800 text-[11px] text-slate-300"
                >
                  {p.label}
                </button>
              ))}
            </div>

            <div className="grid grid-cols-3 gap-2">
              <input
                type="number"
                value={testDex}
                onChange={(e) => setTestDex(e.target.value)}
                placeholder="# Dex"
                className="px-2.5 py-1.5 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono"
              />
              <input
                type="text"
                value={testNickname}
                onChange={(e) => setTestNickname(e.target.value)}
                placeholder="Apodo"
                className="px-2.5 py-1.5 rounded-xl bg-slate-950 border border-slate-800 text-xs"
              />
              <input
                type="text"
                value={testTags}
                onChange={(e) => setTestTags(e.target.value)}
                placeholder="Etiquetas"
                className="px-2.5 py-1.5 rounded-xl bg-slate-950 border border-slate-800 text-xs"
              />
            </div>

            <div
              className={`px-3 py-2 rounded-xl border text-xs font-semibold flex items-center gap-2 ${
                simResult
                  ? 'bg-emerald-500/10 border-emerald-500/30 text-emerald-300'
                  : 'bg-slate-950 border-slate-800 text-slate-400'
              }`}
            >
              {simResult ? (
                <CheckCircle2 className="w-4 h-4 shrink-0" />
              ) : (
                <XCircle className="w-4 h-4 shrink-0" />
              )}
              {simResult ? 'Aparece en el buscador de Pokémon GO' : 'Queda excluido del buscador'}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

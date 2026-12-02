import React, { useMemo, useState } from 'react';
import {
  SlidersHorizontal,
  Tag,
  Plus,
  X,
  AlertTriangle,
  FlaskConical,
  CheckCircle2,
  XCircle,
} from 'lucide-react';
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
  {
    label: 'Scatterbug apodado "Floral"',
    mon: { dex: 664, nickname: 'Floral' },
  },
  {
    label: 'Scatterbug apodado "Estepa"',
    mon: { dex: 664, nickname: 'Estepa' },
  },
  {
    label: 'Scatterbug sin apodo (otro patrón)',
    mon: { dex: 664, nickname: 'Solar' },
  },
  {
    label: 'Farfetch’d (083) normal',
    mon: { dex: 83 },
  },
  {
    label: 'Farfetch’d (083) con etiqueta "alfredo"',
    mon: { dex: 83, tags: ['alfredo'] },
  },
  {
    label: 'Raichu (026) Variocolor (Shiny)',
    mon: { dex: 26, shiny: true },
  },
  {
    label: 'Poliwag (060) ya 100% (4*)',
    mon: { dex: 60, iv100: true },
  },
  {
    label: 'Articuno (144) Legendario',
    mon: { dex: 144, legendary: true },
  },
  {
    label: 'Mime Jr. (439, familia +mr.mime)',
    mon: { dex: 439 },
  },
  {
    label: 'Snorlax (143) con disfraz',
    mon: { dex: 143, costume: true },
  },
];

export const TagsAndFiltersPanel: React.FC<TagsAndFiltersPanelProps> = ({
  config,
  readOnly,
  onChange,
}) => {
  const [newTag, setNewTag] = useState('');
  const [testDex, setTestDex] = useState('664');
  const [testNickname, setTestNickname] = useState('Floral');
  const [testTags, setTestTags] = useState('');
  const [testFlags, setTestFlags] = useState({
    shiny: false,
    iv100: false,
    traded: false,
    shadow: false,
    costume: false,
    favorite: false,
  });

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
      `Quitada etiqueta !${tag.replace(/^=/, '')}`
    );
  };

  const customSimMon: SimulatedPokemon = {
    dex: Math.max(1, Math.min(1025, parseInt(testDex, 10) || 1)),
    nickname: testNickname.trim() || undefined,
    tags: testTags
      .split(',')
      .map((t) => t.trim())
      .filter(Boolean),
    ...testFlags,
  };
  const customSimMatch = evaluatePogoSearch(generatedCode, customSimMon);

  return (
    <div className="space-y-4">
      {warnings.length > 0 && (
        <div className="space-y-2">
          {warnings.map((w) => (
            <div
              key={w.code}
              className={`p-3 rounded-xl border text-xs flex items-start gap-2 ${
                w.severity === 'warning'
                  ? 'bg-amber-500/15 border-amber-500/40 text-amber-200'
                  : 'bg-cyan-500/10 border-cyan-500/30 text-cyan-200'
              }`}
            >
              <AlertTriangle className="w-4 h-4 shrink-0 mt-0.5" />
              <span>{w.message}</span>
            </div>
          ))}
        </div>
      )}

      {/* Built-in Pokémon GO Filters */}
      <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-4 space-y-3">
        <div className="flex items-center justify-between">
          <h2 className="text-sm font-bold flex items-center gap-2">
            <SlidersHorizontal className="w-4 h-4 text-cyan-400" />
            Filtros nativos de Pokémon GO
          </h2>
          <span className="text-xs text-slate-400">{config.builtInFilters.length} activos</span>
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-3 gap-2">
          {BUILT_IN_FILTERS.map((f) => {
            const active = activeBuiltIns.has(normalizeToken(f.token));
            return (
              <button
                key={f.id}
                type="button"
                disabled={readOnly}
                onClick={() => toggleBuiltIn(f.token)}
                className={`p-2.5 rounded-xl border text-left transition ${
                  active
                    ? 'bg-cyan-500/15 border-cyan-400/60 text-cyan-100'
                    : 'bg-slate-950/60 border-slate-800 text-slate-400 hover:border-slate-700'
                }`}
              >
                <div className="text-xs font-bold leading-tight">{f.label}</div>
                <div className="text-[11px] font-mono text-cyan-300/90 mt-0.5">{f.token}</div>
              </button>
            );
          })}
        </div>

        {!readOnly && config.namedEntries.some((n) => n.legacyAfterToken) && (
          <label className="flex items-start gap-2.5 pt-2 border-t border-slate-800 text-xs text-slate-300 cursor-pointer">
            <input
              type="checkbox"
              checked={config.optimizeNamedPlacement}
              onChange={(e) =>
                onChange(
                  { ...config, optimizeNamedPlacement: e.target.checked },
                  e.target.checked
                    ? 'Activada colocación optimizada de +mr.mime / +yamask en bloque OR principal'
                    : 'Restaurada colocación exacta original tras !ultraente'
                )
              }
              className="mt-0.5 rounded border-slate-600 accent-cyan-500"
            />
            <span>
              <strong>Optimizar precedencia de nombres/familias</strong> (colocar{' '}
              <code className="text-cyan-300">raichu, +mr.mime, +yamask</code> en el bloque principal
              OR en vez de tras <code className="text-cyan-300">!ultraente</code>). Desactívalo para
              mantener el orden exacto de tu código original.
            </span>
          </label>
        )}
      </div>

      {/* Custom Exclusion Tags */}
      <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-4 space-y-3">
        <div>
          <h2 className="text-sm font-bold flex items-center gap-2">
            <Tag className="w-4 h-4 text-purple-400" />
            Etiquetas personalizadas excluidas
          </h2>
          <p className="text-xs text-slate-400 mt-0.5">
            Etiquetas propias del juego (ej. <code className="text-purple-300">!pvp</code>,{' '}
            <code className="text-purple-300">!ceuta</code>, <code className="text-purple-300">!alfredo</code>,{' '}
            <code className="text-purple-300">!triturar</code>...).
          </p>
        </div>

        <div className="flex flex-wrap gap-1.5">
          {config.customTags.length === 0 ? (
            <span className="text-xs text-slate-500">Sin etiquetas personalizadas todavía.</span>
          ) : (
            config.customTags.map((tag) => {
              const display = tag.startsWith('=') ? tag.slice(1) : `!${tag}`;
              return (
                <span
                  key={tag}
                  className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full bg-purple-500/15 border border-purple-500/40 text-xs font-mono text-purple-200"
                >
                  {display}
                  {!readOnly && (
                    <button
                      type="button"
                      onClick={() => removeCustomTag(tag)}
                      aria-label={`Quitar ${display}`}
                      className="text-purple-300 hover:text-red-300"
                    >
                      <X className="w-3 h-3" />
                    </button>
                  )}
                </span>
              );
            })
          )}
        </div>

        {!readOnly && (
          <form onSubmit={addCustomTag} className="flex gap-2">
            <input
              type="text"
              value={newTag}
              onChange={(e) => setNewTag(e.target.value)}
              placeholder="Nueva etiqueta (ej: pvp, evento, alfredo)..."
              className="flex-1 px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-xs font-mono focus:outline-none focus:border-purple-400"
            />
            <button
              type="submit"
              className="px-3.5 py-2 rounded-xl bg-purple-600 hover:bg-purple-500 text-white text-xs font-bold flex items-center gap-1"
            >
              <Plus className="w-3.5 h-3.5" />
              Añadir
            </button>
          </form>
        )}
      </div>

      {/* Live Pokémon GO Search Simulator */}
      <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-4 space-y-3">
        <div>
          <h2 className="text-sm font-bold flex items-center gap-2">
            <FlaskConical className="w-4 h-4 text-emerald-400" />
            Simulador de prueba de filtro
          </h2>
          <p className="text-xs text-slate-400 mt-0.5">
            Comprueba en vivo si un Pokémon aparecería al pegar este código en Pokémon GO.
          </p>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-1.5">
          {SIMULATOR_PRESETS.map((preset) => {
            const matched = evaluatePogoSearch(generatedCode, preset.mon);
            return (
              <div
                key={preset.label}
                className={`px-3 py-2 rounded-xl border text-xs flex items-center justify-between gap-2 ${
                  matched
                    ? 'bg-emerald-500/10 border-emerald-500/35 text-emerald-100'
                    : 'bg-slate-950/60 border-slate-800 text-slate-400'
                }`}
              >
                <span className="truncate">{preset.label}</span>
                {matched ? (
                  <span className="shrink-0 flex items-center gap-1 text-[10px] font-bold text-emerald-300">
                    <CheckCircle2 className="w-3.5 h-3.5" /> SALE
                  </span>
                ) : (
                  <span className="shrink-0 flex items-center gap-1 text-[10px] font-bold text-slate-500">
                    <XCircle className="w-3.5 h-3.5" /> OCULTO
                  </span>
                )}
              </div>
            );
          })}
        </div>

        <div className="pt-2 border-t border-slate-800 space-y-2">
          <p className="text-xs font-semibold text-slate-300">Prueba personalizada:</p>
          <div className="grid grid-cols-3 gap-2">
            <input
              type="number"
              min={1}
              max={1025}
              value={testDex}
              onChange={(e) => setTestDex(e.target.value)}
              placeholder="Nº Dex"
              className="px-2.5 py-1.5 rounded-lg bg-slate-950 border border-slate-700 text-xs font-mono"
            />
            <input
              type="text"
              value={testNickname}
              onChange={(e) => setTestNickname(e.target.value)}
              placeholder="Apodo (ej: Floral)"
              className="px-2.5 py-1.5 rounded-lg bg-slate-950 border border-slate-700 text-xs"
            />
            <input
              type="text"
              value={testTags}
              onChange={(e) => setTestTags(e.target.value)}
              placeholder="Etiquetas (pvp,ceuta)"
              className="px-2.5 py-1.5 rounded-lg bg-slate-950 border border-slate-700 text-xs"
            />
          </div>
          <div className="flex flex-wrap gap-1.5">
            {([
              ['shiny', 'Variocolor'],
              ['iv100', '4* (100%)'],
              ['traded', 'Intercambiado'],
              ['shadow', 'Oscuro'],
              ['costume', 'Disfraz'],
              ['favorite', 'Favorito'],
            ] as const).map(([key, label]) => (
              <button
                key={key}
                type="button"
                onClick={() => setTestFlags((prev) => ({ ...prev, [key]: !prev[key] }))}
                className={`px-2 py-1 rounded-lg text-[11px] border ${
                  testFlags[key]
                    ? 'bg-cyan-500/20 border-cyan-400 text-cyan-200'
                    : 'bg-slate-950 border-slate-800 text-slate-400'
                }`}
              >
                {label}
              </button>
            ))}
          </div>
          <div
            className={`p-2.5 rounded-xl border text-xs font-bold flex items-center justify-between ${
              customSimMatch
                ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-200'
                : 'bg-rose-500/10 border-rose-500/35 text-rose-200'
            }`}
          >
            <span>Resultado para #{testDex || '?'}:</span>
            <span>{customSimMatch ? '✅ APARECE EN EL FILTRO' : '❌ NO APARECE (EXCLUIDO)'}</span>
          </div>
        </div>
      </div>
    </div>
  );
};

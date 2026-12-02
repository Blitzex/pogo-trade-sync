import React, { useEffect, useMemo, useState } from 'react';
import { Trophy, Search, Plus, Trash2, Info, Layers, Power, ScanEye } from 'lucide-react';
import { POKEDEX, POKEDEX_BY_ID, formatDexNumber, getPokemonSpriteUrl } from '../data/pokedex';
import { getPokemonSizeData, type PokemonTypeId } from '../data/showcaseSizes';
import { normalizeToken } from '../data/vivillon';
import {
  DEFAULT_IV_RENAME_RULES,
  type IvRenameRules,
} from '../engine/ivRenameEngine';
import {
  POKEMON_TYPES_ES,
  calculateShowcaseScore,
  getTopShowcaseSpecies,
  type ShowcaseMode,
} from '../engine/showcaseEngine';
import {
  enableOverlayScreenScan,
  getOverlayStatus,
  startFloatingOverlay,
  stopFloatingOverlay,
  syncOverlayConfig,
  type OverlayStatus,
} from '../services/calcyOverlayService';
import type { TrainerTeam } from '../types/appTypes';

interface SavedCandidate {
  id: string;
  dexId: number;
  name: string;
  heightM: number;
  weightKg: number;
  isXxl: boolean;
  minPoints: number;
  maxPoints: number;
}

interface ShowcasePanelProps {
  rules?: IvRenameRules;
  team?: TrainerTeam;
  onToast?: (msg: string) => void;
}

export const ShowcasePanel: React.FC<ShowcasePanelProps> = ({
  rules = DEFAULT_IV_RENAME_RULES,
  team = 'mystic',
  onToast,
}) => {
  const [mode, setMode] = useState<ShowcaseMode>('species');
  const [typeFilter, setTypeFilter] = useState<PokemonTypeId>('dragon');
  const [dexId, setDexId] = useState<number>(445); // Garchomp default
  const [speciesSearch, setSpeciesSearch] = useState('');
  const [heightInput, setHeightInput] = useState('3.25');
  const [weightInput, setWeightInput] = useState('195.0');
  const [atk, setAtk] = useState(15);
  const [def, setDef] = useState(15);
  const [sta, setSta] = useState(15);
  const [isXxl, setIsXxl] = useState(true);
  const [candidates, setCandidates] = useState<SavedCandidate[]>([]);
  const [overlayStatus, setOverlayStatus] = useState<OverlayStatus>({
    running: false,
    hasOverlayPermission: false,
    hasScreenScanPermission: false,
  });

  const selectedSpecies = POKEDEX_BY_ID.get(dexId);
  const baseSize = useMemo(() => getPokemonSizeData(dexId), [dexId]);

  const parsedHeight = parseFloat(heightInput.replace(',', '.')) || 0;
  const parsedWeight = parseFloat(weightInput.replace(',', '.')) || 0;

  useEffect(() => {
    void getOverlayStatus().then(setOverlayStatus);
  }, []);

  useEffect(() => {
    if (overlayStatus.running) {
      void syncOverlayConfig(rules, selectedSpecies?.name ?? 'Garchomp', team, {
        defaultHeightM: parsedHeight > 0 ? parsedHeight : undefined,
        defaultWeightKg: parsedWeight > 0 ? parsedWeight : undefined,
        defaultIsXxl: isXxl,
      });
    }
  }, [rules, selectedSpecies?.name, team, parsedHeight, parsedWeight, isXxl, overlayStatus.running]);

  const handleToggleXxlOverlay = async () => {
    if (overlayStatus.running) {
      const res = await stopFloatingOverlay();
      onToast?.(res.message);
      setOverlayStatus((s) => ({ ...s, running: false }));
      return;
    }
    const res = await startFloatingOverlay(
      rules,
      selectedSpecies?.name ?? 'Garchomp',
      team,
      {
        initialTab: 'xxl',
        defaultHeightM: parsedHeight > 0 ? parsedHeight : undefined,
        defaultWeightKg: parsedWeight > 0 ? parsedWeight : undefined,
        defaultIsXxl: isXxl,
      }
    );
    onToast?.(res.message);
    const refreshed = await getOverlayStatus();
    setOverlayStatus({ ...refreshed, running: res.running });
  };

  const handleEnableScreenScan = async () => {
    const res = await enableOverlayScreenScan();
    onToast?.(res.message);
    const refreshed = await getOverlayStatus();
    setOverlayStatus(refreshed);
  };

  const searchResults = useMemo(() => {
    const q = normalizeToken(speciesSearch);
    if (!q) return [];
    return POKEDEX.filter(
      (p) =>
        normalizeToken(p.name).includes(q) ||
        String(p.id) === q ||
        formatDexNumber(p.id).includes(q)
    ).slice(0, 8);
  }, [speciesSearch]);

  const score = useMemo(
    () =>
      calculateShowcaseScore({
        dexId,
        heightM: parsedHeight,
        weightKg: parsedWeight,
        atk,
        def,
        sta,
        isXxl,
        mode,
        typeFilter: mode === 'type-legacy' ? typeFilter : undefined,
      }),
    [dexId, parsedHeight, parsedWeight, atk, def, sta, isXxl, mode, typeFilter]
  );

  const topSpecies = useMemo(() => {
    if (mode === 'type-legacy') return getTopShowcaseSpecies(typeFilter, 5);
    if (mode === 'buddy') return getTopShowcaseSpecies(undefined, 5);
    return [];
  }, [mode, typeFilter]);

  const selectSpecies = (newDex: number) => {
    setDexId(newDex);
    setSpeciesSearch('');
    const sz = getPokemonSizeData(newDex);
    // Pre-fill a typical XXL example so user immediately sees realistic numbers
    setHeightInput((sz.heightM * 1.65).toFixed(2));
    setWeightInput((sz.weightKg * 2.0).toFixed(2));
    setIsXxl(true);
  };

  const addToComparator = () => {
    if (score.exactPoints <= 0) return;
    const item: SavedCandidate = {
      id: `${dexId}-${Date.now()}`,
      dexId,
      name: selectedSpecies?.name ?? `#${dexId}`,
      heightM: parsedHeight,
      weightKg: parsedWeight,
      isXxl,
      minPoints: score.minPoints,
      maxPoints: score.maxPoints,
    };
    setCandidates((prev) =>
      [item, ...prev].sort((a, b) => b.maxPoints - a.maxPoints).slice(0, 10)
    );
  };

  const scoreRangeText =
    score.exactPoints <= 0
      ? '—'
      : score.minPoints === score.maxPoints
      ? `${score.exactPoints}`
      : `${score.minPoints} – ${score.maxPoints}`;

  return (
    <div className="space-y-4">
      {/* Floating XXL Overlay Controller */}
      <div className="bg-gradient-to-br from-slate-900 via-slate-900 to-amber-950/45 border border-amber-500/40 rounded-2xl p-4 space-y-3">
        <div className="flex items-start justify-between gap-2">
          <div>
            <h2 className="text-sm font-bold flex items-center gap-2 text-amber-200">
              <Layers className="w-4 h-4 text-amber-400" />
              Modo Flotante XXL sobre Pokémon GO
            </h2>
            <p className="text-xs text-slate-300 mt-0.5">
              Activa la burbuja flotante <strong>XXL</strong> para calcular la puntuación de Exhibiciones directamente encima de Pokémon GO (y alternar entre <strong>XXL</strong> e <strong>IV</strong> con un toque).
            </p>
          </div>
          <span
            className={`shrink-0 px-2 py-0.5 rounded-full text-[10px] font-bold border ${
              overlayStatus.running
                ? 'bg-emerald-500/20 border-emerald-400/50 text-emerald-200'
                : 'bg-slate-800 border-slate-700 text-slate-400'
            }`}
          >
            {overlayStatus.running ? 'Activo' : 'Apagado'}
          </span>
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 gap-2">
          <button
            type="button"
            onClick={handleToggleXxlOverlay}
            className={`py-2.5 px-3 rounded-xl text-xs font-bold flex items-center justify-center gap-2 transition ${
              overlayStatus.running
                ? 'bg-rose-500/20 border border-rose-500/50 text-rose-200 hover:bg-rose-500/30'
                : 'bg-gradient-to-r from-amber-400 to-orange-500 text-slate-950 shadow-lg shadow-amber-500/20'
            }`}
          >
            <Power className="w-4 h-4" />
            {overlayStatus.running
              ? 'Desactivar botón flotante'
              : 'Activar botón flotante XXL'}
          </button>

          <button
            type="button"
            onClick={handleEnableScreenScan}
            className={`py-2.5 px-3 rounded-xl text-xs font-bold border flex items-center justify-center gap-2 transition ${
              overlayStatus.hasScreenScanPermission
                ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-200'
                : 'bg-slate-950 border-slate-700 text-slate-200 hover:border-amber-400'
            }`}
          >
            <ScanEye className="w-4 h-4 text-amber-400" />
            {overlayStatus.hasScreenScanPermission
              ? 'Escaneo automático activo'
              : 'Activar escaneo en pantalla'}
          </button>
        </div>

        <p className="text-[11px] text-slate-400">
          Con el escaneo en pantalla activo, abre cualquier Pokémon en Pokémon GO y toca la burbuja <strong>XXL</strong>: leerá automáticamente el <strong>nombre, altura (m), peso (kg) y etiqueta XXL</strong> y te mostrará los puntos exactos al instante.
        </p>
      </div>

      <div className="bg-slate-900/85 border border-slate-800 rounded-2xl p-4 space-y-3">
        <div>
          <h2 className="text-sm font-bold flex items-center gap-2">
            <Trophy className="w-4 h-4 text-amber-400" />
            Calculadora de Exhibiciones XXL
          </h2>
          <p className="text-xs text-slate-400 mt-0.5">
            Fórmula oficial de Pokémon GO (800 pts altura · 150 pts peso · 50 pts IV · +178 bonus XXL = máx. 1.178 pts por especie).
          </p>
        </div>

        {/* Mode Switch */}
        <div className="grid grid-cols-3 gap-1.5">
          {([
            ['species', 'Especie / Tipo actual'],
            ['type-legacy', 'Tipo (clásico)'],
            ['buddy', 'Gran Compañero'],
          ] as [ShowcaseMode, string][]).map(([m, label]) => (
            <button
              key={m}
              type="button"
              onClick={() => setMode(m)}
              className={`py-2 px-1.5 rounded-xl text-[11px] font-bold border transition ${
                mode === m
                  ? 'bg-amber-400 text-slate-950 border-amber-300'
                  : 'bg-slate-950 text-slate-300 border-slate-800'
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        {mode === 'type-legacy' && (
          <div className="space-y-1.5">
            <label htmlFor="showcase-type" className="text-xs font-semibold text-slate-300">
              Tipo de exhibición
            </label>
            <select
              id="showcase-type"
              value={typeFilter}
              onChange={(e) => setTypeFilter(e.target.value as PokemonTypeId)}
              className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-xs"
            >
              {POKEMON_TYPES_ES.map((t) => (
                <option key={t.id} value={t.id}>
                  {t.label} (base: {t.baselineName})
                </option>
              ))}
            </select>
          </div>
        )}

        {topSpecies.length > 0 && (
          <div className="p-2.5 rounded-xl bg-amber-950/25 border border-amber-500/30 text-[11px] text-amber-100 space-y-1">
            <div className="font-bold text-amber-300">
              Top 5 mejores especies ({mode === 'buddy' ? 'Gran Compañero' : 'Tipo'}):
            </div>
            <div className="flex flex-wrap gap-1.5">
              {topSpecies.map((sp) => (
                <button
                  key={sp.dexId}
                  type="button"
                  onClick={() => selectSpecies(sp.dexId)}
                  className="px-2 py-0.5 rounded-lg bg-slate-900/90 border border-amber-500/30 text-[11px] hover:border-amber-300"
                >
                  {sp.name} (~{sp.estimatedMaxScore})
                </button>
              ))}
            </div>
          </div>
        )}
      </div>

      {/* Species Picker + Dimensions */}
      <div className="bg-slate-900/85 border border-slate-800 rounded-2xl p-4 space-y-3.5">
        <div className="relative">
          <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={speciesSearch}
            onChange={(e) => setSpeciesSearch(e.target.value)}
            placeholder="Cambiar Pokémon (ej: Wailord, Kyurem, Snorlax, Pikachu)..."
            className="w-full pl-9 pr-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-xs focus:outline-none focus:border-amber-400"
          />
          {searchResults.length > 0 && (
            <div className="mt-1.5 flex flex-wrap gap-1.5">
              {searchResults.map((p) => (
                <button
                  key={p.id}
                  type="button"
                  onClick={() => selectSpecies(p.id)}
                  className="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-amber-200 font-semibold"
                >
                  #{formatDexNumber(p.id)} {p.name}
                </button>
              ))}
            </div>
          )}
        </div>

        {/* Selected Pokémon Base Stats */}
        <div className="flex items-center gap-3 p-2.5 rounded-xl bg-slate-950/70 border border-slate-800">
          <img
            src={getPokemonSpriteUrl(dexId, false)}
            alt={selectedSpecies?.name ?? ''}
            className="w-14 h-14 object-contain bg-slate-900 rounded-xl p-1 shrink-0"
          />
          <div className="min-w-0 flex-1">
            <div className="font-bold text-sm">
              #{formatDexNumber(dexId)} {selectedSpecies?.name}
            </div>
            <div className="text-[11px] text-slate-400">
              Media oficial: <strong>{baseSize.heightM} m</strong> ·{' '}
              <strong>{baseSize.weightKg} kg</strong>
            </div>
            <div className="text-[11px] text-amber-300 font-semibold mt-0.5">
              Tamaño estimado: {score.sizeCategoryEstimate} (XXL ≥ {(baseSize.heightM * 1.5).toFixed(2)} m)
            </div>
          </div>
        </div>

        {/* Inputs */}
        <div className="grid grid-cols-2 gap-2.5">
          <div className="space-y-1">
            <label htmlFor="showcase-height" className="text-xs font-semibold text-slate-300">
              Altura (m)
            </label>
            <input
              id="showcase-height"
              type="text"
              inputMode="decimal"
              value={heightInput}
              onChange={(e) => setHeightInput(e.target.value)}
              className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-sm font-mono focus:outline-none focus:border-amber-400"
            />
          </div>

          <div className="space-y-1">
            <label htmlFor="showcase-weight" className="text-xs font-semibold text-slate-300">
              Peso (kg)
            </label>
            <input
              id="showcase-weight"
              type="text"
              inputMode="decimal"
              value={weightInput}
              onChange={(e) => setWeightInput(e.target.value)}
              className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-sm font-mono focus:outline-none focus:border-amber-400"
            />
          </div>
        </div>

        <div className="grid grid-cols-3 gap-2">
          {([
            ['Atq IV', atk, setAtk],
            ['Def IV', def, setDef],
            ['Est IV', sta, setSta],
          ] as const).map(([label, val, setter]) => (
            <div key={label} className="space-y-1">
              <label className="text-[11px] font-semibold text-slate-300">{label}</label>
              <input
                type="number"
                min={0}
                max={15}
                value={val}
                onChange={(e) => setter(Math.max(0, Math.min(15, Number(e.target.value) || 0)))}
                className="w-full px-2.5 py-1.5 rounded-xl bg-slate-950 border border-slate-700 text-xs font-mono"
              />
            </div>
          ))}
        </div>

        <label className="flex items-center justify-between p-2.5 rounded-xl bg-slate-950 border border-slate-800 text-xs cursor-pointer">
          <span className="font-semibold text-slate-200">
            ¿Tiene etiqueta <strong>XXL</strong> en Pokémon GO? (+178 pts)
          </span>
          <input
            type="checkbox"
            checked={isXxl}
            onChange={(e) => setIsXxl(e.target.checked)}
            className="accent-amber-400 w-4 h-4"
          />
        </label>

        {/* Live Score Result */}
        <div className="p-4 rounded-2xl bg-gradient-to-br from-amber-950/40 via-slate-950 to-slate-950 border border-amber-400/50 space-y-2.5">
          <div className="flex items-center justify-between">
            <div>
              <div className="text-[10px] uppercase tracking-wider text-amber-300 font-bold">
                Puntuación estimada en Exhibición
              </div>
              <div
                data-testid="showcase-points-output"
                className="text-3xl font-black text-amber-300 font-mono mt-0.5"
              >
                {scoreRangeText} <span className="text-sm font-semibold">pts</span>
              </div>
            </div>
            <button
              type="button"
              onClick={addToComparator}
              className="px-3 py-2 rounded-xl bg-amber-400 hover:bg-amber-300 text-slate-950 font-bold text-xs flex items-center gap-1"
            >
              <Plus className="w-3.5 h-3.5" />
              Comparar
            </button>
          </div>

          <div className="grid grid-cols-4 gap-1.5 text-center text-[11px]">
            <div className="p-1.5 rounded-lg bg-slate-900/90 border border-slate-800">
              <div className="text-slate-400 text-[10px]">Altura</div>
              <div className="font-mono font-bold text-cyan-300">{score.heightPoints}</div>
            </div>
            <div className="p-1.5 rounded-lg bg-slate-900/90 border border-slate-800">
              <div className="text-slate-400 text-[10px]">Peso</div>
              <div className="font-mono font-bold text-emerald-300">{score.weightPoints}</div>
            </div>
            <div className="p-1.5 rounded-lg bg-slate-900/90 border border-slate-800">
              <div className="text-slate-400 text-[10px]">IVs</div>
              <div className="font-mono font-bold text-purple-300">{score.ivPoints}</div>
            </div>
            <div className="p-1.5 rounded-lg bg-slate-900/90 border border-slate-800">
              <div className="text-slate-400 text-[10px]">Bonus XXL</div>
              <div className="font-mono font-bold text-amber-300">+{score.xxlBonus}</div>
            </div>
          </div>

          <p className="text-[10px] text-slate-400 flex items-start gap-1.5">
            <Info className="w-3.5 h-3.5 shrink-0 mt-0.5" />
            El rango mínimo-máximo compensa el redondeo decimal que muestra Pokémon GO en la ficha del Pokémon.
          </p>
        </div>
      </div>

      {/* Side-by-side XXL Comparator */}
      {candidates.length > 0 && (
        <div className="bg-slate-900/85 border border-slate-800 rounded-2xl p-4 space-y-2.5">
          <div className="flex items-center justify-between">
            <h3 className="text-xs font-bold text-slate-200">
              Comparador rápido (ordenado de mayor a menor puntuación)
            </h3>
            <button
              type="button"
              onClick={() => setCandidates([])}
              className="text-[11px] text-slate-400 hover:text-rose-300"
            >
              Limpiar
            </button>
          </div>
          <div className="space-y-1.5">
            {candidates.map((c, idx) => (
              <div
                key={c.id}
                className="p-2.5 rounded-xl bg-slate-950/80 border border-slate-800 flex items-center justify-between gap-2 text-xs"
              >
                <div className="flex items-center gap-2 min-w-0">
                  <span className="w-5 h-5 rounded-full bg-amber-400/20 text-amber-300 text-[10px] font-bold flex items-center justify-center shrink-0">
                    #{idx + 1}
                  </span>
                  <div className="min-w-0">
                    <div className="font-bold truncate">
                      {c.name} {c.isXxl ? '(XXL)' : ''}
                    </div>
                    <div className="text-[10px] text-slate-400 font-mono">
                      {c.heightM}m · {c.weightKg}kg
                    </div>
                  </div>
                </div>
                <div className="flex items-center gap-2 shrink-0">
                  <span className="font-mono font-black text-amber-300">
                    {c.minPoints === c.maxPoints
                      ? `${c.maxPoints} pts`
                      : `${c.minPoints}-${c.maxPoints} pts`}
                  </span>
                  <button
                    type="button"
                    onClick={() => setCandidates((prev) => prev.filter((x) => x.id !== c.id))}
                    className="text-slate-500 hover:text-rose-400"
                  >
                    <Trash2 className="w-3.5 h-3.5" />
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

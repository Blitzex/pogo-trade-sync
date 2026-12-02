import React, { useEffect, useMemo, useState } from 'react';
import { Search, Plus, Trash2, Layers, Power, ScanEye } from 'lucide-react';
import { POKEDEX, POKEDEX_BY_ID, formatDexNumber, getPokemonSpriteUrl } from '../data/pokedex';
import { getPokemonSizeData, type PokemonTypeId } from '../data/showcaseSizes';
import { normalizeToken } from '../data/vivillon';
import { DEFAULT_IV_RENAME_RULES, type IvRenameRules } from '../engine/ivRenameEngine';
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
  const [dexId, setDexId] = useState<number>(445);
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
    const res = await startFloatingOverlay(rules, selectedSpecies?.name ?? 'Garchomp', team, {
      initialTab: 'xxl',
      defaultHeightM: parsedHeight > 0 ? parsedHeight : undefined,
      defaultWeightKg: parsedWeight > 0 ? parsedWeight : undefined,
      defaultIsXxl: isXxl,
    });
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
    ).slice(0, 6);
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
      [item, ...prev].sort((a, b) => b.maxPoints - a.maxPoints).slice(0, 8)
    );
  };

  const scoreRangeText =
    score.exactPoints <= 0
      ? '—'
      : score.minPoints === score.maxPoints
      ? `${score.exactPoints}`
      : `${score.minPoints} – ${score.maxPoints}`;

  return (
    <div className="space-y-3">
      {/* Compact 1-row Floating Overlay Bar */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-3 flex items-center justify-between gap-2">
        <div className="flex items-center gap-2 min-w-0">
          <Layers className="w-4 h-4 text-slate-400 shrink-0" />
          <div className="min-w-0">
            <div className="text-xs font-semibold text-slate-100 flex items-center gap-1.5">
              Flotante XXL
              <span
                className={`w-1.5 h-1.5 rounded-full ${
                  overlayStatus.running ? 'bg-emerald-400' : 'bg-slate-600'
                }`}
              />
            </div>
            <div className="text-[10px] text-slate-400 truncate">
              {overlayStatus.hasScreenScanPermission ? 'Escaneo OCR activo' : 'Sobre Pokémon GO'}
            </div>
          </div>
        </div>

        <div className="flex items-center gap-1.5 shrink-0">
          <button
            type="button"
            onClick={handleEnableScreenScan}
            title="Activar escaneo automático en pantalla"
            className={`px-2.5 py-1.5 rounded-xl text-[11px] font-semibold border flex items-center gap-1 transition ${
              overlayStatus.hasScreenScanPermission
                ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-300'
                : 'bg-slate-950 border-slate-800 text-slate-300'
            }`}
          >
            <ScanEye className="w-3.5 h-3.5" />
            OCR
          </button>

          <button
            type="button"
            onClick={handleToggleXxlOverlay}
            className={`px-3 py-1.5 rounded-xl text-[11px] font-bold flex items-center gap-1 transition ${
              overlayStatus.running
                ? 'bg-rose-500/15 border border-rose-500/40 text-rose-200'
                : 'bg-cyan-500 text-slate-950'
            }`}
          >
            <Power className="w-3.5 h-3.5" />
            {overlayStatus.running ? 'Quitar' : 'Activar'}
          </button>
        </div>
      </div>

      {/* Main Clean Calculator Card */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-3.5 space-y-3">
        {/* Clean Result Header */}
        <div className="flex items-center justify-between gap-2 pb-3 border-b border-slate-800">
          <div>
            <div className="text-[10px] uppercase tracking-wider text-slate-400 font-semibold">
              Puntuación Exhibición
            </div>
            <div
              data-testid="showcase-points-output"
              className="text-2xl font-black text-white font-mono whitespace-nowrap mt-0.5"
            >
              {scoreRangeText}{' '}
              <span className="text-xs font-semibold text-slate-400">pts</span>
            </div>
            <div className="text-[11px] text-slate-400 mt-0.5 font-mono">
              Alt {score.heightPoints} · Peso {score.weightPoints} · IV {score.ivPoints} · +
              {score.xxlBonus}
            </div>
          </div>

          <button
            type="button"
            onClick={addToComparator}
            className="px-3 py-2 rounded-xl bg-slate-950 hover:bg-slate-800 border border-slate-800 text-slate-200 font-semibold text-xs flex items-center gap-1 shrink-0"
          >
            <Plus className="w-3.5 h-3.5" />
            Guardar
          </button>
        </div>

        {/* Mode Switch */}
        <div className="grid grid-cols-3 gap-1 p-1 rounded-xl bg-slate-950 border border-slate-800">
          {(
            [
              ['species', 'Especie'],
              ['type-legacy', 'Por tipo'],
              ['buddy', 'Compañero'],
            ] as [ShowcaseMode, string][]
          ).map(([m, label]) => (
            <button
              key={m}
              type="button"
              onClick={() => setMode(m)}
              className={`py-1.5 rounded-lg text-[11px] font-semibold transition ${
                mode === m ? 'bg-slate-800 text-white' : 'text-slate-400'
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        {mode === 'type-legacy' && (
          <select
            aria-label="Tipo de exhibición"
            value={typeFilter}
            onChange={(e) => setTypeFilter(e.target.value as PokemonTypeId)}
            className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs text-slate-200"
          >
            {POKEMON_TYPES_ES.map((t) => (
              <option key={t.id} value={t.id}>
                {t.label} (base: {t.baselineName})
              </option>
            ))}
          </select>
        )}

        {topSpecies.length > 0 && (
          <div className="flex items-center gap-1.5 overflow-x-auto no-scrollbar">
            <span className="text-[10px] text-slate-400 shrink-0">Top:</span>
            {topSpecies.map((sp) => (
              <button
                key={sp.dexId}
                type="button"
                onClick={() => selectSpecies(sp.dexId)}
                className="shrink-0 px-2 py-1 rounded-lg bg-slate-950 border border-slate-800 text-[11px] text-slate-300"
              >
                {sp.name}
              </button>
            ))}
          </div>
        )}

        {/* Species Picker */}
        <div className="space-y-2">
          <div className="relative">
            <Search className="w-3.5 h-3.5 text-slate-500 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={speciesSearch}
              onChange={(e) => setSpeciesSearch(e.target.value)}
              placeholder="Buscar Pokémon..."
              className="w-full pl-8 pr-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs focus:outline-none focus:border-cyan-400"
            />
          </div>

          {searchResults.length > 0 && (
            <div className="flex flex-wrap gap-1.5">
              {searchResults.map((p) => (
                <button
                  key={p.id}
                  type="button"
                  onClick={() => selectSpecies(p.id)}
                  className="px-2.5 py-1 rounded-lg bg-slate-800 text-xs text-slate-100 font-medium"
                >
                  #{formatDexNumber(p.id)} {p.name}
                </button>
              ))}
            </div>
          )}

          <div className="flex items-center gap-2.5 p-2 rounded-xl bg-slate-950 border border-slate-800">
            <img
              src={getPokemonSpriteUrl(dexId, false)}
              alt={selectedSpecies?.name ?? ''}
              className="w-10 h-10 object-contain shrink-0"
            />
            <div className="min-w-0 flex-1">
              <div className="font-bold text-xs text-slate-100">
                #{formatDexNumber(dexId)} {selectedSpecies?.name}
              </div>
              <div className="text-[11px] text-slate-400">
                Media: {baseSize.heightM} m · {baseSize.weightKg} kg · {score.sizeCategoryEstimate}
              </div>
            </div>
          </div>
        </div>

        {/* Dimensions */}
        <div className="grid grid-cols-2 gap-2">
          <div className="space-y-1">
            <label htmlFor="showcase-height" className="text-[11px] font-medium text-slate-400">
              Altura (m)
            </label>
            <input
              id="showcase-height"
              type="text"
              inputMode="decimal"
              value={heightInput}
              onChange={(e) => setHeightInput(e.target.value)}
              className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-sm font-mono focus:outline-none focus:border-cyan-400"
            />
          </div>

          <div className="space-y-1">
            <label htmlFor="showcase-weight" className="text-[11px] font-medium text-slate-400">
              Peso (kg)
            </label>
            <input
              id="showcase-weight"
              type="text"
              inputMode="decimal"
              value={weightInput}
              onChange={(e) => setWeightInput(e.target.value)}
              className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-sm font-mono focus:outline-none focus:border-cyan-400"
            />
          </div>
        </div>

        {/* IVs */}
        <div className="grid grid-cols-3 gap-2">
          {(
            [
              ['Atq', atk, setAtk],
              ['Def', def, setDef],
              ['Est', sta, setSta],
            ] as const
          ).map(([label, val, setter]) => (
            <div key={label} className="space-y-1">
              <label className="text-[11px] font-medium text-slate-400">{label} IV</label>
              <input
                type="number"
                min={0}
                max={15}
                value={val}
                onChange={(e) => setter(Math.max(0, Math.min(15, Number(e.target.value) || 0)))}
                className="w-full px-2.5 py-1.5 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono"
              />
            </div>
          ))}
        </div>

        {/* XXL toggle */}
        <label className="flex items-center justify-between px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs cursor-pointer">
          <span className="text-slate-300">Etiqueta XXL (+178 pts)</span>
          <input
            type="checkbox"
            checked={isXxl}
            onChange={(e) => setIsXxl(e.target.checked)}
            className="accent-cyan-400 w-4 h-4"
          />
        </label>
      </div>

      {/* Compact Comparator List */}
      {candidates.length > 0 && (
        <div className="bg-slate-900 border border-slate-800 rounded-2xl p-3 space-y-2">
          <div className="flex items-center justify-between">
            <span className="text-xs font-semibold text-slate-300">Comparador</span>
            <button
              type="button"
              onClick={() => setCandidates([])}
              className="text-[11px] text-slate-400"
            >
              Limpiar
            </button>
          </div>
          <div className="space-y-1.5">
            {candidates.map((c, idx) => (
              <div
                key={c.id}
                className="px-2.5 py-2 rounded-xl bg-slate-950 border border-slate-800 flex items-center justify-between gap-2 text-xs"
              >
                <div className="min-w-0">
                  <span className="text-slate-400 mr-1.5">#{idx + 1}</span>
                  <span className="font-semibold text-slate-100">{c.name}</span>
                  <span className="text-[10px] text-slate-400 ml-1.5 font-mono">
                    {c.heightM}m · {c.weightKg}kg
                  </span>
                </div>
                <div className="flex items-center gap-2 shrink-0">
                  <span className="font-mono font-bold text-slate-100">
                    {c.minPoints === c.maxPoints
                      ? `${c.maxPoints}`
                      : `${c.minPoints}–${c.maxPoints}`}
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

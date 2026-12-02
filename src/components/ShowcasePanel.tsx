import React, { useEffect, useMemo, useState } from 'react';
import { Search, Plus, Trash2, Layers, Power, ScanEye } from 'lucide-react';
import { POKEDEX, POKEDEX_BY_ID, formatDexNumber, getPokemonSpriteUrl } from '../data/pokedex';
import { type PokemonTypeId } from '../data/showcaseSizes';
import { getFormVariantsForDex } from '../data/pokemonCombatStats';
import { normalizeToken } from '../data/vivillon';
import { DEFAULT_IV_RENAME_RULES, type IvRenameRules } from '../engine/ivRenameEngine';
import {
  POKEMON_TYPES_ES,
  calculateShowcaseScore,
  getEffectiveSpeciesSize,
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
} from '../services/floatingOverlayService';
import type { SavedShowcaseCandidate, TrainerTeam } from '../types/appTypes';

interface ShowcasePanelProps {
  rules?: IvRenameRules;
  team?: TrainerTeam;
  savedCandidates?: SavedShowcaseCandidate[];
  onChangeCandidates?: (next: SavedShowcaseCandidate[]) => void;
  onToast?: (msg: string) => void;
}

export const ShowcasePanel: React.FC<ShowcasePanelProps> = ({
  rules = DEFAULT_IV_RENAME_RULES,
  team = 'mystic',
  savedCandidates,
  onChangeCandidates,
  onToast,
}) => {
  const [mode, setMode] = useState<ShowcaseMode>('species');
  const [typeFilter, setTypeFilter] = useState<PokemonTypeId>('dragon');
  const [dexId, setDexId] = useState<number | null>(null);
  const [formId, setFormId] = useState<string>('');
  const [speciesSearch, setSpeciesSearch] = useState('');
  const [heightInput, setHeightInput] = useState('');
  const [weightInput, setWeightInput] = useState('');
  const [atk, setAtk] = useState(0);
  const [def, setDef] = useState(0);
  const [sta, setSta] = useState(0);
  const [isXxl, setIsXxl] = useState(false);
  const [localCandidates, setLocalCandidates] = useState<SavedShowcaseCandidate[]>([]);
  const candidates = savedCandidates ?? localCandidates;
  const setCandidates = (updater: (prev: SavedShowcaseCandidate[]) => SavedShowcaseCandidate[]) => {
    const next = updater(candidates);
    if (onChangeCandidates) {
      onChangeCandidates(next);
    } else {
      setLocalCandidates(next);
    }
  };
  const [overlayStatus, setOverlayStatus] = useState<OverlayStatus>({
    running: false,
    hasOverlayPermission: false,
    hasScreenScanPermission: false,
  });

  const selectedSpecies = dexId != null ? POKEDEX_BY_ID.get(dexId) : undefined;
  const formVariants = useMemo(
    () => (dexId != null ? getFormVariantsForDex(dexId) : []),
    [dexId]
  );
  const baseSize = useMemo(
    () => (dexId != null ? getEffectiveSpeciesSize(dexId, formId || undefined) : null),
    [dexId, formId]
  );

  const parsedHeight = parseFloat(heightInput.replace(',', '.')) || 0;
  const parsedWeight = parseFloat(weightInput.replace(',', '.')) || 0;

  useEffect(() => {
    void getOverlayStatus().then(setOverlayStatus);
  }, []);

  useEffect(() => {
    if (overlayStatus.running) {
      void syncOverlayConfig(rules, selectedSpecies?.name ?? '', team, {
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
    const res = await startFloatingOverlay(rules, selectedSpecies?.name ?? '', team, {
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

  const score = useMemo(() => {
    if (dexId == null || parsedHeight <= 0 || parsedWeight <= 0) {
      return {
        exactPoints: 0,
        minPoints: 0,
        maxPoints: 0,
        heightPoints: 0,
        weightPoints: 0,
        ivPoints: 0,
        xxlBonus: 0,
        sizeCategoryEstimate: '—',
      };
    }
    return calculateShowcaseScore({
      dexId,
      formId: formId || undefined,
      heightM: parsedHeight,
      weightKg: parsedWeight,
      atk,
      def,
      sta,
      isXxl,
      mode,
      typeFilter: mode === 'type-legacy' ? typeFilter : undefined,
    });
  }, [dexId, formId, parsedHeight, parsedWeight, atk, def, sta, isXxl, mode, typeFilter]);

  const topSpecies = useMemo(() => {
    if (mode === 'type-legacy') return getTopShowcaseSpecies(typeFilter, 5);
    if (mode === 'buddy') return getTopShowcaseSpecies(undefined, 5);
    return [];
  }, [mode, typeFilter]);

  const selectSpecies = (newDex: number) => {
    setDexId(newDex);
    setFormId('');
    setSpeciesSearch('');
    setHeightInput('');
    setWeightInput('');
    setIsXxl(false);
  };

  const addToComparator = () => {
    if (dexId == null || score.exactPoints <= 0) return;
    const activeForm = formVariants.find((v) => v.formId === formId);
    const item: SavedShowcaseCandidate = {
      id: `${dexId}-${formId || 'base'}-${Date.now()}`,
      dexId,
      formId: formId || undefined,
      name: activeForm?.label ?? selectedSpecies?.name ?? `#${dexId}`,
      heightM: parsedHeight,
      weightKg: parsedWeight,
      isXxl,
      minPoints: score.minPoints,
      maxPoints: score.maxPoints,
      savedAt: Date.now(),
    };
    setCandidates((prev) =>
      [item, ...prev].sort((a, b) => b.maxPoints - a.maxPoints).slice(0, 12)
    );
    onToast?.(`Guardado en comparador: ${item.name} (${item.maxPoints} pts)`);
  };

  const scoreRangeText =
    score.exactPoints <= 0
      ? '—'
      : score.minPoints === score.maxPoints
      ? `${score.exactPoints}`
      : `${score.minPoints} – ${score.maxPoints}`;

  return (
    <div className="space-y-3.5">
      {/* Floating Overlay Pill Bar */}
      <div className="soft-card rounded-3xl p-3.5 flex items-center justify-between gap-2">
        <div className="flex items-center gap-2.5 min-w-0">
          <div className="w-9 h-9 rounded-2xl bg-amber-100 text-amber-700 flex items-center justify-center shrink-0">
            <Layers className="w-4 h-4" />
          </div>
          <div className="min-w-0">
            <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
              Flotante XXL
              <span
                className={`w-2 h-2 rounded-full ${
                  overlayStatus.running ? 'bg-emerald-500' : 'bg-zinc-300'
                }`}
              />
            </div>
            <div className="text-[11px] text-zinc-500 truncate">
              {overlayStatus.hasScreenScanPermission ? 'Escaneo OCR activo' : 'Sobre Pokémon GO'}
            </div>
          </div>
        </div>

        <div className="flex items-center gap-1.5 shrink-0">
          <button
            type="button"
            onClick={handleEnableScreenScan}
            className={`px-3 py-1.5 rounded-full text-xs font-bold border flex items-center gap-1 transition ${
              overlayStatus.hasScreenScanPermission
                ? 'bg-emerald-50 border-emerald-200 text-emerald-700'
                : 'bg-zinc-100 border-transparent text-zinc-700'
            }`}
          >
            <ScanEye className="w-3.5 h-3.5" />
            OCR
          </button>

          <button
            type="button"
            onClick={handleToggleXxlOverlay}
            className={`px-3.5 py-1.5 rounded-full text-xs font-bold flex items-center gap-1 transition ${
              overlayStatus.running
                ? 'bg-rose-100 text-rose-700'
                : 'team-btn'
            }`}
          >
            <Power className="w-3.5 h-3.5" />
            {overlayStatus.running ? 'Quitar' : 'Activar'}
          </button>
        </div>
      </div>

      {/* Main White Card */}
      <div className="soft-card rounded-3xl p-4 space-y-3.5">
        {/* Pastel Score Banner */}
        <div className="p-4 rounded-2xl bg-amber-100/75 border border-amber-200/80 flex items-center justify-between gap-2">
          <div>
            <div className="text-[10px] uppercase tracking-wider text-amber-800/80 font-bold">
              Puntuación Exhibición
            </div>
            <div
              data-testid="showcase-points-output"
              className="text-2xl font-black text-zinc-900 font-mono whitespace-nowrap mt-0.5"
            >
              {scoreRangeText}{' '}
              <span className="text-xs font-bold text-amber-800">pts</span>
            </div>
            <div className="text-[11px] text-amber-900/75 mt-0.5 font-mono">
              Alt {score.heightPoints} · Peso {score.weightPoints} · IV {score.ivPoints} · +
              {score.xxlBonus}
            </div>
          </div>

          <button
            type="button"
            onClick={addToComparator}
            className="px-3.5 py-2 rounded-full bg-white text-zinc-900 shadow-xs font-bold text-xs flex items-center gap-1 shrink-0"
          >
            <Plus className="w-3.5 h-3.5" />
            Guardar
          </button>
        </div>

        {/* Mode Switch */}
        <div className="grid grid-cols-3 gap-1 p-1 rounded-full bg-zinc-100">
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
              className={`py-1.5 rounded-full text-xs font-bold transition ${
                mode === m ? 'bg-white text-zinc-900 shadow-xs' : 'text-zinc-500'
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
            className="w-full px-3.5 py-2.5 rounded-full bg-zinc-100 text-xs font-semibold text-zinc-800"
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
            <span className="text-[11px] font-bold text-zinc-400 shrink-0">Top:</span>
            {topSpecies.map((sp) => (
              <button
                key={sp.dexId}
                type="button"
                onClick={() => selectSpecies(sp.dexId)}
                className="shrink-0 px-3 py-1 rounded-full bg-zinc-100 text-xs font-semibold text-zinc-700"
              >
                {sp.name}
              </button>
            ))}
          </div>
        )}

        {/* Species Picker */}
        <div className="space-y-2">
          <div className="relative">
            <Search className="w-4 h-4 text-zinc-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={speciesSearch}
              onChange={(e) => setSpeciesSearch(e.target.value)}
              placeholder="Buscar Pokémon..."
              className="w-full pl-10 pr-4 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900 placeholder:text-zinc-400 focus:outline-none focus:ring-2 focus:ring-zinc-300"
            />
          </div>

          {searchResults.length > 0 && (
            <div className="flex flex-wrap gap-1.5">
              {searchResults.map((p) => (
                <button
                  key={p.id}
                  type="button"
                  onClick={() => selectSpecies(p.id)}
                  className="px-3 py-1 rounded-full bg-zinc-100 text-xs font-semibold text-zinc-800"
                >
                  #{formatDexNumber(p.id)} {p.name}
                </button>
              ))}
            </div>
          )}

          {formVariants.length > 0 && (
            <div className="space-y-1">
              <div className="text-[11px] font-bold text-zinc-500">
                Forma regional / tamaño base:
              </div>
              <div className="flex flex-wrap gap-1.5">
                <button
                  type="button"
                  onClick={() => setFormId('')}
                  className={`px-3 py-1 rounded-full text-xs font-semibold border transition ${
                    formId === ''
                      ? 'team-pill-active'
                      : 'bg-zinc-100 text-zinc-700 border-transparent'
                  }`}
                >
                  Forma normal
                </button>
                {formVariants.map((fv) => (
                  <button
                    key={fv.formId}
                    type="button"
                    onClick={() => setFormId(fv.formId)}
                    className={`px-3 py-1 rounded-full text-xs font-semibold border transition ${
                      formId === fv.formId
                        ? 'team-pill-active'
                        : 'bg-zinc-100 text-zinc-700 border-transparent'
                    }`}
                  >
                    {fv.label} ({fv.heightM}m / {fv.weightKg}kg)
                  </button>
                ))}
              </div>
            </div>
          )}

          {dexId != null && selectedSpecies && baseSize ? (
            <div className="flex items-center gap-3 p-2.5 rounded-2xl bg-zinc-50 border border-zinc-200/70">
              <img
                src={getPokemonSpriteUrl(dexId, false)}
                alt={selectedSpecies.name}
                loading="lazy"
                decoding="async"
                className="w-11 h-11 object-contain shrink-0"
              />
              <div className="min-w-0 flex-1">
                <div className="font-extrabold text-sm text-zinc-900">
                  #{formatDexNumber(dexId)} {selectedSpecies.name}
                </div>
                <div className="text-[11px] text-zinc-500">
                  Media: {baseSize.heightM} m · {baseSize.weightKg} kg · {score.sizeCategoryEstimate}
                </div>
              </div>
              <button
                type="button"
                onClick={() => {
                  setDexId(null);
                  setHeightInput('');
                  setWeightInput('');
                  setIsXxl(false);
                }}
                className="text-[11px] font-bold text-zinc-400 hover:text-zinc-700 px-2 py-1"
              >
                Limpiar
              </button>
            </div>
          ) : (
            <div className="p-3 rounded-2xl bg-zinc-50 border border-dashed border-zinc-300/70 text-center text-xs text-zinc-500">
              Busca y selecciona un Pokémon arriba o usa el flotante XXL con OCR
            </div>
          )}
        </div>

        {/* Dimensions */}
        <div className="grid grid-cols-2 gap-2.5">
          <div className="space-y-1">
            <label htmlFor="showcase-height" className="text-[11px] font-bold text-zinc-500 pl-2">
              Altura (m)
            </label>
            <input
              id="showcase-height"
              type="text"
              inputMode="decimal"
              value={heightInput}
              onChange={(e) => setHeightInput(e.target.value)}
              className="w-full px-3.5 py-2 rounded-2xl bg-zinc-100 text-sm font-mono font-bold text-zinc-900 focus:outline-none focus:ring-2 focus:ring-zinc-300"
            />
          </div>

          <div className="space-y-1">
            <label htmlFor="showcase-weight" className="text-[11px] font-bold text-zinc-500 pl-2">
              Peso (kg)
            </label>
            <input
              id="showcase-weight"
              type="text"
              inputMode="decimal"
              value={weightInput}
              onChange={(e) => setWeightInput(e.target.value)}
              className="w-full px-3.5 py-2 rounded-2xl bg-zinc-100 text-sm font-mono font-bold text-zinc-900 focus:outline-none focus:ring-2 focus:ring-zinc-300"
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
              <label className="text-[11px] font-bold text-zinc-500 pl-2">{label} IV</label>
              <input
                type="number"
                min={0}
                max={15}
                value={val}
                onChange={(e) => setter(Math.max(0, Math.min(15, Number(e.target.value) || 0)))}
                className="w-full px-3 py-2 rounded-2xl bg-zinc-100 text-xs font-mono font-bold text-zinc-900"
              />
            </div>
          ))}
        </div>

        <label className="flex items-center justify-between px-3.5 py-2.5 rounded-2xl bg-zinc-50 border border-zinc-200/70 text-xs cursor-pointer">
          <span className="font-bold text-zinc-700">Etiqueta XXL (+178 pts)</span>
          <input
            type="checkbox"
            checked={isXxl}
            onChange={(e) => setIsXxl(e.target.checked)}
            className="accent-zinc-900 w-4 h-4"
          />
        </label>
      </div>

      {/* Comparator */}
      {candidates.length > 0 && (
        <div className="soft-card rounded-3xl p-4 space-y-2">
          <div className="flex items-center justify-between">
            <span className="text-xs font-extrabold text-zinc-800">Comparador</span>
            <button
              type="button"
              onClick={() => setCandidates(() => [])}
              className="text-xs font-semibold text-zinc-400"
            >
              Limpiar
            </button>
          </div>
          <div className="space-y-1.5">
            {candidates.map((c, idx) => (
              <div
                key={c.id}
                className="px-3 py-2 rounded-2xl bg-zinc-50 border border-zinc-200/70 flex items-center justify-between gap-2 text-xs"
              >
                <div className="min-w-0">
                  <span className="text-zinc-400 font-bold mr-1.5">#{idx + 1}</span>
                  <span className="font-bold text-zinc-900">{c.name}</span>
                  <span className="text-[10px] text-zinc-500 ml-1.5 font-mono">
                    {c.heightM}m · {c.weightKg}kg
                  </span>
                </div>
                <div className="flex items-center gap-2 shrink-0">
                  <span className="font-mono font-black text-zinc-900">
                    {c.minPoints === c.maxPoints
                      ? `${c.maxPoints}`
                      : `${c.minPoints}–${c.maxPoints}`}
                  </span>
                  <button
                    type="button"
                    onClick={() => setCandidates((prev) => prev.filter((x) => x.id !== c.id))}
                    className="text-zinc-400 hover:text-rose-500"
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

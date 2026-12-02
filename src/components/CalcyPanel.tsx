import React, { useEffect, useMemo, useState } from 'react';
import {
  Copy,
  Check,
  Layers,
  ScanEye,
  Power,
  ChevronDown,
  ChevronUp,
} from 'lucide-react';
import {
  formatPokemonNickname,
  type IvDisplayStyle,
  type IvRenameRules,
} from '../engine/ivRenameEngine';
import {
  enableOverlayScreenScan,
  getOverlayStatus,
  startFloatingOverlay,
  stopFloatingOverlay,
  syncOverlayConfig,
  type OverlayStatus,
} from '../services/calcyOverlayService';
import { copyTextToClipboard } from '../services/storageService';
import { POKEDEX } from '../data/pokedex';
import { normalizeToken } from '../data/vivillon';
import type { TrainerTeam } from '../types/appTypes';

interface CalcyPanelProps {
  rules: IvRenameRules;
  team: TrainerTeam;
  onUpdateRules: (next: IvRenameRules) => void;
  onToast: (msg: string) => void;
}

export const CalcyPanel: React.FC<CalcyPanelProps> = ({
  rules,
  team,
  onUpdateRules,
  onToast,
}) => {
  const [speciesInput, setSpeciesInput] = useState('Garchomp');
  const [atk, setAtk] = useState(15);
  const [def, setDef] = useState(15);
  const [sta, setSta] = useState(15);
  const [level, setLevel] = useState(50);
  const [isShiny, setIsShiny] = useState(false);
  const [isShadow, setIsShadow] = useState(false);
  const [copied, setCopied] = useState(false);
  const [showFormat, setShowFormat] = useState(false);
  const [overlayStatus, setOverlayStatus] = useState<OverlayStatus>({
    running: false,
    hasOverlayPermission: false,
    hasScreenScanPermission: false,
  });

  useEffect(() => {
    void getOverlayStatus().then(setOverlayStatus);
  }, []);

  useEffect(() => {
    if (overlayStatus.running) {
      void syncOverlayConfig(rules, speciesInput, team);
    }
  }, [rules, speciesInput, team, overlayStatus.running]);

  const suggestions = useMemo(() => {
    const q = normalizeToken(speciesInput);
    if (!q || q.length < 2) return [];
    const exact = POKEDEX.some((p) => normalizeToken(p.name) === q);
    if (exact) return [];
    return POKEDEX.filter((p) => normalizeToken(p.name).includes(q)).slice(0, 5);
  }, [speciesInput]);

  const result = useMemo(
    () =>
      formatPokemonNickname({
        speciesName: speciesInput,
        atk,
        def,
        sta,
        level,
        isShiny,
        isShadow,
        rules,
      }),
    [speciesInput, atk, def, sta, level, isShiny, isShadow, rules]
  );

  const handleCopyNickname = async () => {
    await copyTextToClipboard(result.nickname);
    setCopied(true);
    onToast(`Copiado: ${result.nickname}`);
    setTimeout(() => setCopied(false), 1600);
  };

  const handleToggleOverlay = async () => {
    if (overlayStatus.running) {
      const res = await stopFloatingOverlay();
      onToast(res.message);
      setOverlayStatus((s) => ({ ...s, running: false }));
      return;
    }
    const res = await startFloatingOverlay(rules, speciesInput, team, { initialTab: 'iv' });
    onToast(res.message);
    const refreshed = await getOverlayStatus();
    setOverlayStatus({ ...refreshed, running: res.running });
  };

  const handleEnableScreenScan = async () => {
    const res = await enableOverlayScreenScan();
    onToast(res.message);
    const refreshed = await getOverlayStatus();
    setOverlayStatus(refreshed);
  };

  return (
    <div className="space-y-3">
      {/* Compact 1-row Floating Overlay Bar */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-3 flex items-center justify-between gap-2">
        <div className="flex items-center gap-2 min-w-0">
          <Layers className="w-4 h-4 text-slate-400 shrink-0" />
          <div className="min-w-0">
            <div className="text-xs font-semibold text-slate-100 flex items-center gap-1.5">
              Flotante IV
              <span
                className={`w-1.5 h-1.5 rounded-full ${
                  overlayStatus.running ? 'bg-emerald-400' : 'bg-slate-600'
                }`}
              />
            </div>
            <div className="text-[10px] text-slate-400 truncate">
              {overlayStatus.hasScreenScanPermission ? 'Escaneo activo' : 'Sobre Pokémon GO'}
            </div>
          </div>
        </div>

        <div className="flex items-center gap-1.5 shrink-0">
          <button
            type="button"
            onClick={handleEnableScreenScan}
            title="Activar escaneo automático de valoración"
            className={`px-2.5 py-1.5 rounded-xl text-[11px] font-semibold border flex items-center gap-1 transition ${
              overlayStatus.hasScreenScanPermission
                ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-300'
                : 'bg-slate-950 border-slate-800 text-slate-300'
            }`}
          >
            <ScanEye className="w-3.5 h-3.5" />
            Escaneo
          </button>

          <button
            type="button"
            onClick={handleToggleOverlay}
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

      {/* Main Clean IV Card */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl p-3.5 space-y-3.5">
        {/* Result Preview + Copy */}
        <div className="flex items-center justify-between gap-2 pb-3 border-b border-slate-800">
          <div className="min-w-0">
            <div className="text-[10px] text-slate-400 font-mono">
              {result.ivPercent}% · {atk}/{def}/{sta} · {Array.from(result.nickname).length}/
              {rules.maxLength}
            </div>
            <div
              data-testid="generated-nickname"
              className="text-2xl font-black text-white truncate mt-0.5"
            >
              {result.nickname}
            </div>
          </div>
          <button
            type="button"
            onClick={handleCopyNickname}
            className="shrink-0 px-3.5 py-2 rounded-xl bg-cyan-500 text-slate-950 font-bold text-xs flex items-center gap-1.5"
          >
            {copied ? <Check className="w-3.5 h-3.5" /> : <Copy className="w-3.5 h-3.5" />}
            {copied ? 'Copiado' : 'Copiar'}
          </button>
        </div>

        {/* Species Input */}
        <div className="space-y-1.5">
          <input
            id="iv-species"
            aria-label="Pokémon"
            type="text"
            value={speciesInput}
            onChange={(e) => setSpeciesInput(e.target.value)}
            placeholder="Nombre Pokémon (ej: Kyurem, Garchomp...)"
            className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-xs focus:outline-none focus:border-cyan-400"
          />
          {suggestions.length > 0 && (
            <div className="flex flex-wrap gap-1.5">
              {suggestions.map((p) => (
                <button
                  key={p.id}
                  type="button"
                  onClick={() => setSpeciesInput(p.name)}
                  className="px-2 py-0.5 rounded-lg bg-slate-800 text-xs text-slate-200"
                >
                  {p.name}
                </button>
              ))}
            </div>
          )}
        </div>

        {/* IV Sliders */}
        <div className="space-y-2">
          {(
            [
              ['Atq IV', atk, setAtk],
              ['Def IV', def, setDef],
              ['Est IV', sta, setSta],
            ] as const
          ).map(([label, val, setter]) => (
            <div key={label} className="flex items-center gap-3">
              <span className="text-xs font-medium text-slate-400 w-12">{label}</span>
              <input
                type="range"
                aria-label={label}
                min={0}
                max={15}
                value={val}
                onChange={(e) => setter(Number(e.target.value))}
                className="flex-1 accent-cyan-400"
              />
              <span className="font-mono text-xs font-bold text-slate-100 w-5 text-right">
                {val}
              </span>
            </div>
          ))}

          <div className="grid grid-cols-4 gap-1.5 pt-1">
            {[
              { label: '100%', a: 15, d: 15, s: 15 },
              { label: '98%', a: 15, d: 15, s: 14 },
              { label: '96%', a: 15, d: 14, s: 14 },
              { label: '0/15/15', a: 0, d: 15, s: 15 },
            ].map((p) => (
              <button
                key={p.label}
                type="button"
                onClick={() => {
                  setAtk(p.a);
                  setDef(p.d);
                  setSta(p.s);
                }}
                className="py-1 rounded-lg bg-slate-950 border border-slate-800 text-[11px] font-medium text-slate-300"
              >
                {p.label}
              </button>
            ))}
          </div>
        </div>

        {/* Level Ticks */}
        <div className="grid grid-cols-3 gap-1 p-1 rounded-xl bg-slate-950 border border-slate-800">
          {[
            { label: '< Nv. 40', val: 25 },
            { label: `Nv. 40+ ${rules.tickSymbol}`, val: 40 },
            { label: `Nv. 50 ${rules.tickSymbol}${rules.tickSymbol}`, val: 50 },
          ].map((opt) => {
            const active =
              (opt.val === 25 && level < rules.level40Threshold) ||
              (opt.val === 40 &&
                level >= rules.level40Threshold &&
                level < rules.level50Threshold) ||
              (opt.val === 50 && level >= rules.level50Threshold);
            return (
              <button
                key={opt.label}
                type="button"
                onClick={() => setLevel(opt.val)}
                className={`py-1.5 rounded-lg text-[11px] font-semibold transition ${
                  active ? 'bg-slate-800 text-white' : 'text-slate-400'
                }`}
              >
                {opt.label}
              </button>
            );
          })}
        </div>
      </div>

      {/* Collapsible Format Options */}
      <div className="bg-slate-900 border border-slate-800 rounded-2xl overflow-hidden">
        <button
          type="button"
          onClick={() => setShowFormat((v) => !v)}
          className="w-full px-3.5 py-2.5 flex items-center justify-between text-xs font-medium text-slate-300"
        >
          <span>Formato de renombrado</span>
          {showFormat ? (
            <ChevronUp className="w-4 h-4 text-slate-400" />
          ) : (
            <ChevronDown className="w-4 h-4 text-slate-400" />
          )}
        </button>

        {showFormat && (
          <div className="px-3.5 pb-3.5 space-y-2.5 border-t border-slate-800 pt-2.5">
            <div className="grid grid-cols-3 gap-1.5">
              {(
                [
                  ['superscript', '¹⁰⁰'],
                  ['plain', '100'],
                  ['circled', '⓯⓯⓯'],
                ] as [IvDisplayStyle, string][]
              ).map(([style, label]) => (
                <button
                  key={style}
                  type="button"
                  onClick={() => onUpdateRules({ ...rules, ivStyle: style })}
                  className={`py-1.5 rounded-xl text-xs font-semibold border ${
                    rules.ivStyle === style
                      ? 'bg-slate-800 border-cyan-400 text-white'
                      : 'bg-slate-950 border-slate-800 text-slate-400'
                  }`}
                >
                  {label}
                </button>
              ))}
            </div>

            <div className="grid grid-cols-2 gap-2 text-xs">
              <label className="flex items-center justify-between px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 cursor-pointer">
                <span className="text-slate-300">Shiny ({rules.shinySymbol})</span>
                <input
                  type="checkbox"
                  checked={rules.includeShinySymbol}
                  onChange={(e) => {
                    onUpdateRules({ ...rules, includeShinySymbol: e.target.checked });
                    if (e.target.checked) setIsShiny(true);
                  }}
                  className="accent-cyan-400"
                />
              </label>

              <label className="flex items-center justify-between px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 cursor-pointer">
                <span className="text-slate-300">Oscuro ({rules.shadowSymbol})</span>
                <input
                  type="checkbox"
                  checked={rules.includeShadowSymbol}
                  onChange={(e) => {
                    onUpdateRules({ ...rules, includeShadowSymbol: e.target.checked });
                    if (e.target.checked) setIsShadow(true);
                  }}
                  className="accent-cyan-400"
                />
              </label>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

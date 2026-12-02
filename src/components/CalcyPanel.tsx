import React, { useEffect, useMemo, useState } from 'react';
import {
  Gauge,
  Copy,
  Check,
  Layers,
  ScanEye,
  Power,
  Sliders,
  Sparkles,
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

  const ringColor =
    result.ivPercent === 100
      ? 'border-amber-400 text-amber-300'
      : result.ivPercent >= 90
      ? 'border-emerald-400 text-emerald-300'
      : 'border-cyan-400 text-cyan-200';

  return (
    <div className="space-y-4">
      {/* Floating Overlay Controller (PokeGenie style) */}
      <div className="bg-gradient-to-br from-slate-900 via-slate-900 to-indigo-950/60 border border-indigo-500/40 rounded-2xl p-4 space-y-3">
        <div className="flex items-start justify-between gap-2">
          <div>
            <h2 className="text-sm font-bold flex items-center gap-2 text-indigo-200">
              <Layers className="w-4 h-4 text-indigo-400" />
              Modo Flotante sobre Pokémon GO (estilo PokeGenie)
            </h2>
            <p className="text-xs text-slate-300 mt-0.5">
              Activa el botón flotante <strong>IV</strong> con el color de tu equipo para evaluar tus Pokémon dentro de Pokémon GO y copiar el nombre al instante (<code>Garchom¹⁰⁰✓✓</code> / <code>Kyurem¹⁰⁰✓✓</code>).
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
            onClick={handleToggleOverlay}
            className={`py-2.5 px-3 rounded-xl text-xs font-bold flex items-center justify-center gap-2 transition ${
              overlayStatus.running
                ? 'bg-rose-500/20 border border-rose-500/50 text-rose-200 hover:bg-rose-500/30'
                : 'bg-gradient-to-r from-indigo-500 to-cyan-500 text-white shadow-lg shadow-indigo-500/20'
            }`}
          >
            <Power className="w-4 h-4" />
            {overlayStatus.running
              ? 'Desactivar botón flotante'
              : 'Activar botón flotante IV'}
          </button>

          <button
            type="button"
            onClick={handleEnableScreenScan}
            className={`py-2.5 px-3 rounded-xl text-xs font-bold border flex items-center justify-center gap-2 transition ${
              overlayStatus.hasScreenScanPermission
                ? 'bg-emerald-500/15 border-emerald-500/40 text-emerald-200'
                : 'bg-slate-950 border-slate-700 text-slate-200 hover:border-cyan-400'
            }`}
          >
            <ScanEye className="w-4 h-4 text-cyan-400" />
            {overlayStatus.hasScreenScanPermission
              ? 'Escaneo de valoración activo'
              : 'Activar escaneo de valoración'}
          </button>
        </div>

        <p className="text-[11px] text-slate-400">
          Con el escaneo activo, abre la ficha o la <strong>Valoración</strong> en Pokémon GO y pulsa la burbuja flotante: leerá las barras IV (Atq / Def / Est) y también <strong>especie, altura, peso y etiqueta XXL</strong> para Exhibiciones.
        </p>
      </div>

      {/* Live PokeGenie-style IV Evaluator Card */}
      <div className="bg-slate-900/85 border border-slate-800 rounded-2xl p-4 space-y-4">
        <div className="flex items-center justify-between gap-3">
          <div className="flex items-center gap-3">
            <div
              className={`w-14 h-14 rounded-full border-4 flex flex-col items-center justify-center font-black shrink-0 ${ringColor}`}
            >
              <span className="text-sm leading-none">{result.ivPercent}%</span>
              <span className="text-[9px] opacity-80">{result.stars}</span>
            </div>
            <div>
              <h3 className="text-sm font-bold flex items-center gap-1.5">
                <Gauge className="w-4 h-4 text-cyan-400" />
                {result.ivPercent === 100 ? (
                  <span className="text-amber-300">¡¡¡IV perfecto!!!</span>
                ) : (
                  'Evaluador IV (PokeGenie)'
                )}
              </h3>
              <div className="flex gap-3 text-xs text-slate-300 mt-1 font-mono">
                <span>Atq {atk}/15</span>
                <span>Def {def}/15</span>
                <span>Est {sta}/15</span>
              </div>
            </div>
          </div>
        </div>

        {/* Result Preview + Copy */}
        <div className="p-3.5 rounded-2xl bg-slate-950 border border-cyan-500/40 flex items-center justify-between gap-3">
          <div className="min-w-0">
            <div className="text-[10px] text-slate-400 uppercase tracking-wider font-semibold">
              Nombre generado ({Array.from(result.nickname).length}/{rules.maxLength} caracteres)
            </div>
            <div
              data-testid="generated-nickname"
              className="text-xl font-black tracking-wide text-cyan-200 truncate mt-0.5"
            >
              {result.nickname}
            </div>
            {result.wasTruncated && (
              <div className="text-[10px] text-amber-300">
                Acortado al límite de {rules.maxLength} caracteres de Pokémon GO
              </div>
            )}
          </div>
          <button
            type="button"
            onClick={handleCopyNickname}
            className="shrink-0 px-4 py-2.5 rounded-xl bg-cyan-500 hover:bg-cyan-400 text-slate-950 font-bold text-xs flex items-center gap-1.5"
          >
            {copied ? <Check className="w-4 h-4" /> : <Copy className="w-4 h-4" />}
            {copied ? 'Copiado' : 'Copiar'}
          </button>
        </div>

        {/* Species Input + Autocomplete */}
        <div className="space-y-1.5">
          <label htmlFor="iv-species" className="text-xs font-semibold text-slate-300">
            Pokémon
          </label>
          <input
            id="iv-species"
            type="text"
            value={speciesInput}
            onChange={(e) => setSpeciesInput(e.target.value)}
            placeholder="Ej: Kyurem, Garchomp, Rayquaza..."
            className="w-full px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-sm focus:outline-none focus:border-cyan-400"
          />
          {suggestions.length > 0 && (
            <div className="flex flex-wrap gap-1.5 pt-0.5">
              {suggestions.map((p) => (
                <button
                  key={p.id}
                  type="button"
                  onClick={() => setSpeciesInput(p.name)}
                  className="px-2.5 py-1 rounded-lg bg-slate-800 hover:bg-slate-700 text-xs text-cyan-200"
                >
                  {p.name}
                </button>
              ))}
            </div>
          )}
        </div>

        {/* IV Sliders (Atq IV / Def IV / Est IV) */}
        <div className="space-y-2.5">
          {([
            ['Atq IV', atk, setAtk, 'accent-rose-500'],
            ['Def IV', def, setDef, 'accent-amber-400'],
            ['Est IV', sta, setSta, 'accent-emerald-400'],
          ] as const).map(([label, val, setter, accent]) => (
            <div key={label} className="space-y-1">
              <div className="flex items-center justify-between text-xs">
                <span className="font-semibold text-slate-300">{label}</span>
                <span className="font-mono font-bold text-white">{val} / 15</span>
              </div>
              <input
                type="range"
                aria-label={label}
                min={0}
                max={15}
                value={val}
                onChange={(e) => setter(Number(e.target.value))}
                className={`w-full ${accent}`}
              />
            </div>
          ))}

          <div className="flex gap-1.5 pt-1">
            {[
              { label: '100%', a: 15, d: 15, s: 15 },
              { label: '98%', a: 15, d: 15, s: 14 },
              { label: '96%', a: 15, d: 14, s: 14 },
              { label: 'PvP 0/15/15', a: 0, d: 15, s: 15 },
            ].map((p) => (
              <button
                key={p.label}
                type="button"
                onClick={() => {
                  setAtk(p.a);
                  setDef(p.d);
                  setSta(p.s);
                }}
                className="flex-1 py-1.5 px-1.5 rounded-lg bg-slate-950 border border-slate-800 hover:border-cyan-400 text-[10px] font-semibold text-slate-300"
              >
                {p.label}
              </button>
            ))}
          </div>
        </div>

        {/* Level Selector -> Ticks Hierarchy */}
        <div className="space-y-1.5">
          <div className="flex items-center justify-between text-xs">
            <span className="font-semibold text-slate-300">Nivel del Pokémon (jerarquía de ticks)</span>
            <span className="font-mono font-bold text-cyan-300">
              Nivel {level}.0 → {result.ticks || 'Sin tick'}
            </span>
          </div>
          <div className="grid grid-cols-3 gap-2">
            {[
              { label: '< Nv. 40 (sin tick)', val: 25 },
              { label: `Nv. 40+ (${rules.tickSymbol})`, val: 40 },
              { label: `Nv. 50 (${rules.tickSymbol}${rules.tickSymbol})`, val: 50 },
            ].map((opt) => (
              <button
                key={opt.label}
                type="button"
                onClick={() => setLevel(opt.val)}
                className={`py-2 px-2 rounded-xl text-xs font-bold border transition ${
                  (opt.val === 25 && level < rules.level40Threshold) ||
                  (opt.val === 40 && level >= rules.level40Threshold && level < rules.level50Threshold) ||
                  (opt.val === 50 && level >= rules.level50Threshold)
                    ? 'bg-cyan-500/20 border-cyan-400 text-cyan-200'
                    : 'bg-slate-950 border-slate-800 text-slate-400'
                }`}
              >
                {opt.label}
              </button>
            ))}
          </div>
        </div>
      </div>

      {/* Hierarchy Customization */}
      <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-4 space-y-3">
        <h3 className="text-sm font-bold flex items-center gap-2">
          <Sliders className="w-4 h-4 text-purple-400" />
          Tu jerarquía de renombrado
        </h3>

        <div className="grid grid-cols-3 gap-1.5">
          {([
            ['superscript', 'Superíndice (¹⁰⁰)'],
            ['plain', 'Normal (100)'],
            ['circled', 'Círculos (⓯⓯⓯)'],
          ] as [IvDisplayStyle, string][]).map(([style, label]) => (
            <button
              key={style}
              type="button"
              onClick={() => onUpdateRules({ ...rules, ivStyle: style })}
              className={`py-2 px-2 rounded-xl text-[11px] font-bold border ${
                rules.ivStyle === style
                  ? 'bg-purple-500/20 border-purple-400 text-purple-200'
                  : 'bg-slate-950 border-slate-800 text-slate-400'
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        <div className="grid grid-cols-2 gap-2 text-xs">
          <label className="flex items-center justify-between p-2.5 rounded-xl bg-slate-950 border border-slate-800 cursor-pointer">
            <span className="flex items-center gap-1.5">
              <Sparkles className="w-3.5 h-3.5 text-amber-400" />
              Prefijo Shiny ({rules.shinySymbol})
            </span>
            <input
              type="checkbox"
              checked={rules.includeShinySymbol}
              onChange={(e) => {
                onUpdateRules({ ...rules, includeShinySymbol: e.target.checked });
                if (e.target.checked) setIsShiny(true);
              }}
              className="accent-amber-400"
            />
          </label>

          <label className="flex items-center justify-between p-2.5 rounded-xl bg-slate-950 border border-slate-800 cursor-pointer">
            <span>Prefijo Oscuro ({rules.shadowSymbol})</span>
            <input
              type="checkbox"
              checked={rules.includeShadowSymbol}
              onChange={(e) => {
                onUpdateRules({ ...rules, includeShadowSymbol: e.target.checked });
                if (e.target.checked) setIsShadow(true);
              }}
              className="accent-purple-400"
            />
          </label>
        </div>

        <div className="p-2.5 rounded-xl bg-slate-950/70 border border-slate-800 text-[11px] text-slate-300 space-y-1">
          <div className="font-semibold text-slate-200">Ejemplos con tu jerarquía actual:</div>
          <div className="flex flex-wrap gap-2 font-mono text-cyan-300">
            <span>
              {formatPokemonNickname({ speciesName: 'Kyurem', atk: 15, def: 15, sta: 15, level: 25, rules }).nickname}
            </span>
            <span>·</span>
            <span>
              {formatPokemonNickname({ speciesName: 'Kyurem', atk: 15, def: 15, sta: 15, level: 40, rules }).nickname}
            </span>
            <span>·</span>
            <span>
              {formatPokemonNickname({ speciesName: 'Kyurem', atk: 15, def: 15, sta: 15, level: 50, rules }).nickname}
            </span>
            <span>·</span>
            <span>
              {formatPokemonNickname({ speciesName: 'Garchomp', atk: 15, def: 15, sta: 15, level: 50, rules }).nickname}
            </span>
          </div>
        </div>
      </div>
    </div>
  );
};

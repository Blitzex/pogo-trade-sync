import React, { useEffect, useMemo, useState } from 'react';
import {
  Copy,
  Check,
  Layers,
  Power,
  ChevronDown,
  ChevronUp,
  ImageUp,
} from 'lucide-react';
import {
  formatPokemonNickname,
  type IvDisplayStyle,
  type IvRenameRules,
} from '../engine/ivRenameEngine';
import {
  getOverlayStatus,
  syncOverlayConfig,
  toggleFloatingOverlayUnified,
  type OverlayStatus,
} from '../services/floatingOverlayService';
import { copyTextToClipboard } from '../services/storageService';
import { isIOSPlatform } from '../services/updaterService';
import { analyzeAppraisalScreenshotFile } from '../engine/screenshotScannerEngine';
import { recordWebScreenshotTelemetry } from '../services/telemetryService';
import { POKEDEX } from '../data/pokedex';
import { normalizeToken } from '../data/vivillon';
import { tr } from '../i18n/useI18n';
import { useI18n } from '../i18n/useI18n';
import type { AppLanguage, TrainerTeam } from '../types/appTypes';

function translateOverlayToast(msg: string, lang: AppLanguage): string {
  if (lang === 'es' || !msg) return msg;
  const mapMode = (mode: string) =>
    lang === 'ja'
      ? mode
          .replace(/XXL \(Exhibiciones\)/g, 'XXL（おひろめ）')
          .replace(/Captura β/g, '捕獲 β')
      : mode
          .replace(/XXL \(Exhibiciones\)/g, 'XXL (Showcases)')
          .replace(/Captura β/g, 'Catch β');
  if (msg === 'El botón flotante sobre Pokémon GO funciona en el móvil Android (APK).') {
    return tr(msg, 'The floating overlay over Pokémon GO works on Android devices (APK).', lang);
  }
  if (
    msg ===
    'Activa "Mostrar sobre otras aplicaciones" para TradeSync PG y vuelve a pulsar Activar.'
  ) {
    return tr(msg, 'Enable "Display over other apps" for TradeSync PG and tap Enable again.', lang);
  }
  if (msg === 'No se pudo iniciar el botón flotante.') {
    return tr(msg, 'Could not start the floating overlay.', lang);
  }
  if (msg === 'Botón flotante desactivado.') {
    return tr(msg, 'Floating overlay disabled.', lang);
  }
  if (msg === 'Error al detener el botón flotante.') {
    return tr(msg, 'Error stopping the floating overlay.', lang);
  }
  if (msg === 'El escaneo en pantalla (IV + altura/peso XXL) funciona en la app Android.') {
    return tr(msg, 'On-screen scanning (IV + XXL height/weight) works in the Android app.', lang);
  }
  if (msg === 'Escaneo automático (IV + XXL + Captura β) activado.') {
    return tr(msg, 'Automatic scan (IV + XXL + Catch β) enabled.', lang);
  }
  if (msg === 'Permiso de captura cancelado; el modo manual flotante sigue activo.') {
    return tr(msg, 'Screen capture permission canceled; manual floating mode remains active.', lang);
  }
  if (msg === 'No se pudo activar el escaneo de pantalla.') {
    return tr(msg, 'Could not enable screen scanning.', lang);
  }
  const activeFloating = msg.match(
    /^Botón flotante (.+) activo\. Abre Pokémon GO y tócalo sobre cualquier Pokémon\.$/
  );
  if (activeFloating) {
    return lang === 'ja'
      ? `フローティングボタン（${mapMode(activeFloating[1])}）が有効です。Pokémon GOを開いてポケモンの画面でタップしてください。`
      : `Floating overlay (${mapMode(activeFloating[1])}) active. Open Pokémon GO and tap it over any Pokémon.`;
  }
  const activeScanner = msg.match(/^Escáner (.+) activo sobre Pokémon GO\.$/);
  if (activeScanner) {
    return lang === 'ja'
      ? `${mapMode(activeScanner[1])}スキャナーがPokémon GO上で有効です。`
      : `${mapMode(activeScanner[1])} scanner active over Pokémon GO.`;
  }
  return msg;
}

interface IvScannerPanelProps {
  rules: IvRenameRules;
  team: TrainerTeam;
  onUpdateRules: (next: IvRenameRules) => void;
  onToast: (msg: string) => void;
}

export const IvScannerPanel: React.FC<IvScannerPanelProps> = ({
  rules,
  team,
  onUpdateRules,
  onToast,
}) => {
  const { lang, t } = useI18n();
  const [speciesInput, setSpeciesInput] = useState('');
  const [atk, setAtk] = useState(0);
  const [def, setDef] = useState(0);
  const [sta, setSta] = useState(0);
  const [level, setLevel] = useState(25);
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
    const ref = recentShotRef.current;
    if (ref && !ref.loggedFill && Date.now() - ref.scannedAt <= 5 * 60 * 1000) {
      ref.loggedFill = true;
      recordWebScreenshotTelemetry({
        mode: 'iv',
        ok: true,
        lang,
        species: speciesInput.trim(),
        iv: `${atk}/${def}/${sta}`,
        imgSize: ref.imgSize || undefined,
        filledAfterScan: true,
        res: result.nickname,
        errOcr: `lv=${level ?? 'none'} shiny=${isShiny ? 1 : 0} shadow=${isShadow ? 1 : 0}`,
      });
    }
    setCopied(true);
    onToast(t(`Copiado: ${result.nickname}`, `Copied: ${result.nickname}`));
    setTimeout(() => setCopied(false), 1600);
  };

  const [scanningShot, setScanningShot] = useState(false);
  const recentShotRef = React.useRef<{ scannedAt: number; imgSize: string; loggedFill: boolean } | null>(null);

  const handleScanIosScreenshot = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    e.target.value = '';
    if (!file) return;
    setScanningShot(true);
    try {
      const scan = await analyzeAppraisalScreenshotFile(file);
      const imgSize = scan.width > 0 && scan.height > 0 ? `${scan.width}x${scan.height}` : undefined;
      const ivStr = scan.found ? `${scan.atk}/${scan.def}/${scan.sta}` : undefined;
      recordWebScreenshotTelemetry({
        mode: 'iv',
        ok: scan.found,
        lang,
        species: speciesInput.trim(),
        iv: ivStr,
        imgSize,
        res: scan.found ? `IV ${ivStr} (${scan.percent}%)` : 'bars_not_found',
        errOcr: scan.diagnosticSummary,
      });
      if (scan.found) {
        recentShotRef.current = { scannedAt: Date.now(), imgSize: imgSize ?? '', loggedFill: false };
        setAtk(scan.atk);
        setDef(scan.def);
        setSta(scan.sta);
        onToast(
          t(
            `Captura leída: IV ${scan.atk}/${scan.def}/${scan.sta} (${scan.percent}%)`,
            `Screenshot scanned: IV ${scan.atk}/${scan.def}/${scan.sta} (${scan.percent}%)`
          )
        );
      } else {
        onToast(
          t(
            'No se detectaron las 3 barras de valoración en la captura. Ábrela con el líder visible.',
            'Could not detect the 3 appraisal bars in the screenshot. Open it with the Team Leader visible.'
          )
        );
      }
    } catch {
      onToast(
        t('No se pudo analizar la imagen seleccionada.', 'Could not analyze the selected image.')
      );
    } finally {
      setScanningShot(false);
    }
  };

  const handleToggleOverlay = async () => {
    const { status, message } = await toggleFloatingOverlayUnified(
      overlayStatus.running,
      rules,
      speciesInput,
      team,
      { initialTab: 'iv' }
    );
    onToast(translateOverlayToast(message, lang));
    setOverlayStatus(status);
  };

  return (
    <div className="space-y-3.5">
      {/* Floating Overlay Unified Bar (Android only; interactive screenshot IV scanner on iPhone/iOS) */}
      {isIOSPlatform() ? (
        <div className="soft-card rounded-3xl p-3.5 space-y-2.5">
          <div className="flex items-start gap-2.5">
            <div className="w-9 h-9 rounded-2xl bg-amber-100 text-amber-700 flex items-center justify-center shrink-0">
              <ImageUp className="w-4 h-4" />
            </div>
            <div className="min-w-0 flex-1 text-xs space-y-0.5">
              <div className="font-extrabold text-zinc-900">
                {t('Escáner por captura (iPhone)', 'Screenshot Scanner (iPhone)')}
              </div>
              <div className="text-[11px] text-zinc-500 leading-snug">
                {t(
                  'Importa una captura de valoración de Pokémon GO para leer las 3 barras de IV al instante (100% local en tu iPhone).',
                  'Import a Pokémon GO appraisal screenshot to read all 3 IV bars instantly (100% on-device on your iPhone).'
                )}
              </div>
            </div>
          </div>
          <label className="w-full py-2 px-3 rounded-2xl team-btn text-xs font-extrabold flex items-center justify-center gap-1.5 cursor-pointer">
            <ImageUp className="w-4 h-4" />
            {scanningShot
              ? t('Analizando captura...', 'Analyzing screenshot...')
              : t('Importar captura de valoración', 'Import appraisal screenshot')}
            <input
              type="file"
              accept="image/*"
              onChange={(e) => void handleScanIosScreenshot(e)}
              className="hidden"
              disabled={scanningShot}
            />
          </label>
        </div>
      ) : (
      <div className="soft-card rounded-3xl p-3.5 flex items-center justify-between gap-2">
        <div className="flex items-center gap-2.5 min-w-0">
          <div className="w-9 h-9 rounded-2xl bg-sky-100 text-sky-700 flex items-center justify-center shrink-0">
            <Layers className="w-4 h-4" />
          </div>
          <div className="min-w-0">
            <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
              {t('Escáner flotante IV', 'Floating IV Scanner')}
              <span
                className={`w-2 h-2 rounded-full ${
                  overlayStatus.running ? 'bg-emerald-500' : 'bg-zinc-300'
                }`}
              />
            </div>
            <div className="text-[11px] text-zinc-500 truncate">
              {overlayStatus.running
                ? overlayStatus.hasScreenScanPermission
                  ? t('Escaneo activo sobre Pokémon GO', 'Live scan active over Pokémon GO')
                  : t('Flotante activo (modo manual)', 'Overlay active (manual mode)')
                : t('Activa burbuja + lectura en 1 toque', 'Enable bubble + 1-tap scan')}
            </div>
          </div>
        </div>

        <div className="flex items-center shrink-0">
          <button
            type="button"
            onClick={handleToggleOverlay}
            data-testid="iv-overlay-toggle"
            className={`px-4 py-1.5 rounded-full text-xs font-bold flex items-center gap-1.5 transition ${
              overlayStatus.running ? 'bg-rose-100 text-rose-700' : 'team-btn'
            }`}
          >
            <Power className="w-3.5 h-3.5" />
            {overlayStatus.running ? t('Quitar', 'Stop') : t('Activar', 'Enable')}
          </button>
        </div>
      </div>
      )}

      {/* Main White Card */}
      <div className="soft-card rounded-3xl p-4 space-y-3.5">
        {/* Pastel Nickname Preview */}
        <div className="p-4 rounded-2xl team-pill-active border flex items-center justify-between gap-2">
          <div className="min-w-0">
            <div className="text-[11px] font-mono opacity-80">
              {speciesInput.trim()
                ? `${result.ivPercent}% · ${atk}/${def}/${sta} · ${Array.from(result.nickname).length}/${rules.maxLength}`
                : t('Sin Pokémon seleccionado', 'No Pokémon selected')}
            </div>
            <div
              data-testid="generated-nickname"
              className="text-2xl font-black text-zinc-900 truncate mt-0.5"
            >
              {speciesInput.trim() ? result.nickname : '—'}
            </div>
          </div>
          <button
            type="button"
            disabled={!speciesInput.trim()}
            onClick={handleCopyNickname}
            className="shrink-0 px-4 py-2 rounded-full bg-white text-zinc-900 shadow-xs font-bold text-xs flex items-center gap-1.5 disabled:opacity-40"
          >
            {copied ? <Check className="w-3.5 h-3.5" /> : <Copy className="w-3.5 h-3.5" />}
            {copied ? t('Copiado', 'Copied') : t('Copiar', 'Copy')}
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
            placeholder={t(
              'Nombre Pokémon (ej: Litwick, Venusaur...)',
              'Pokémon name (e.g. Litwick, Venusaur...)'
            )}
            className="w-full px-4 py-2.5 rounded-full bg-zinc-100 text-xs font-semibold text-zinc-900 placeholder:text-zinc-400 focus:outline-none focus:ring-2 focus:ring-zinc-300"
          />
          {suggestions.length > 0 && (
            <div className="flex flex-wrap gap-1.5">
              {suggestions.map((p) => (
                <button
                  key={p.id}
                  type="button"
                  onClick={() => setSpeciesInput(p.name)}
                  className="px-3 py-1 rounded-full bg-zinc-100 text-xs font-semibold text-zinc-800"
                >
                  {p.name}
                </button>
              ))}
            </div>
          )}
        </div>

        {/* IV Sliders */}
        <div className="space-y-2.5">
          {(
            [
              ['atk', t('Atq IV', 'Atk IV'), atk, setAtk],
              ['def', t('Def IV', 'Def IV'), def, setDef],
              ['sta', t('Est IV', 'HP IV'), sta, setSta],
            ] as const
          ).map(([key, label, val, setter]) => (
            <div key={key} className="flex items-center gap-3">
              <span className="text-xs font-bold text-zinc-500 w-12">{label}</span>
              <input
                type="range"
                aria-label={label}
                min={0}
                max={15}
                value={val}
                onChange={(e) => setter(Number(e.target.value))}
                className="flex-1 accent-zinc-900"
              />
              <span className="font-mono text-xs font-extrabold text-zinc-900 w-5 text-right">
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
                className="py-1.5 rounded-full bg-zinc-100 text-[11px] font-bold text-zinc-700"
              >
                {p.label}
              </button>
            ))}
          </div>
        </div>

        {/* Level Ticks */}
        <div className="grid grid-cols-3 gap-1 p-1 rounded-full bg-zinc-100">
          {[
            { label: t('< Nv. 40', '< Lv. 40'), val: 25 },
            { label: t(`Nv. 40+ ${rules.tickSymbol}`, `Lv. 40+ ${rules.tickSymbol}`), val: 40 },
            {
              label: t(
                `Nv. 50 ${rules.tickSymbol}${rules.tickSymbol}`,
                `Lv. 50 ${rules.tickSymbol}${rules.tickSymbol}`
              ),
              val: 50,
            },
          ].map((opt) => {
            const active =
              (opt.val === 25 && level < rules.level40Threshold) ||
              (opt.val === 40 &&
                level >= rules.level40Threshold &&
                level < rules.level50Threshold) ||
              (opt.val === 50 && level >= rules.level50Threshold);
            return (
              <button
                key={opt.val}
                type="button"
                onClick={() => setLevel(opt.val)}
                className={`py-1.5 rounded-full text-xs font-bold transition ${
                  active ? 'bg-white text-zinc-900 shadow-xs' : 'text-zinc-500'
                }`}
              >
                {opt.label}
              </button>
            );
          })}
        </div>
      </div>

      {/* Collapsible Format Options */}
      <div className="soft-card rounded-3xl overflow-hidden">
        <button
          type="button"
          onClick={() => setShowFormat((v) => !v)}
          className="w-full px-4 py-3 flex items-center justify-between text-xs font-bold text-zinc-700"
        >
          <span>{t('Formato de renombrado', 'Nickname format')}</span>
          {showFormat ? (
            <ChevronUp className="w-4 h-4 text-zinc-400" />
          ) : (
            <ChevronDown className="w-4 h-4 text-zinc-400" />
          )}
        </button>

        {showFormat && (
          <div className="px-4 pb-4 space-y-2.5 border-t border-zinc-100 pt-3">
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
                  className={`py-2 rounded-full text-xs font-bold border ${
                    rules.ivStyle === style
                      ? 'team-pill-active'
                      : 'bg-zinc-50 border-zinc-200 text-zinc-600'
                  }`}
                >
                  {label}
                </button>
              ))}
            </div>

            <div className="grid grid-cols-2 gap-2 text-xs">
              <label className="flex items-center justify-between px-3.5 py-2 rounded-2xl bg-zinc-50 border border-zinc-200/70 cursor-pointer">
                <span className="font-semibold text-zinc-700">Shiny ({rules.shinySymbol})</span>
                <input
                  type="checkbox"
                  checked={rules.includeShinySymbol}
                  onChange={(e) => {
                    onUpdateRules({ ...rules, includeShinySymbol: e.target.checked });
                    if (e.target.checked) setIsShiny(true);
                  }}
                  className="accent-zinc-900"
                />
              </label>

              <label className="flex items-center justify-between px-3.5 py-2 rounded-2xl bg-zinc-50 border border-zinc-200/70 cursor-pointer">
                <span className="font-semibold text-zinc-700">
                  {t('Oscuro', 'Shadow')} ({rules.shadowSymbol})
                </span>
                <input
                  type="checkbox"
                  checked={rules.includeShadowSymbol}
                  onChange={(e) => {
                    onUpdateRules({ ...rules, includeShadowSymbol: e.target.checked });
                    if (e.target.checked) setIsShadow(true);
                  }}
                  className="accent-zinc-900"
                />
              </label>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

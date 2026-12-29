import React, { useEffect, useMemo, useState } from 'react';
import { Search, Plus, Trash2, Layers, Power, Copy, Trophy, AlertTriangle, ImageUp } from 'lucide-react';
import {
  POKEDEX,
  POKEDEX_BY_ID,
  formatDexNumber,
  getLocalizedSpeciesName,
  getPokemonSpriteUrl,
} from '../data/pokedex';
import { getSpeciesFormTagSpriteUrl } from '../data/pokemonForms';
import { type PokemonTypeId } from '../data/showcaseSizes';
import { getFormVariantsForDex } from '../data/pokemonCombatStats';
import { normalizeToken } from '../data/vivillon';
import { DEFAULT_IV_RENAME_RULES, type IvRenameRules } from '../engine/ivRenameEngine';
import {
  POKEMON_TYPES_ES,
  calculateShowcaseScore,
  formatShowcaseCopyLabel,
  getEffectiveSpeciesSize,
  getTopShowcaseSpecies,
  inferShowcaseFormByMeasurements,
  isWideShowcaseRange,
  type ShowcaseMode,
} from '../engine/showcaseEngine';
import {
  evaluateAgainstTop5,
  getTop5ForSpecies,
  upsertTop5Candidate,
} from '../engine/showcaseTop5Engine';
import {
  translateCombatFormLabel,
  translatePokemonTypeName,
} from '../i18n/dynamicTranslator';
import { tr, useI18n } from '../i18n/useI18n';
import { copyTextToClipboard } from '../services/storageService';
import { isIOSPlatform } from '../services/updaterService';
import { analyzeAppraisalScreenshotFile } from '../engine/screenshotScannerEngine';
import { recordWebScreenshotTelemetry } from '../services/telemetryService';
import {
  getOverlayStatus,
  syncOverlayConfig,
  toggleFloatingOverlayUnified,
  type OverlayStatus,
} from '../services/floatingOverlayService';
import type { AppLanguage, SavedShowcaseCandidate, TrainerTeam } from '../types/appTypes';

function translateShowcaseOverlayToast(msg: string, lang: AppLanguage): string {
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

function localizeShowcaseFormName(
  label: string,
  lang: AppLanguage,
  dexId?: number
): string {
  const sp = dexId != null ? POKEDEX_BY_ID.get(dexId) : undefined;
  return translateCombatFormLabel(
    label,
    lang,
    sp?.name,
    sp ? getLocalizedSpeciesName(sp, lang) : undefined
  );
}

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
  const { lang, t, strings } = useI18n();
  const [uiMode, setUiMode] = useState<'type' | 'buddy'>('type');
  const [typeFilter, setTypeFilter] = useState<PokemonTypeId>('dragon');
  const mode: ShowcaseMode = uiMode === 'buddy' ? 'buddy' : 'species';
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
  const [manualFormOverride, setManualFormOverride] = useState(false);

  // Auto-detect size/form for Pumpkaboo, Gourgeist, Lycanroc Midnight, etc. from height/weight
  useEffect(() => {
    if (dexId == null || manualFormOverride || (parsedHeight <= 0 && parsedWeight <= 0)) return;
    const inferred = inferShowcaseFormByMeasurements(dexId, parsedHeight, parsedWeight);
    if (inferred && inferred !== formId) {
      setFormId(inferred);
    }
  }, [dexId, parsedHeight, parsedWeight, manualFormOverride, formId]);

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

  const [scanningShot, setScanningShot] = useState(false);
  const recentShotRef = React.useRef<{ scannedAt: number; imgSize: string; iv: string; loggedFill: boolean } | null>(null);

  const handleScanIosXxlScreenshot = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    e.target.value = '';
    if (!file) return;
    setScanningShot(true);
    try {
      const scan = await analyzeAppraisalScreenshotFile(file);
      const imgSize = scan.width > 0 && scan.height > 0 ? `${scan.width}x${scan.height}` : undefined;
      const ivStr = scan.found ? `${scan.atk}/${scan.def}/${scan.sta}` : undefined;
      recordWebScreenshotTelemetry({
        mode: 'xxl',
        ok: scan.found,
        lang,
        dexId: dexId ?? 0,
        species: selectedSpecies?.name ?? '',
        formId: formId || undefined,
        iv: ivStr,
        h: parsedHeight > 0 ? parsedHeight : undefined,
        w: parsedWeight > 0 ? parsedWeight : undefined,
        xxl: isXxl,
        imgSize,
        res: scan.found ? `IV ${ivStr} (${scan.percent}%)` : 'bars_not_found',
        errOcr: scan.diagnosticSummary,
      });
      if (scan.found) {
        recentShotRef.current = {
          scannedAt: Date.now(),
          imgSize: imgSize ?? '',
          iv: ivStr ?? '',
          loggedFill: false,
        };
        setAtk(scan.atk);
        setDef(scan.def);
        setSta(scan.sta);
        onToast?.(
          t(
            `IVs leídos de captura: ${scan.atk}/${scan.def}/${scan.sta} (${scan.percent}%)`,
            `IVs scanned from screenshot: ${scan.atk}/${scan.def}/${scan.sta} (${scan.percent}%)`
          )
        );
      } else {
        onToast?.(
          t(
            'No se detectaron las barras de valoración en esa captura.',
            'Could not detect appraisal bars in that screenshot.'
          )
        );
      }
    } catch {
      onToast?.(t('No se pudo analizar la captura.', 'Could not analyze the screenshot.'));
    } finally {
      setScanningShot(false);
    }
  };

  const logFilledPostScreenshotIfRecent = (actionLabel: string) => {
    const ref = recentShotRef.current;
    if (!ref || ref.loggedFill || Date.now() - ref.scannedAt > 5 * 60 * 1000) return;
    if (dexId == null || (parsedHeight <= 0 && parsedWeight <= 0)) return;
    ref.loggedFill = true;
    const activeFormVariant = formId
      ? formVariants.find((v) => v.formId === formId)
      : undefined;
    const activeFormLabel = activeFormVariant?.label || selectedSpecies?.name || '';
    recordWebScreenshotTelemetry({
      mode: 'xxl',
      ok: true,
      lang,
      dexId,
      species: activeFormLabel,
      formId: formId || undefined,
      iv: `${atk}/${def}/${sta}`,
      h: parsedHeight > 0 ? parsedHeight : undefined,
      w: parsedWeight > 0 ? parsedWeight : undefined,
      xxl: isXxl,
      imgSize: ref.imgSize || undefined,
      filledAfterScan: true,
      res: `${score.minPoints}-${score.maxPoints} pts (${actionLabel})`,
      errOcr: `mode=${uiMode} type=${typeFilter} form=${formId || 'base'}`,
    });
  };

  const handleToggleXxlOverlay = async () => {
    const { status, message } = await toggleFloatingOverlayUnified(
      overlayStatus.running,
      rules,
      selectedSpecies?.name ?? '',
      team,
      {
        initialTab: 'xxl',
        defaultHeightM: parsedHeight > 0 ? parsedHeight : undefined,
        defaultWeightKg: parsedWeight > 0 ? parsedWeight : undefined,
        defaultIsXxl: isXxl,
      }
    );
    onToast?.(translateShowcaseOverlayToast(message, lang));
    setOverlayStatus(status);
  };

  const searchResults = useMemo(() => {
    const q = normalizeToken(speciesSearch);
    if (!q) return [];
    return POKEDEX.filter(
      (p) =>
        normalizeToken(p.name).includes(q) ||
        getLocalizedSpeciesName(p, 'ja').includes(speciesSearch.trim()) ||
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
    });
  }, [dexId, formId, parsedHeight, parsedWeight, atk, def, sta, isXxl, mode]);

  const topSpecies = useMemo(() => {
    if (uiMode === 'type') return getTopShowcaseSpecies(typeFilter, 5);
    return getTopShowcaseSpecies(undefined, 5);
  }, [uiMode, typeFilter]);

  const selectSpecies = (newDex: number) => {
    setDexId(newDex);
    setFormId('');
    setManualFormOverride(false);
    setSpeciesSearch('');
    setHeightInput('');
    setWeightInput('');
    setIsXxl(false);
  };

  const speciesTop5 = useMemo(
    () => (dexId != null ? getTop5ForSpecies(candidates, dexId) : []),
    [candidates, dexId]
  );

  const top5Eval = useMemo(
    () =>
      dexId != null && score.exactPoints > 0
        ? evaluateAgainstTop5(candidates, dexId, score.exactPoints)
        : null,
    [candidates, dexId, score.exactPoints]
  );

  const wideRange = isWideShowcaseRange(score);
  const copyLabel = formatShowcaseCopyLabel(score);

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
    setCandidates((prev) => upsertTop5Candidate(prev, item));
    logFilledPostScreenshotIfRecent('top5');
    const displayName = localizeShowcaseFormName(item.name, lang, dexId);
    onToast?.(
      t(
        `Guardado en tu Top 5: ${item.name} (${item.maxPoints} pts)`,
        `Saved to your Top 5: ${displayName} (${item.maxPoints} pts)`,
        `トップ5に保存しました: ${displayName} (${item.maxPoints} pt)`
      )
    );
  };

  const handleCopyXxlLabel = async () => {
    if (!copyLabel) return;
    await copyTextToClipboard(copyLabel);
    logFilledPostScreenshotIfRecent('copy');
    onToast?.(
      wideRange
        ? t(
            `Copiado "${copyLabel}" (rango aproximado — comprueba en la Poképarada)`,
            `Copied "${copyLabel}" (approximate range — double-check at the PokéStop)`
          )
        : t(`Copiado "${copyLabel}" al portapapeles`, `Copied "${copyLabel}" to clipboard`)
    );
  };

  const scoreRangeText =
    score.exactPoints <= 0
      ? '—'
      : score.minPoints === score.maxPoints
      ? `${score.exactPoints}`
      : `${score.minPoints} – ${score.maxPoints}`;

  return (
    <div className="space-y-3.5">
      {/* Floating Overlay Pill Bar (Android only; interactive screenshot IV reader on iPhone/iOS) */}
      {isIOSPlatform() ? (
        <div className="soft-card rounded-3xl p-3.5 space-y-2.5">
          <div className="flex items-start gap-2.5">
            <div className="w-9 h-9 rounded-2xl bg-amber-100 text-amber-700 flex items-center justify-center shrink-0">
              <ImageUp className="w-4 h-4" />
            </div>
            <div className="min-w-0 flex-1 text-xs space-y-0.5">
              <div className="font-extrabold text-zinc-900">
                {t('Exhibiciones XXL y Top 5 (iPhone)', 'XXL Showcases & Top 5 (iPhone)')}
              </div>
              <div className="text-[11px] text-zinc-500 leading-snug">
                {t(
                  'Importa la captura de valoración para rellenar tus IVs al instante y completa altura/peso abajo.',
                  'Import an appraisal screenshot to fill your IVs instantly, then enter height/weight below.'
                )}
              </div>
            </div>
          </div>
          <label className="w-full py-2 px-3 rounded-2xl team-btn text-xs font-extrabold flex items-center justify-center gap-1.5 cursor-pointer">
            <ImageUp className="w-4 h-4" />
            {scanningShot
              ? t('Leyendo barras IV...', 'Reading IV bars...')
              : t('Leer IVs desde captura', 'Read IVs from screenshot')}
            <input
              type="file"
              accept="image/*"
              onChange={(e) => void handleScanIosXxlScreenshot(e)}
              className="hidden"
              disabled={scanningShot}
            />
          </label>
        </div>
      ) : (
      <div className="soft-card rounded-3xl p-3.5 flex items-center justify-between gap-2">
        <div className="flex items-center gap-2.5 min-w-0">
          <div className="w-9 h-9 rounded-2xl bg-amber-100 text-amber-700 flex items-center justify-center shrink-0">
            <Layers className="w-4 h-4" />
          </div>
          <div className="min-w-0">
            <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
              {t('Escáner flotante XXL', 'Floating XXL Scanner')}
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
            onClick={handleToggleXxlOverlay}
            data-testid="xxl-overlay-toggle"
            className={`px-4 py-1.5 rounded-full text-xs font-bold flex items-center gap-1.5 transition ${
              overlayStatus.running
                ? 'bg-rose-100 text-rose-700'
                : 'team-btn'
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
        {/* Pastel Score Banner + Top 5 Status */}
        <div className="p-4 rounded-2xl bg-amber-100/75 border border-amber-200/80 space-y-2.5">
          <div className="flex items-center justify-between gap-2">
            <div className="min-w-0">
              <div className="text-[10px] uppercase tracking-wider text-amber-800/80 font-bold">
                {t('Puntuación Exhibición', 'Showcase Score')}
              </div>
              <div
                data-testid="showcase-points-output"
                className="text-2xl font-black text-zinc-900 font-mono whitespace-nowrap mt-0.5"
              >
                {scoreRangeText}{' '}
                <span className="text-xs font-bold text-amber-800">pts</span>
              </div>
              <div className="text-[11px] text-amber-900/75 mt-0.5 font-mono">
                {t('Alt', 'Hgt')} {score.heightPoints} · {t('Peso', 'Wgt')} {score.weightPoints} · IV{' '}
                {score.ivPoints} · +{score.xxlBonus}
              </div>
            </div>

            <div className="flex flex-col gap-1.5 shrink-0">
              <button
                type="button"
                onClick={addToComparator}
                disabled={score.exactPoints <= 0}
                className="px-3.5 py-2 rounded-full bg-white text-zinc-900 shadow-xs font-bold text-xs flex items-center justify-center gap-1 disabled:opacity-50"
              >
                <Plus className="w-3.5 h-3.5" />
                Top 5
              </button>
              {copyLabel && (
                <button
                  type="button"
                  onClick={() => void handleCopyXxlLabel()}
                  className="px-3 py-1.5 rounded-full bg-zinc-900 text-white font-bold text-[11px] flex items-center justify-center gap-1"
                >
                  <Copy className="w-3 h-3" />
                  {copyLabel}
                </button>
              )}
            </div>
          </div>

          {top5Eval && (
            <div
              className={`px-3 py-1.5 rounded-xl text-[11px] font-bold flex items-center gap-1.5 ${
                top5Eval.entersTop5
                  ? 'bg-emerald-500/20 text-emerald-900 border border-emerald-500/30'
                  : 'bg-rose-500/15 text-rose-900 border border-rose-500/30'
              }`}
            >
              <Trophy className="w-3.5 h-3.5 shrink-0" />
              <span>
                {top5Eval.isFirstRecord
                  ? strings.showcase.firstRecord
                  : top5Eval.entersTop5 && top5Eval.projectedRank != null
                  ? strings.showcase.entersTop5(top5Eval.projectedRank)
                  : strings.showcase.transferable}
                {top5Eval.fifthScore != null &&
                  t(
                    ` (5.º actual: ${top5Eval.fifthScore} pts)`,
                    ` (current 5th: ${top5Eval.fifthScore} pts)`
                  )}
              </span>
            </div>
          )}

          {wideRange && (
            <div className="px-3 py-1.5 rounded-xl bg-amber-500/20 text-amber-950 text-[11px] font-semibold flex items-center gap-1.5">
              <AlertTriangle className="w-3.5 h-3.5 shrink-0" />
              <span>{strings.showcase.approxRangeWarning}</span>
            </div>
          )}
        </div>

        {/* Mode Switch (only active Pokémon GO Showcase modes: Por tipo & Mejor Compañero) */}
        <div className="grid grid-cols-2 gap-1 p-1 rounded-full bg-zinc-100">
          {(
            [
              ['type', t('Por tipo', 'By type')],
              ['buddy', t('Mejor Compañero', 'Best Buddy')],
            ] as ['type' | 'buddy', string][]
          ).map(([m, label]) => (
            <button
              key={m}
              type="button"
              onClick={() => setUiMode(m)}
              className={`py-1.5 rounded-full text-xs font-bold transition ${
                uiMode === m ? 'segmented-active shadow-xs' : 'text-zinc-500'
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        {uiMode === 'type' && (
          <select
            aria-label={t('Tipo de exhibición', 'Showcase type')}
            value={typeFilter}
            onChange={(e) => setTypeFilter(e.target.value as PokemonTypeId)}
            className="w-full px-3.5 py-2.5 rounded-full bg-zinc-100 text-xs font-semibold text-zinc-800"
          >
            {POKEMON_TYPES_ES.map((typeMeta) => (
              <option key={typeMeta.id} value={typeMeta.id}>
                {t(
                  `Exhibición tipo ${typeMeta.label} (normalizada)`,
                  `${translatePokemonTypeName(typeMeta.label, lang)}-type Showcase (normalized)`
                )}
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
                {getLocalizedSpeciesName(POKEDEX_BY_ID.get(sp.dexId) ?? { id: sp.dexId, name: sp.name }, lang)}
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
              placeholder={t('Buscar Pokémon...', 'Search Pokémon...')}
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
                  #{formatDexNumber(p.id)} {getLocalizedSpeciesName(p, lang)}
                </button>
              ))}
            </div>
          )}

          {formVariants.length > 0 && (
            <div className="space-y-1">
              <div className="text-[11px] font-bold text-zinc-500">
                {t('Forma regional / tamaño base:', 'Regional form / base size:')}
              </div>
              <div className="flex flex-wrap gap-1.5">
                <button
                  type="button"
                  onClick={() => {
                    setFormId('');
                    setManualFormOverride(true);
                  }}
                  className={`px-3 py-1 rounded-full text-xs font-semibold border transition ${
                    formId === ''
                      ? 'team-pill-active'
                      : 'bg-zinc-100 text-zinc-700 border-transparent'
                  }`}
                >
                  {t('Forma normal', 'Standard form')}
                </button>
                {formVariants.map((fv) => (
                  <button
                    key={fv.formId}
                    type="button"
                    onClick={() => {
                      setFormId(fv.formId);
                      setManualFormOverride(true);
                    }}
                    className={`px-3 py-1 rounded-full text-xs font-semibold border transition ${
                      formId === fv.formId
                        ? 'team-pill-active'
                        : 'bg-zinc-100 text-zinc-700 border-transparent'
                    }`}
                  >
                    {localizeShowcaseFormName(fv.label, lang, dexId ?? undefined)} ({fv.heightM}m / {fv.weightKg}kg)
                  </button>
                ))}
              </div>
            </div>
          )}

          {dexId != null && selectedSpecies && baseSize ? (() => {
            const activeFormVariant = formVariants.find((v) => v.formId === formId);
            const activeSpriteUrl = formId
              ? getSpeciesFormTagSpriteUrl(dexId, formId.replace(/_/g, '-'), false)
              : getPokemonSpriteUrl(dexId, false);
            const activeTitle = activeFormVariant
              ? localizeShowcaseFormName(activeFormVariant.label, lang, dexId)
              : getLocalizedSpeciesName(selectedSpecies, lang);
            const activeTypeIds = [
              activeFormVariant?.type1 ?? baseSize.type1,
              activeFormVariant ? activeFormVariant.type2 : baseSize.type2,
            ].filter(Boolean) as PokemonTypeId[];
            const localizedTypes = activeTypeIds.map((tid) => {
              const meta = POKEMON_TYPES_ES.find((m) => m.id === tid);
              return meta ? translatePokemonTypeName(meta.label, lang) : tid;
            });
            const stdSize = formId ? getEffectiveSpeciesSize(dexId) : null;
            const sameBaseSizeAsStandard =
              Boolean(stdSize) &&
              Math.abs(baseSize.heightM - stdSize!.heightM) < 0.001 &&
              Math.abs(baseSize.weightKg - stdSize!.weightKg) < 0.001 &&
              Math.abs(baseSize.xxlMultiplier - stdSize!.xxlMultiplier) < 0.001;
            const matchesSelectedType =
              uiMode === 'type' && activeTypeIds.includes(typeFilter);

            return (
              <div className="flex items-center gap-3 p-2.5 rounded-2xl bg-zinc-50 border border-zinc-200/70">
                <img
                  src={activeSpriteUrl}
                  alt={activeTitle}
                  loading="lazy"
                  decoding="async"
                  onError={(e) => {
                    const fb = getPokemonSpriteUrl(dexId, false);
                    if (e.currentTarget.src !== fb) e.currentTarget.src = fb;
                  }}
                  className="w-12 h-12 object-contain shrink-0"
                />
                <div className="min-w-0 flex-1 space-y-0.5">
                  <div className="font-extrabold text-sm text-zinc-900 truncate">
                    #{formatDexNumber(dexId)} {activeTitle}
                  </div>
                  <div className="text-[11px] text-zinc-500">
                    {t('Media', 'Avg', '平均')}: {baseSize.heightM} m · {baseSize.weightKg} kg ·{' '}
                    {score.sizeCategoryEstimate}
                  </div>
                  <div className="flex flex-wrap items-center gap-1 pt-0.5">
                    {localizedTypes.map((typeLabel) => (
                      <span
                        key={typeLabel}
                        className="px-2 py-0.5 rounded-full bg-zinc-200/80 text-zinc-700 text-[9.5px] font-bold"
                      >
                        {typeLabel}
                      </span>
                    ))}
                    {uiMode === 'type' && matchesSelectedType && (
                      <span className="px-2 py-0.5 rounded-full bg-emerald-500/15 text-emerald-600 border border-emerald-500/30 text-[9.5px] font-extrabold">
                        ✓ {t('Apto para este tipo', 'Eligible for type', 'このタイプ対象')}
                      </span>
                    )}
                    {sameBaseSizeAsStandard && (
                      <span className="text-[9.5px] text-zinc-400">
                        {t(
                          '· mismo tamaño base que la forma normal',
                          '· same base size as standard form',
                          '· 通常フォルムと基準サイズ同一'
                        )}
                      </span>
                    )}
                  </div>
                </div>
                <button
                  type="button"
                  onClick={() => {
                    setDexId(null);
                    setFormId('');
                    setHeightInput('');
                    setWeightInput('');
                    setIsXxl(false);
                  }}
                  className="text-[11px] font-bold text-zinc-400 hover:text-zinc-700 px-2 py-1 shrink-0"
                >
                  {t('Limpiar', 'Clear', 'クリア')}
                </button>
              </div>
            );
          })() : (
            <div className="p-3 rounded-2xl bg-zinc-50 border border-dashed border-zinc-300/70 text-center text-xs text-zinc-500">
              {t(
                'Busca y selecciona un Pokémon arriba o usa el flotante XXL con OCR',
                'Search and select a Pokémon above or use the floating XXL OCR scanner'
              )}
            </div>
          )}
        </div>

        {/* Dimensions */}
        <div className="grid grid-cols-2 gap-2.5">
          <div className="space-y-1">
            <label htmlFor="showcase-height" className="text-[11px] font-bold text-zinc-500 pl-2">
              {t('Altura (m)', 'Height (m)')}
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
              {t('Peso (kg)', 'Weight (kg)')}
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
              ['atk', t('Atq', 'Atk'), atk, setAtk],
              ['def', t('Def', 'Def'), def, setDef],
              ['sta', t('Est', 'HP'), sta, setSta],
            ] as const
          ).map(([key, label, val, setter]) => (
            <div key={key} className="space-y-1">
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
          <span className="font-bold text-zinc-700">
            {t('Etiqueta XXL (+178 pts)', 'XXL Badge (+178 pts)')}
          </span>
          <input
            type="checkbox"
            checked={isXxl}
            onChange={(e) => setIsXxl(e.target.checked)}
            className="accent-zinc-900 w-4 h-4"
          />
        </label>
      </div>

      {/* Per-species Top 5 & Global Comparator */}
      {speciesTop5.length > 0 && selectedSpecies && (
        <div className="soft-card rounded-3xl p-4 space-y-2">
          <div className="flex items-center justify-between">
            <span className="text-xs font-extrabold text-zinc-800 flex items-center gap-1.5">
              <Trophy className="w-3.5 h-3.5 text-amber-500" />
              {strings.showcase.top5Title} · {getLocalizedSpeciesName(selectedSpecies, lang)} ({speciesTop5.length}/5)
            </span>
          </div>
          <div className="space-y-1.5">
            {speciesTop5.map((c, idx) => (
              <div
                key={c.id}
                className="px-3 py-2 rounded-2xl bg-zinc-50 border border-zinc-200/70 flex items-center justify-between gap-2 text-xs"
              >
                <div className="min-w-0">
                  <span className="text-amber-600 font-black mr-1.5">#{idx + 1}</span>
                  <span className="font-bold text-zinc-900">
                    {localizeShowcaseFormName(c.name, lang, c.dexId)}
                  </span>
                  <span className="text-[10px] text-zinc-500 ml-1.5 font-mono">
                    {c.heightM}m · {c.weightKg}kg
                  </span>
                </div>
                <div className="flex items-center gap-2 shrink-0">
                  <span className="font-mono font-black text-zinc-900">
                    {c.minPoints === c.maxPoints ? `${c.maxPoints}` : `${c.minPoints}–${c.maxPoints}`}
                  </span>
                  <button
                    type="button"
                    aria-label={t('Eliminar registro', 'Delete record')}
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

      {/* Comparator */}
      {candidates.length > 0 && (
        <div className="soft-card rounded-3xl p-4 space-y-2">
          <div className="flex items-center justify-between">
            <span className="text-xs font-extrabold text-zinc-800">
              {t(
                `Todos mis Top 5 guardados (${candidates.length})`,
                `All my saved Top 5 (${candidates.length})`
              )}
            </span>
            <button
              type="button"
              onClick={() => setCandidates(() => [])}
              className="text-xs font-semibold text-zinc-400"
            >
              {t('Limpiar', 'Clear')}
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
                  <span className="font-bold text-zinc-900">
                    {localizeShowcaseFormName(c.name, lang, c.dexId)}
                  </span>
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
                    aria-label={t('Eliminar registro', 'Delete record')}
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

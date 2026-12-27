import React, { useEffect, useMemo, useState } from 'react';
import { Search, Swords, Sparkles, Coins, Award, Layers, Power, ImageUp, Trophy, Star, Copy, Check } from 'lucide-react';
import {
  POKEDEX,
  POKEDEX_BY_ID,
  formatDexNumber,
  getLocalizedSpeciesName,
} from '../../data/pokedex';
import { getFormVariantsForDex } from '../../data/pokemonCombatStats';
import type { PvpMetaLeagueKey, PvpMetaTier } from '../../data/pvpMetaRankings';
import { normalizeToken } from '../../data/vivillon';
import { CreatureAvatar } from '../../components/CreatureAvatar';
import { DEFAULT_IV_RENAME_RULES, type IvRenameRules } from '../../engine/ivRenameEngine';
import { analyzeAppraisalScreenshotFile } from '../../engine/screenshotScannerEngine';
import { translateEventText, translateFormVariantLabel } from '../../i18n/dynamicTranslator';
import { getDateLocale, useI18n } from '../../i18n/useI18n';
import {
  getOverlayStatus,
  syncOverlayConfig,
  toggleFloatingOverlayUnified,
  type OverlayStatus,
} from '../../services/floatingOverlayService';
import { isIOSPlatform } from '../../services/updaterService';
import type { TrainerTeam } from '../../types/appTypes';
import {
  PVP_IV_FLOORS,
  PVP_LEAGUES,
  evaluateEvolutionFamilyPvp,
  evaluateMultiLeaguePvpViability,
  formatPvpPokemonNickname,
  type PvpLeagueId,
  type PvpLevelCap,
} from './pvpRankEngine';

const PVP_LEAGUE_SHORT_EN: Record<PvpLeagueId, string> = {
  little: 'Little',
  great: 'Great',
  ultra: 'Ultra',
  master: 'Master',
};

const PVP_LEAGUE_SHORT_JA: Record<PvpLeagueId, string> = {
  little: 'リトル',
  great: 'スーパー',
  ultra: 'ハイパー',
  master: 'マスター',
};

const PVP_IV_FLOOR_EN: Record<number, string> = {
  0: '0 (Wild)',
  1: '1 (Good Friend)',
  2: '2 (Great Friend)',
  3: '3 (Ultra Friend)',
  4: '4 (Weather)',
  5: '5 (Best / Forever Friend)',
  6: '6 (Shadow Raid)',
  10: '10 (Raid / Egg / Research)',
  12: '12 (Lucky)',
};

const PVP_IV_FLOOR_JA: Record<number, string> = {
  0: '0（野生）',
  1: '1（友達）',
  2: '2（仲良し）',
  3: '3（親友）',
  4: '4（天候ブースト）',
  5: '5（大親友・永劫の親友）',
  6: '6（シャドウレイド）',
  10: '10（レイド・タマゴ・リサーチ）',
  12: '12（キラ交換）',
};

function translateFormLabel(label: string, lang: 'es' | 'en' | 'ja'): string {
  if (lang === 'es' || !label) return label;
  if (lang === 'ja') return translateFormVariantLabel(label, 'ja');
  return translateEventText(label, 'en')
    .replace(/^(.+?)\s+de Paldea\s*\(Combate\)$/i, 'Paldean $1 (Combat)')
    .replace(/^(.+?)\s+de Paldea\s*\(Ardiente\)$/i, 'Paldean $1 (Blaze)')
    .replace(/^(.+?)\s+de Paldea\s*\(Acuática\)$/i, 'Paldean $1 (Aqua)')
    .replace(/^Mewtwo Acorazado$/i, 'Armored Mewtwo')
    .replace(/^Deoxys Ataque$/i, 'Deoxys Attack')
    .replace(/^Deoxys Defensa$/i, 'Deoxys Defense')
    .replace(/^Deoxys Velocidad$/i, 'Deoxys Speed')
    .replace(/\bOrigen$/i, 'Origin')
    .replace(/^Shaymin Cielo$/i, 'Shaymin Sky')
    .replace(/\bTótem$/i, 'Therian')
    .replace(/^Kyurem Negro$/i, 'Black Kyurem')
    .replace(/^Kyurem Blanco$/i, 'White Kyurem')
    .replace(/\bExtragrande$/i, 'Super')
    .replace(/\bPequeño$/i, 'Small')
    .replace(/\bGrande$/i, 'Large')
    .replace(/^(Pumpkaboo|Gourgeist)\s+Normal$/i, '$1 Average')
    .replace(/^Hoopa Desatado$/i, 'Hoopa Unbound')
    .replace(/^Lycanroc Diurno$/i, 'Lycanroc Midday')
    .replace(/^Lycanroc Nocturno$/i, 'Lycanroc Midnight')
    .replace(/^Lycanroc Crepuscular$/i, 'Lycanroc Dusk')
    .replace(/^Necrozma Melena Crepuscular$/i, 'Dusk Mane Necrozma')
    .replace(/^Necrozma Alas del Alba$/i, 'Dawn Wings Necrozma')
    .replace(/^Zacian Espada Suprema$/i, 'Crowned Sword Zacian')
    .replace(/^Zamazenta Escudo Supremo$/i, 'Crowned Shield Zamazenta')
    .replace(/^Basculegion Hembra$/i, 'Basculegion Female');
}

interface PvpEvaluatorPanelProps {
  rules?: IvRenameRules;
  team?: TrainerTeam;
  onToast?: (msg: string) => void;
}

export const PvpEvaluatorPanel: React.FC<PvpEvaluatorPanelProps> = ({
  rules = DEFAULT_IV_RENAME_RULES,
  team = 'mystic',
  onToast,
}) => {
  const { lang, isEn, t } = useI18n();
  const [dexId, setDexId] = useState<number>(184); // Azumarill as clear initial example
  const [formId, setFormId] = useState<string>('');
  const [search, setSearch] = useState('');
  const [league, setLeague] = useState<PvpLeagueId>('great');
  const [levelCap, setLevelCap] = useState<PvpLevelCap>(50);
  const [ivFloor, setIvFloor] = useState<number>(0);
  const [currentLevel, setCurrentLevel] = useState<number>(15);
  const [atkIv, setAtkIv] = useState<number>(0);
  const [defIv, setDefIv] = useState<number>(15);
  const [staIv, setStaIv] = useState<number>(15);
  const [scanningShot, setScanningShot] = useState(false);
  const [copiedNick, setCopiedNick] = useState<string>('');
  const [overlayStatus, setOverlayStatus] = useState<OverlayStatus>({
    running: false,
    hasOverlayPermission: false,
    hasScreenScanPermission: false,
  });

  const selectedSpecies = POKEDEX_BY_ID.get(dexId);
  const formVariants = useMemo(() => getFormVariantsForDex(dexId), [dexId]);

  useEffect(() => {
    void getOverlayStatus().then(setOverlayStatus);
  }, []);

  useEffect(() => {
    if (overlayStatus.running && selectedSpecies) {
      void syncOverlayConfig(rules, selectedSpecies.name, team, { initialTab: 'pvp' });
    }
  }, [rules, selectedSpecies, team, overlayStatus.running]);

  const copyPvpNickname = async (nick: string, silentToast = false) => {
    try {
      if (navigator.clipboard?.writeText) {
        await navigator.clipboard.writeText(nick);
      } else {
        const ta = document.createElement('textarea');
        ta.value = nick;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        document.execCommand('copy');
        document.body.removeChild(ta);
      }
      setCopiedNick(nick);
      window.setTimeout(() => setCopiedNick((prev) => (prev === nick ? '' : prev)), 1800);
      if (!silentToast) {
        onToast?.(t(`Mote PvP copiado: ${nick}`, `PvP nickname copied: ${nick}`));
      }
      return true;
    } catch {
      if (!silentToast) {
        onToast?.(t(`Mote PvP: ${nick}`, `PvP nickname: ${nick}`));
      }
      return false;
    }
  };

  const handleToggleOverlay = async () => {
    const { status, message } = await toggleFloatingOverlayUnified(
      overlayStatus.running,
      rules,
      selectedSpecies?.name ?? '',
      team,
      { initialTab: 'pvp' }
    );
    onToast?.(message);
    setOverlayStatus(status);
  };

  const handleScanScreenshot = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    e.target.value = '';
    if (!file) return;
    setScanningShot(true);
    try {
      const scan = await analyzeAppraisalScreenshotFile(file);
      if (scan.found) {
        const minScanned = Math.min(scan.atk, scan.def, scan.sta);
        const nextFloor = ivFloor > minScanned ? 0 : ivFloor;
        if (nextFloor !== ivFloor) setIvFloor(nextFloor);
        setAtkIv(scan.atk);
        setDefIv(scan.def);
        setStaIv(scan.sta);

        // Compute best PvP league & auto-copy the PvP nickname
        const scannedViability = evaluateMultiLeaguePvpViability({
          dexId,
          formId: formId || undefined,
          atkIv: scan.atk,
          defIv: scan.def,
          staIv: scan.sta,
          levelCap,
          ivFloor: nextFloor,
          currentLevel,
        });
        const bestSummary =
          (scannedViability.recommendedLeague &&
            scannedViability.leagues[scannedViability.recommendedLeague]) ||
          scannedViability.orderedLeagues[0] ||
          null;
        const autoNick = bestSummary
          ? formatPvpPokemonNickname(
              bestSummary.league,
              bestSummary.bestMember.spread.rank,
              lang
            )
          : '';
        if (autoNick) {
          await copyPvpNickname(autoNick, true);
        }
        onToast?.(
          autoNick
            ? t(
                `Captura leída (${scan.atk}/${scan.def}/${scan.sta}) · Mote copiado: ${autoNick}`,
                `Screenshot scanned (${scan.atk}/${scan.def}/${scan.sta}) · Copied: ${autoNick}`
              )
            : t(
                `Captura leída: IV ${scan.atk}/${scan.def}/${scan.sta} (${scan.percent}%) · Rank PvP actualizado`,
                `Screenshot scanned: IV ${scan.atk}/${scan.def}/${scan.sta} (${scan.percent}%) · PvP rank updated`
              )
        );
      } else {
        onToast?.(
          t(
            'No se detectaron las 3 barras de valoración en la captura. Ábrela con el líder visible.',
            'Could not detect the 3 appraisal bars in the screenshot. Open it with the Team Leader visible.'
          )
        );
      }
    } catch {
      onToast?.(
        t('No se pudo analizar la imagen seleccionada.', 'Could not analyze the selected image.')
      );
    } finally {
      setScanningShot(false);
    }
  };

  const searchResults = useMemo(() => {
    const q = normalizeToken(search);
    if (!q) return [];
    return POKEDEX.filter(
      (p) =>
        normalizeToken(p.name).includes(q) ||
        getLocalizedSpeciesName(p, 'ja').includes(search.trim()) ||
        String(p.id) === q ||
        formatDexNumber(p.id).includes(q)
    ).slice(0, 6);
  }, [search]);

  const familyResults = useMemo(
    () =>
      evaluateEvolutionFamilyPvp({
        dexId,
        formId: formId || undefined,
        atkIv,
        defIv,
        staIv,
        league,
        levelCap,
        ivFloor,
        currentLevel,
      }),
    [dexId, formId, atkIv, defIv, staIv, league, levelCap, ivFloor, currentLevel]
  );

  const multiLeagueViability = useMemo(
    () =>
      evaluateMultiLeaguePvpViability({
        dexId,
        formId: formId || undefined,
        atkIv,
        defIv,
        staIv,
        levelCap,
        ivFloor,
        currentLevel,
      }),
    [dexId, formId, atkIv, defIv, staIv, levelCap, ivFloor, currentLevel]
  );

  const primary = familyResults[0] ?? null;

  const selectSpecies = (id: number) => {
    setDexId(id);
    setFormId('');
    setSearch('');
  };

  const rankBadgeColor = (rank: number) => {
    if (rank <= 10) return 'bg-emerald-500/20 text-emerald-400 border-emerald-500/40';
    if (rank <= 50) return 'bg-sky-500/20 text-sky-300 border-sky-500/40';
    if (rank <= 200) return 'bg-amber-500/20 text-amber-300 border-amber-500/40';
    return 'bg-zinc-500/15 text-zinc-400 border-zinc-500/30';
  };

  const metaBadgeColor = (tier: PvpMetaTier) => {
    if (tier === 'top') return 'bg-emerald-500/20 text-emerald-400 border-emerald-500/40';
    if (tier === 'strong') return 'bg-sky-500/20 text-sky-300 border-sky-500/40';
    if (tier === 'spice') return 'bg-amber-500/20 text-amber-300 border-amber-500/40';
    return 'bg-zinc-500/15 text-zinc-400 border-zinc-500/30';
  };

  const metaTierLabel = (tier: PvpMetaTier) => {
    if (tier === 'top') return t('Top Meta', 'Top Meta');
    if (tier === 'strong') return t('Fuerte', 'Strong');
    if (tier === 'spice') return t('Viable', 'Playable');
    return t('Fuera meta', 'Off-meta');
  };

  const mainLeagueLabel = (lg: PvpMetaLeagueKey) => {
    if (lg === 'great') return t('Liga Súper', 'Great League');
    if (lg === 'ultra') return t('Liga Ultra', 'Ultra League');
    return t('Liga Máster', 'Master League');
  };

  const mainLeagueShortCap = (lg: PvpMetaLeagueKey) => {
    if (lg === 'great') return lang === 'ja' ? 'スーパー 1500' : isEn ? 'Great 1500' : 'Súper 1500';
    if (lg === 'ultra') return lang === 'ja' ? 'ハイパー 2500' : 'Ultra 2500';
    return lang === 'ja' ? 'マスター ∞' : isEn ? 'Master ∞' : 'Máster ∞';
  };

  return (
    <div className="space-y-3.5">
      {/* Floating OCR Overlay (Android) + Appraisal Screenshot OCR Scanner (iPhone & Android) */}
      {isIOSPlatform() ? (
        <div className="soft-card rounded-3xl p-3.5 space-y-2.5">
          <div className="flex items-start gap-2.5">
            <div className="w-9 h-9 rounded-2xl bg-amber-100 text-amber-700 flex items-center justify-center shrink-0">
              <ImageUp className="w-4 h-4" />
            </div>
            <div className="min-w-0 flex-1 text-xs space-y-0.5">
              <div className="font-extrabold text-zinc-900">
                {t('Escáner OCR por captura (PvP)', 'Screenshot OCR Scanner (PvP)')}
              </div>
              <div className="text-[11px] text-zinc-500 leading-snug">
                {t(
                  'Importa una captura de valoración de Pokémon GO para leer ATQ/DEF/PS y calcular el rango PvP al instante.',
                  'Import a Pokémon GO appraisal screenshot to read ATK/DEF/HP and calculate PvP rank instantly.'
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
              onChange={(e) => void handleScanScreenshot(e)}
              className="hidden"
              disabled={scanningShot}
            />
          </label>
        </div>
      ) : (
        <div className="soft-card rounded-3xl p-3.5 space-y-2.5">
          <div className="flex items-center justify-between gap-2">
            <div className="flex items-center gap-2.5 min-w-0">
              <div className="w-9 h-9 rounded-2xl bg-indigo-500/18 text-indigo-400 flex items-center justify-center shrink-0">
                <Layers className="w-4 h-4" />
              </div>
              <div className="min-w-0">
                <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                  {t('Escáner flotante PvP + IV', 'Floating PvP + IV Scanner')}
                  <span
                    className={`w-2 h-2 rounded-full ${
                      overlayStatus.running ? 'bg-emerald-500' : 'bg-zinc-300'
                    }`}
                  />
                </div>
                <div className="text-[11px] text-zinc-500 truncate">
                  {overlayStatus.running
                    ? overlayStatus.hasScreenScanPermission
                      ? t(
                          'OCR activo sobre Pokémon GO (Súper, Ultra, Máster + Meta)',
                          'Live OCR active over Pokémon GO (Great, Ultra, Master + Meta)'
                        )
                      : t('Flotante activo (modo manual)', 'Overlay active (manual mode)')
                    : t(
                        'Lee IVs, liga útil y ranking PvPoke en vivo sobre Pokémon GO',
                        'Scan IVs, best league & live PvPoke meta rank over Pokémon GO'
                      )}
                </div>
              </div>
            </div>

            <button
              type="button"
              onClick={() => void handleToggleOverlay()}
              data-testid="pvp-overlay-toggle"
              className={`px-4 py-1.5 rounded-full text-xs font-bold flex items-center gap-1.5 transition shrink-0 ${
                overlayStatus.running ? 'bg-rose-100 text-rose-700' : 'team-btn'
              }`}
            >
              <Power className="w-3.5 h-3.5" />
              {overlayStatus.running ? t('Quitar', 'Stop') : t('Activar', 'Enable')}
            </button>
          </div>

          <label className="w-full py-1.5 px-3 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-[11px] font-bold text-zinc-700 flex items-center justify-center gap-1.5 cursor-pointer">
            <ImageUp className="w-3.5 h-3.5 team-text" />
            {scanningShot
              ? t('Analizando captura...', 'Analyzing screenshot...')
              : t('O importar captura de valoración (OCR)', 'Or import appraisal screenshot (OCR)')}
            <input
              type="file"
              accept="image/*"
              onChange={(e) => void handleScanScreenshot(e)}
              className="hidden"
              disabled={scanningShot}
            />
          </label>
        </div>
      )}

      {/* Species + League Header Card */}
      <div className="soft-card rounded-3xl p-4 space-y-3">
        <div className="flex items-center gap-2">
          <div className="w-9 h-9 rounded-2xl bg-indigo-500/20 text-indigo-400 flex items-center justify-center shrink-0">
            <Swords className="w-5 h-5" />
          </div>
          <div>
            <div className="text-sm font-black text-zinc-900">
              {t('Evaluador de Rangos PvP', 'PvP Rank Evaluator')}
            </div>
            <div className="text-[11px] text-zinc-500">
              {t(
                'Producto de stats exacto, familia evolutiva y coste de subida',
                'Exact stat product, evolution family & power-up cost'
              )}
            </div>
          </div>
        </div>

        {/* Species Search */}
        <div className="relative">
          <Search className="w-4 h-4 text-zinc-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder={t(
              'Buscar Pokémon (ej: Eevee, Azumarill, Stunfisk...)',
              'Search Pokémon (e.g. Eevee, Azumarill, Stunfisk...)'
            )}
            className="w-full pl-10 pr-4 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900 placeholder:text-zinc-400 focus:outline-none"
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

        {/* Active species pill + optional form selector */}
        <div className="flex items-center gap-3 p-2.5 rounded-2xl bg-zinc-100/75">
          <CreatureAvatar
            dexId={dexId}
            name={selectedSpecies ? getLocalizedSpeciesName(selectedSpecies, lang) : ''}
            size="md"
          />
          <div className="min-w-0 flex-1">
            <div className="text-sm font-black text-zinc-900 truncate">
              #{formatDexNumber(dexId)}{' '}
              {selectedSpecies ? getLocalizedSpeciesName(selectedSpecies, lang) : ''}
            </div>
            {formVariants.length > 0 && (
              <div className="flex flex-wrap gap-1 mt-1">
                <button
                  type="button"
                  onClick={() => setFormId('')}
                  className={`px-2 py-0.5 rounded-full text-[10px] font-bold border ${
                    formId === ''
                      ? 'team-pill-active'
                      : 'bg-zinc-200/70 text-zinc-700 border-transparent'
                  }`}
                >
                  {t('Normal', 'Standard')}
                </button>
                {formVariants.map((fv) => (
                  <button
                    key={fv.formId}
                    type="button"
                    onClick={() => setFormId(fv.formId)}
                    className={`px-2 py-0.5 rounded-full text-[10px] font-bold border ${
                      formId === fv.formId
                        ? 'team-pill-active'
                        : 'bg-zinc-200/70 text-zinc-700 border-transparent'
                    }`}
                  >
                    {translateFormLabel(fv.label, lang)}
                  </button>
                ))}
              </div>
            )}
          </div>
        </div>

        {/* League Selector */}
        <div className="grid grid-cols-4 gap-1 p-1 rounded-full bg-zinc-100">
          {PVP_LEAGUES.map((l) => (
            <button
              key={l.id}
              type="button"
              onClick={() => setLeague(l.id)}
              className={`py-1.5 rounded-full text-[11px] font-extrabold transition ${
                league === l.id ? 'segmented-active shadow-xs' : 'text-zinc-500'
              }`}
            >
              {lang === 'ja' ? PVP_LEAGUE_SHORT_JA[l.id] : isEn ? PVP_LEAGUE_SHORT_EN[l.id] : l.shortLabel}
            </button>
          ))}
        </div>

        {/* IV Sliders */}
        <div className="space-y-2 pt-1">
          {(
            [
              ['atk', t('ATQ', 'ATK'), atkIv, setAtkIv],
              ['def', t('DEF', 'DEF'), defIv, setDefIv],
              ['sta', t('PS', 'HP'), staIv, setStaIv],
            ] as [string, string, number, (v: number) => void][]
          ).map(([key, label, val, setter]) => (
            <div key={key} className="flex items-center gap-2.5">
              <span className="w-10 text-xs font-extrabold text-zinc-600">{label}</span>
              <input
                type="range"
                min={ivFloor}
                max={15}
                value={Math.max(ivFloor, val)}
                onChange={(e) => setter(Number(e.target.value))}
                className="flex-1 accent-[var(--team-accent)]"
              />
              <select
                aria-label={lang === 'ja' ? `${label} 個体値` : isEn ? `${label} IV` : `IV ${label}`}
                value={Math.max(ivFloor, val)}
                onChange={(e) => setter(Number(e.target.value))}
                className="w-14 px-2 py-1 rounded-xl bg-zinc-100 text-xs font-mono font-bold text-center text-zinc-900"
              >
                {Array.from({ length: 16 - ivFloor }, (_, i) => ivFloor + i).map((n) => (
                  <option key={n} value={n}>
                    {n}
                  </option>
                ))}
              </select>
            </div>
          ))}
        </div>

        {/* Level Cap, IV Floor, Current Level */}
        <div className="grid grid-cols-3 gap-2 pt-1">
          <label className="text-[10px] font-bold text-zinc-500 space-y-1">
            <span>{t('Tope Nivel', 'Level Cap')}</span>
            <select
              value={levelCap}
              onChange={(e) => setLevelCap(Number(e.target.value) as PvpLevelCap)}
              className="w-full px-2.5 py-1.5 rounded-xl bg-zinc-100 text-xs font-bold text-zinc-900"
            >
              <option value={40}>{t('Nv. 40', 'Lv. 40')}</option>
              <option value={50}>{t('Nv. 50', 'Lv. 50')}</option>
              <option value={51}>{t('Nv. 51 (Mejor comp.)', 'Lv. 51 (Best Buddy)')}</option>
            </select>
          </label>

          <label className="text-[10px] font-bold text-zinc-500 space-y-1">
            <span>{t('Mínimo IV', 'IV Floor')}</span>
            <select
              value={ivFloor}
              onChange={(e) => {
                const f = Number(e.target.value);
                setIvFloor(f);
                if (atkIv < f) setAtkIv(f);
                if (defIv < f) setDefIv(f);
                if (staIv < f) setStaIv(f);
              }}
              className="w-full px-2.5 py-1.5 rounded-xl bg-zinc-100 text-xs font-bold text-zinc-900"
            >
              {PVP_IV_FLOORS.map((opt) => (
                <option key={opt.floor} value={opt.floor}>
                  {lang === 'ja' ? (PVP_IV_FLOOR_JA[opt.floor] ?? opt.label) : isEn ? (PVP_IV_FLOOR_EN[opt.floor] ?? opt.label) : opt.label}
                </option>
              ))}
            </select>
          </label>

          <label className="text-[10px] font-bold text-zinc-500 space-y-1">
            <span>{t('Nivel actual', 'Current Level')}</span>
            <input
              type="number"
              min={1}
              max={50}
              step={0.5}
              value={currentLevel}
              onChange={(e) =>
                setCurrentLevel(Math.max(1, Math.min(50, Number(e.target.value) || 1)))
              }
              className="w-full px-2.5 py-1.5 rounded-xl bg-zinc-100 text-xs font-mono font-bold text-zinc-900"
            />
          </label>
        </div>
      </div>

      {/* Smart Multi-League Viability Summary (Súper / Ultra / Máster + PvPoke Global Meta) */}
      {multiLeagueViability.orderedLeagues.length > 0 && (() => {
        const recLeague = multiLeagueViability.recommendedLeague;
        const recSummary = recLeague ? multiLeagueViability.leagues[recLeague] : null;
        const bestAny = multiLeagueViability.orderedLeagues[0];
        const secondaryUseful = multiLeagueViability.usefulLeagues.filter(
          (lg) => lg !== recLeague
        );

        return (
          <div className="soft-card rounded-3xl p-4 space-y-3" data-testid="pvp-league-viability">
            <div className="flex items-center justify-between gap-2">
              <div className="flex items-center gap-2 min-w-0">
                <Trophy className="w-4 h-4 team-text shrink-0" />
                <span className="text-xs font-black text-zinc-900 truncate">
                  {t('¿Para qué liga sirve? (PvPoke)', 'Best League & Meta Viability (PvPoke)')}
                </span>
              </div>
              <span className="text-[10px] font-bold text-zinc-500 shrink-0">
                {t('Toca una liga', 'Tap a league')}
              </span>
            </div>

            {/* Verdict Banner */}
            {recSummary ? (() => {
              const recNick = formatPvpPokemonNickname(
                recSummary.league,
                recSummary.bestMember.spread.rank,
                lang
              );
              const isRecCopied = copiedNick === recNick;
              return (
                <div className="rounded-2xl p-2.5 bg-emerald-500/12 border border-emerald-500/35 text-xs space-y-2">
                  <div className="space-y-0.5">
                    <div className="font-extrabold text-emerald-400 flex items-center gap-1.5 flex-wrap">
                      <Star className="w-3.5 h-3.5 fill-current shrink-0" />
                      <span>
                        {t(
                          `Recomendado para ${mainLeagueLabel(recSummary.league)}`,
                          `Recommended for ${mainLeagueLabel(recSummary.league)}`
                        )}
                      </span>
                      {recSummary.bestMember.dexId !== dexId && (
                        <span className="text-[11px] font-bold text-zinc-200">
                          ({t('como', 'as')} {recSummary.bestMember.name})
                        </span>
                      )}
                    </div>
                    <div className="text-[11px] text-zinc-400 font-mono">
                      {t('IV especie', 'Species IV')} #{recSummary.bestMember.spread.rank} (
                      {recSummary.bestMember.spread.statProductPct}%) ·{' '}
                      {recSummary.metaRank
                        ? `${t('Meta global', 'Global Meta')} #${recSummary.metaRank.rank}/${recSummary.metaRank.totalInLeague}`
                        : t('Sin ranking', 'Unranked')}
                      {secondaryUseful.length > 0 && (
                        <span className="font-sans text-zinc-300">
                          {' · '}
                          {t('También sirve en', 'Also viable in')}{' '}
                          {secondaryUseful.map((lg) => mainLeagueLabel(lg)).join(', ')}
                        </span>
                      )}
                    </div>
                  </div>
                  <button
                    type="button"
                    onClick={() => void copyPvpNickname(recNick)}
                    data-testid="pvp-copy-recommended-nick"
                    className="w-full py-1.5 px-3 rounded-xl bg-emerald-500/20 border border-emerald-500/40 text-emerald-300 text-[11px] font-extrabold flex items-center justify-between gap-2"
                  >
                    <span className="font-mono truncate">
                      {t('Mote:', 'Nickname:')} {recNick}
                    </span>
                    <span className="inline-flex items-center gap-1 shrink-0">
                      {isRecCopied ? <Check className="w-3.5 h-3.5" /> : <Copy className="w-3.5 h-3.5" />}
                      {isRecCopied ? t('Copiado', 'Copied') : t('Copiar', 'Copy')}
                    </span>
                  </button>
                </div>
              );
            })() : bestAny && bestAny.usefulness === 'meta_low_iv' && bestAny.metaRank ? (
              <div className="rounded-2xl p-2.5 bg-amber-500/12 border border-amber-500/35 text-xs space-y-0.5">
                <div className="font-extrabold text-amber-400">
                  {t(
                    `Especie útil en ${mainLeagueLabel(bestAny.league)} (Meta #${bestAny.metaRank.rank}), pero con IVs bajos`,
                    `Useful in ${mainLeagueLabel(bestAny.league)} (Meta #${bestAny.metaRank.rank}), but IV spread is weak`
                  )}
                </div>
                <div className="text-[11px] text-zinc-400">
                  {bestAny.league === 'master'
                    ? t(
                        `Tus IVs quedan en #${bestAny.bestMember.spread.rank} para ${bestAny.bestMember.name}. En Máster busca IVs cercanos a 15/15/15.`,
                        `Your spread ranks #${bestAny.bestMember.spread.rank} for ${bestAny.bestMember.name}. Master League prefers near-15/15/15 IVs.`
                      )
                    : t(
                        `Tus IVs quedan en #${bestAny.bestMember.spread.rank} para ${bestAny.bestMember.name}. Guarda un ejemplar con mejor rango PvP.`,
                        `Your spread ranks #${bestAny.bestMember.spread.rank} for ${bestAny.bestMember.name}. Look for a higher PvP IV rank.`
                      )}
                </div>
              </div>
            ) : (
              <div className="rounded-2xl p-2.5 bg-zinc-100/80 border border-zinc-200/70 text-[11px] text-zinc-500">
                {t(
                  'Fuera del meta competitivo principal en Súper, Ultra y Máster (útil solo en copas temáticas o colección).',
                  'Outside the main competitive meta in Great, Ultra, and Master (useful mainly for themed cups or collection).'
                )}
              </div>
            )}

            {/* 3-League Comparison Grid */}
            <div className="grid grid-cols-3 gap-2">
              {(['great', 'ultra', 'master'] as PvpMetaLeagueKey[]).map((lg) => {
                const entry = multiLeagueViability.leagues[lg];
                if (!entry) return null;
                const isSelected = league === lg;
                const isUseful = entry.usefulness === 'ideal' || entry.usefulness === 'good';
                return (
                  <button
                    key={lg}
                    type="button"
                    onClick={() => setLeague(lg)}
                    className={`rounded-2xl p-2 text-left border transition space-y-1 min-w-0 ${
                      entry.isRecommended
                        ? 'bg-emerald-500/12 border-emerald-500/45'
                        : isSelected
                          ? 'bg-zinc-100 border-[var(--team-accent)]'
                          : 'bg-zinc-100/70 border-transparent'
                    }`}
                  >
                    <div className="flex items-center justify-between gap-1">
                      <span className="text-[10.5px] font-black text-zinc-900 truncate">
                        {mainLeagueShortCap(lg)}
                      </span>
                      {entry.isRecommended ? (
                        <Star className="w-3 h-3 text-emerald-400 fill-current shrink-0" />
                      ) : isUseful ? (
                        <span className="w-2 h-2 rounded-full bg-sky-400 shrink-0" />
                      ) : null}
                    </div>

                    {entry.bestMember.dexId !== dexId && (
                      <div className="text-[9.5px] font-bold text-zinc-500 truncate">
                        → {entry.bestMember.name}
                      </div>
                    )}

                    <div className="text-[10.5px] font-mono font-extrabold text-zinc-900">
                      IV #{entry.bestMember.spread.rank}
                    </div>

                    <div className="flex items-center justify-between gap-1">
                      <span
                        className={`inline-block px-1.5 py-0.5 rounded-md border text-[9.5px] font-mono font-extrabold truncate ${metaBadgeColor(
                          entry.metaTier
                        )}`}
                      >
                        {entry.metaRank ? `Meta #${entry.metaRank.rank}` : '—'}
                      </span>
                    </div>
                    <div className="text-[9.5px] font-bold text-zinc-500 truncate">
                      {entry.metaRank ? metaTierLabel(entry.metaTier) : t('No aplica', 'N/A')}
                    </div>
                  </button>
                );
              })}
            </div>
          </div>
        );
      })()}

      {/* Evolution Family Results */}
      <div className="space-y-2.5">
        {familyResults.map((res) => (
          <div key={res.dexId} className="soft-card rounded-3xl p-4 space-y-2.5">
            <div className="flex items-center justify-between gap-2">
              <div className="flex items-center gap-2.5 min-w-0">
                <CreatureAvatar dexId={res.dexId} name={res.name} size="sm" />
                <div className="min-w-0">
                  <div className="text-sm font-black text-zinc-900 truncate">{res.name}</div>
                  <div className="text-[11px] font-mono text-zinc-500">
                    {t('PC', 'CP')} {res.spread.cp} · {t('Nv.', 'Lv.')} {res.spread.level} ·{' '}
                    {res.spread.atkIv}/{res.spread.defIv}/{res.spread.staIv}
                  </div>
                </div>
              </div>

              <div className="text-right shrink-0 space-y-1">
                <div className="flex items-center justify-end gap-1 flex-wrap">
                  <span
                    data-testid={`pvp-rank-${res.dexId}`}
                    className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-full border text-[11px] font-black font-mono ${rankBadgeColor(
                      res.spread.rank
                    )}`}
                  >
                    <Award className="w-3 h-3" />
                    IV #{res.spread.rank}
                  </span>
                  {league !== 'little' && (
                    <span
                      data-testid={`pvp-meta-${res.dexId}`}
                      className={`inline-flex items-center gap-1 px-2 py-0.5 rounded-full border text-[11px] font-black font-mono ${metaBadgeColor(
                        res.metaTier
                      )}`}
                    >
                      <Trophy className="w-3 h-3" />
                      {res.metaRank ? `Meta #${res.metaRank.rank}` : t('Sin meta', 'Unranked')}
                    </span>
                  )}
                </div>
                <div className="text-[10.5px] font-mono font-bold text-zinc-500">
                  {res.spread.statProductPct}% {t('prod.', 'stat prod.')}
                  {res.metaRank ? ` · ${metaTierLabel(res.metaTier)}` : ''}
                </div>
              </div>
            </div>

            <div className="grid grid-cols-3 gap-2 text-center text-[11px]">
              <div className="p-2 rounded-2xl bg-zinc-100/75">
                <div className="text-[10px] text-zinc-500 font-bold">
                  {t('ATQ / DEF / PS', 'ATK / DEF / HP')}
                </div>
                <div className="font-mono font-extrabold text-zinc-900">
                  {res.spread.effAtk} / {res.spread.effDef} / {res.spread.effHp}
                </div>
              </div>
              <div className="p-2 rounded-2xl bg-zinc-100/75">
                <div className="text-[10px] text-zinc-500 font-bold flex items-center justify-center gap-1">
                  <Coins className="w-3 h-3" /> {t('Polvos', 'Stardust')}
                </div>
                <div className="font-mono font-extrabold text-zinc-900">
                  {res.powerUpCost.stardust.toLocaleString(getDateLocale(lang))}
                </div>
              </div>
              <div className="p-2 rounded-2xl bg-zinc-100/75">
                <div className="text-[10px] text-zinc-500 font-bold">
                  {t('Caramelos', 'Candy')}
                </div>
                <div className="font-mono font-extrabold text-zinc-900">
                  {res.powerUpCost.candy}
                  {res.powerUpCost.xlCandy > 0 ? ` + ${res.powerUpCost.xlCandy} XL` : ''}
                </div>
              </div>
            </div>

            {(() => {
              const cardNick = formatPvpPokemonNickname(res.league, res.spread.rank, lang);
              const isCardCopied = copiedNick === cardNick;
              return (
                <button
                  type="button"
                  onClick={() => void copyPvpNickname(cardNick)}
                  className="w-full py-1.5 px-3 rounded-2xl bg-zinc-100/80 border border-zinc-200/70 text-[11px] font-bold text-zinc-700 flex items-center justify-between gap-2"
                >
                  <span className="font-mono font-extrabold text-zinc-900 truncate">
                    {cardNick}
                  </span>
                  <span className="inline-flex items-center gap-1 team-text font-extrabold shrink-0">
                    {isCardCopied ? <Check className="w-3.5 h-3.5" /> : <Copy className="w-3.5 h-3.5" />}
                    {isCardCopied ? t('Copiado', 'Copied') : t('Copiar mote', 'Copy nickname')}
                  </span>
                </button>
              );
            })()}
          </div>
        ))}
      </div>

      {/* Top 5 Ideal IV Spreads Comparison */}
      {primary && (
        <div className="soft-card rounded-3xl p-4 space-y-2">
          <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
            <Sparkles className="w-4 h-4 team-text" />
            {t(
              `Top 5 combinaciones ideales (${primary.name})`,
              `Top 5 ideal spreads (${primary.name})`
            )}
          </div>
          <div className="space-y-1">
            {primary.top5.map((row) => (
              <div
                key={`${row.atkIv}-${row.defIv}-${row.staIv}`}
                className="flex items-center justify-between text-xs px-3 py-1.5 rounded-xl bg-zinc-100/75 font-mono"
              >
                <span className="font-black team-text">#{row.rank}</span>
                <span className="font-bold text-zinc-900">
                  {row.atkIv}/{row.defIv}/{row.staIv}
                </span>
                <span className="text-zinc-500">
                  {t('PC', 'CP')} {row.cp} · {t('Nv.', 'Lv.')}
                  {row.level}
                </span>
                <span className="font-bold text-emerald-600">{row.statProductPct}%</span>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

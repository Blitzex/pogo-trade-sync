import React, { useMemo, useState } from 'react';
import { Search, Swords, Sparkles, Coins, Award } from 'lucide-react';
import { POKEDEX, POKEDEX_BY_ID, formatDexNumber } from '../../data/pokedex';
import { getFormVariantsForDex } from '../../data/pokemonCombatStats';
import { normalizeToken } from '../../data/vivillon';
import { CreatureAvatar } from '../../components/CreatureAvatar';
import { translateEventText } from '../../i18n/dynamicTranslator';
import { useI18n } from '../../i18n/useI18n';
import {
  PVP_IV_FLOORS,
  PVP_LEAGUES,
  evaluateEvolutionFamilyPvp,
  type PvpLeagueId,
  type PvpLevelCap,
} from './pvpRankEngine';

const PVP_LEAGUE_SHORT_EN: Record<PvpLeagueId, string> = {
  little: 'Little',
  great: 'Great',
  ultra: 'Ultra',
  master: 'Master',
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

function translateFormLabel(label: string, isEn: boolean): string {
  if (!isEn || !label) return label;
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

export const PvpEvaluatorPanel: React.FC = () => {
  const { isEn, t } = useI18n();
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

  const selectedSpecies = POKEDEX_BY_ID.get(dexId);
  const formVariants = useMemo(() => getFormVariantsForDex(dexId), [dexId]);

  const searchResults = useMemo(() => {
    const q = normalizeToken(search);
    if (!q) return [];
    return POKEDEX.filter(
      (p) =>
        normalizeToken(p.name).includes(q) ||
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

  return (
    <div className="space-y-3.5">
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
                #{formatDexNumber(p.id)} {p.name}
              </button>
            ))}
          </div>
        )}

        {/* Active species pill + optional form selector */}
        <div className="flex items-center gap-3 p-2.5 rounded-2xl bg-zinc-100/75">
          <CreatureAvatar dexId={dexId} name={selectedSpecies?.name ?? ''} size="md" />
          <div className="min-w-0 flex-1">
            <div className="text-sm font-black text-zinc-900 truncate">
              #{formatDexNumber(dexId)} {selectedSpecies?.name}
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
                    {translateFormLabel(fv.label, isEn)}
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
              {isEn ? PVP_LEAGUE_SHORT_EN[l.id] : l.shortLabel}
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
                aria-label={isEn ? `${label} IV` : `IV ${label}`}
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
                  {isEn ? (PVP_IV_FLOOR_EN[opt.floor] ?? opt.label) : opt.label}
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

              <div className="text-right shrink-0">
                <span
                  data-testid={`pvp-rank-${res.dexId}`}
                  className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-full border text-xs font-black font-mono ${rankBadgeColor(
                    res.spread.rank
                  )}`}
                >
                  <Award className="w-3.5 h-3.5" />
                  #{res.spread.rank}
                </span>
                <div className="text-[11px] font-mono font-bold text-zinc-500 mt-0.5">
                  {res.spread.statProductPct}% {t('prod.', 'stat prod.')}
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
                  {res.powerUpCost.stardust.toLocaleString(isEn ? 'en-US' : 'es-ES')}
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

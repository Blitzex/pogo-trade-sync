import React, { useEffect, useMemo, useState } from 'react';
import { Search, ShieldAlert, CloudSun, Flame } from 'lucide-react';
import {
  POKEDEX,
  POKEDEX_BY_ID,
  formatDexNumber,
  getLocalizedSpeciesName,
  getLocalizedSpeciesNameById,
} from '../../data/pokedex';
import { getFormVariantsForDex } from '../../data/pokemonCombatStats';
import { normalizeToken } from '../../data/vivillon';
import { CreatureAvatar } from '../../components/CreatureAvatar';
import { translateEventText, translateFormVariantLabel, translatePokemonTypeName } from '../../i18n/dynamicTranslator';
import { useI18n } from '../../i18n/useI18n';
import { TYPE_LABELS_ES, analyzeRaidBoss } from './raidEngine';
import {
  getLiveFeaturedRaidBosses,
  subscribeDataCatalogUpdates,
} from '../../services/dataCatalogService';

const POPULAR_BOSSES = [150, 384, 383, 382, 483, 484, 487, 645, 646, 800, 888];

function translateBossOrFormLabel(label: string, lang: 'es' | 'en' | 'ja'): string {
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
    .replace(/^Basculegion Hembra$/i, 'Basculegion Female')
    .replace(/\bOscuro\b/gi, 'Shadow')
    .replace(/\bOscura\b/gi, 'Shadow');
}

function translateBossTier(tier: string, lang: 'es' | 'en' | 'ja'): string {
  if (lang === 'es' || !tier) return tier;
  if (lang === 'ja') {
    return translateEventText(tier, 'ja')
      .replace(/\bMegaincursi[oó]n\b/gi, 'メガ')
      .replace(/\bOscura\b/gi, 'シャドウ')
      .replace(/\bOscuro\b/gi, 'シャドウ')
      .replace(/\bMega\b/gi, 'メガ')
      .replace(/\bShadow\b/gi, 'シャドウ');
  }
  return translateEventText(tier, 'en')
    .replace(/\bMegaincursi[oó]n\b/gi, 'Mega')
    .replace(/\bOscura\b/gi, 'Shadow')
    .replace(/\bOscuro\b/gi, 'Shadow');
}

export const RaidCheatsheetPanel: React.FC = () => {
  const { lang, t } = useI18n();
  const [dexId, setDexId] = useState<number>(384); // Rayquaza
  const [formId, setFormId] = useState<string>('');
  const [search, setSearch] = useState('');
  const [catalogTick, setCatalogTick] = useState(0);

  useEffect(() => subscribeDataCatalogUpdates(() => setCatalogTick((n) => n + 1)), []);

  const liveRaidBosses = useMemo(() => {
    void catalogTick;
    return getLiveFeaturedRaidBosses();
  }, [catalogTick]);

  const formVariants = useMemo(() => {
    void catalogTick;
    return getFormVariantsForDex(dexId);
  }, [dexId, catalogTick]);
  const analysis = useMemo(() => {
    void catalogTick;
    return analyzeRaidBoss(dexId, formId || undefined);
  }, [dexId, formId, catalogTick]);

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

  const selectBoss = (id: number) => {
    setDexId(id);
    setFormId('');
    setSearch('');
  };

  return (
    <div className="space-y-3.5">
      <div className="soft-card rounded-3xl p-4 space-y-3">
        <div className="flex items-center gap-2">
          <div className="w-9 h-9 rounded-2xl bg-rose-500/20 text-rose-400 flex items-center justify-center shrink-0">
            <Flame className="w-5 h-5" />
          </div>
          <div>
            <div className="text-sm font-black text-zinc-900">
              {t('Chuleta de Incursiones', 'Raid Cheatsheet')}
            </div>
            <div className="text-[11px] text-zinc-500">
              {t(
                'PC exacto de 100% (Nv. 20 / Nv. 25 clima) y debilidades por tipo',
                'Exact 100% CP (Lv. 20 / Lv. 25 weather) & type weaknesses'
              )}
            </div>
          </div>
        </div>

        {/* Search */}
        <div className="relative">
          <Search className="w-4 h-4 text-zinc-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder={t(
              'Buscar jefe de incursión (ej: Rayquaza, Mewtwo, Necrozma...)',
              'Search raid boss (e.g. Rayquaza, Mewtwo, Necrozma...)'
            )}
            className="w-full pl-10 pr-4 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900 placeholder:text-zinc-400"
          />
        </div>

        {searchResults.length > 0 && (
          <div className="flex flex-wrap gap-1.5">
            {searchResults.map((p) => (
              <button
                key={p.id}
                type="button"
                onClick={() => selectBoss(p.id)}
                className="px-3 py-1 rounded-full bg-zinc-100 text-xs font-semibold text-zinc-800"
              >
                #{formatDexNumber(p.id)} {getLocalizedSpeciesName(p, lang)}
              </button>
            ))}
          </div>
        )}

        {/* Active Rotating Raid Bosses (auto-updated via DataCatalogService) */}
        {liveRaidBosses.length > 0 && (
          <div className="space-y-1">
            <div className="text-[10px] font-extrabold uppercase tracking-wider text-rose-500">
              {t('En incursiones ahora', 'Currently in raids')}
            </div>
            <div className="flex items-center gap-1.5 overflow-x-auto no-scrollbar pb-0.5">
              {liveRaidBosses.map((boss) => {
                const sp = POKEDEX_BY_ID.get(boss.dexId);
                const active = dexId === boss.dexId && (formId || '') === (boss.formId || '');
                return (
                  <button
                    key={`${boss.dexId}-${boss.formId ?? ''}`}
                    type="button"
                    onClick={() => {
                      setDexId(boss.dexId);
                      setFormId(boss.formId ?? '');
                      setSearch('');
                    }}
                    className={`shrink-0 px-3 py-1 rounded-full text-[11px] font-bold border ${
                      active
                        ? 'team-pill-active'
                        : 'bg-rose-500/10 border-rose-500/30 text-rose-600'
                    }`}
                  >
                    {boss.tier ? `${translateBossTier(boss.tier, lang)} ` : ''}
                    {boss.label && lang !== 'ja'
                      ? translateBossOrFormLabel(boss.label, lang)
                      : getLocalizedSpeciesNameById(boss.dexId, lang, sp?.name)}
                  </button>
                );
              })}
            </div>
          </div>
        )}

        {/* Quick Popular Legendaries */}
        <div className="flex items-center gap-1.5 overflow-x-auto no-scrollbar pb-0.5">
          {POPULAR_BOSSES.map((id) => {
            const p = POKEDEX_BY_ID.get(id);
            return (
              <button
                key={id}
                type="button"
                onClick={() => selectBoss(id)}
                className={`shrink-0 px-3 py-1 rounded-full text-[11px] font-bold border ${
                  dexId === id
                    ? 'team-pill-active'
                    : 'bg-zinc-100 border-transparent text-zinc-600'
                }`}
              >
                {getLocalizedSpeciesNameById(id, lang, p?.name)}
              </button>
            );
          })}
        </div>
      </div>

      {analysis && (
        <div className="soft-card rounded-3xl p-4 space-y-3.5">
          <div className="flex items-center gap-3">
            <CreatureAvatar
              dexId={analysis.dexId}
              name={getLocalizedSpeciesNameById(analysis.dexId, lang, analysis.name)}
              size="lg"
            />
            <div className="min-w-0 flex-1">
              <div className="text-base font-black text-zinc-900 truncate">
                #{formatDexNumber(analysis.dexId)}{' '}
                {getLocalizedSpeciesNameById(analysis.dexId, lang, analysis.name)}
              </div>
              <div className="flex flex-wrap gap-1 mt-1">
                {analysis.types.map((typeId) => (
                  <span
                    key={typeId}
                    className="px-2.5 py-0.5 rounded-full bg-zinc-100 text-[11px] font-bold text-zinc-700"
                  >
                    {translatePokemonTypeName(TYPE_LABELS_ES[typeId], lang)}
                  </span>
                ))}
              </div>
            </div>
          </div>

          {formVariants.length > 0 && (
            <div className="flex flex-wrap gap-1.5">
              <button
                type="button"
                onClick={() => setFormId('')}
                className={`px-3 py-1 rounded-full text-xs font-bold border ${
                  formId === ''
                    ? 'team-pill-active'
                    : 'bg-zinc-100 border-transparent text-zinc-600'
                }`}
              >
                {t('Forma normal', 'Standard form')}
              </button>
              {formVariants.map((fv) => (
                <button
                  key={fv.formId}
                  type="button"
                  onClick={() => setFormId(fv.formId)}
                  className={`px-3 py-1 rounded-full text-xs font-bold border ${
                    formId === fv.formId
                      ? 'team-pill-active'
                      : 'bg-zinc-100 border-transparent text-zinc-600'
                  }`}
                >
                  {translateBossOrFormLabel(fv.label, lang)}
                </button>
              ))}
            </div>
          )}

          {/* Lv 20 & Lv 25 Exact CP Grid */}
          <div className="grid grid-cols-2 gap-2.5">
            <div className="p-3.5 rounded-2xl bg-indigo-500/15 border border-indigo-500/35 space-y-1">
              <div className="text-[10px] font-extrabold uppercase tracking-wider text-indigo-400">
                {t('Nivel 20 (Normal)', 'Level 20 (Normal)')}
              </div>
              <div
                data-testid="raid-lv20-hundo"
                className="text-xl font-black font-mono text-zinc-900"
              >
                {analysis.lv20HundoCp}{' '}
                <span className="text-xs text-emerald-400 font-bold">100%</span>
              </div>
              <div className="text-[11px] font-mono text-zinc-500">
                {t('Mín (10/10/10):', 'Min (10/10/10):')} {analysis.lv20MinCp}
              </div>
            </div>

            <div className="p-3.5 rounded-2xl bg-amber-500/15 border border-amber-500/35 space-y-1">
              <div className="text-[10px] font-extrabold uppercase tracking-wider text-amber-400 flex items-center gap-1">
                <CloudSun className="w-3.5 h-3.5" />
                {t('Nivel 25 (Clima)', 'Level 25 (Weather Boost)')}
              </div>
              <div
                data-testid="raid-lv25-hundo"
                className="text-xl font-black font-mono text-zinc-900"
              >
                {analysis.lv25HundoCp}{' '}
                <span className="text-xs text-emerald-400 font-bold">100%</span>
              </div>
              <div className="text-[11px] font-mono text-zinc-500">
                {t('Mín (10/10/10):', 'Min (10/10/10):')} {analysis.lv25MinCp}
              </div>
            </div>
          </div>

          {/* Weaknesses */}
          <div className="space-y-2 pt-1">
            {analysis.doubleWeaknesses.length > 0 && (
              <div className="space-y-1">
                <div className="text-[11px] font-extrabold text-rose-400 flex items-center gap-1">
                  <ShieldAlert className="w-3.5 h-3.5" />
                  {t(
                    'Doble debilidad (×2,56 · Prioridad máxima)',
                    'Double weakness (×2.56 · Top priority)'
                  )}
                </div>
                <div className="flex flex-wrap gap-1.5">
                  {analysis.doubleWeaknesses.map((typeId) => (
                    <span
                      key={typeId}
                      className="px-3 py-1 rounded-full bg-rose-500/20 border border-rose-500/45 text-rose-300 text-xs font-extrabold"
                    >
                      {translatePokemonTypeName(TYPE_LABELS_ES[typeId], lang)}{' '}
                      {t('×2,56', '×2.56')}
                    </span>
                  ))}
                </div>
              </div>
            )}

            {analysis.weaknesses.length > 0 && (
              <div className="space-y-1">
                <div className="text-[11px] font-extrabold text-amber-400">
                  {t('Debilidades (×1,6)', 'Weaknesses (×1.6)')}
                </div>
                <div className="flex flex-wrap gap-1.5">
                  {analysis.weaknesses.map((typeId) => (
                    <span
                      key={typeId}
                      className="px-2.5 py-1 rounded-full bg-amber-500/15 border border-amber-500/35 text-amber-300 text-xs font-bold"
                    >
                      {translatePokemonTypeName(TYPE_LABELS_ES[typeId], lang)}
                    </span>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  );
};

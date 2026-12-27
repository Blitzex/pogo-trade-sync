import React, { useMemo, useState } from 'react';
import { Plus, X, AlertTriangle, ChevronDown, ChevronUp, CheckCircle2, XCircle } from 'lucide-react';
import {
  BUILT_IN_FILTERS,
  analyzeFilter,
  evaluatePogoSearch,
  serializePogoFilter,
  type FilterAnalysisWarning,
  type FilterConfig,
  type SimulatedPokemon,
} from '../engine/pogoFilterEngine';
import { normalizeToken } from '../data/vivillon';
import { useI18n } from '../i18n/useI18n';

interface TagsAndFiltersPanelProps {
  config: FilterConfig;
  readOnly: boolean;
  viewingOwnerName?: string;
  unknownItemsCount?: number;
  onOpenUnknownResolver?: () => void;
  onChange: (next: FilterConfig, changeSummary: string) => void;
  onChangeOwnCustomTags?: (nextCustomTags: string[], changeSummary: string) => void;
}

export const TagsAndFiltersPanel: React.FC<TagsAndFiltersPanelProps> = ({
  config,
  readOnly,
  viewingOwnerName,
  unknownItemsCount = 0,
  onOpenUnknownResolver,
  onChange,
  onChangeOwnCustomTags,
}) => {
  const { lang, isEn, t } = useI18n();
  const [newTag, setNewTag] = useState('');
  const [showSim, setShowSim] = useState(false);
  const [testDex, setTestDex] = useState('664');
  const [testNickname, setTestNickname] = useState(() =>
    lang === 'ja' ? 'はなぞの' : isEn ? 'Meadow' : 'Floral'
  );
  const [testTags, setTestTags] = useState('');

  const simulatorPresets = useMemo<{ label: string; mon: SimulatedPokemon }[]>(
    () => [
      {
        label:
          lang === 'ja'
            ? 'コフキムシ「はなぞの」'
            : isEn
              ? 'Scatterbug "Meadow"'
              : 'Scatterbug "Floral"',
        mon: {
          dex: 664,
          nickname: lang === 'ja' ? 'はなぞの' : isEn ? 'Meadow' : 'Floral',
        },
      },
      {
        label: lang === 'ja' ? 'カモネギ (083)' : 'Farfetch’d (083)',
        mon: { dex: 83 },
      },
      {
        label: lang === 'ja' ? '色違いライチュウ' : isEn ? 'Shiny Raichu' : 'Raichu Shiny',
        mon: { dex: 26, shiny: true },
      },
      {
        label: lang === 'ja' ? 'ニョロモ 100%' : 'Poliwag 100%',
        mon: { dex: 60, iv100: true },
      },
    ],
    [lang, isEn]
  );

  const warnings = useMemo(() => analyzeFilter(config), [config]);
  const generatedCode = useMemo(
    () => serializePogoFilter(config, { language: lang }),
    [config, lang]
  );

  const localizeWarning = (w: FilterAnalysisWarning): string => {
    if (lang === 'es') return w.message;
    const excludedCount = Object.keys(config.excludedVivillon).length;
    if (lang === 'ja') {
      switch (w.code) {
        case 'ORPHAN_VIVILLON_EXCLUSIONS':
          return `ビビヨン模様が${excludedCount}件除外されていますが、コフキムシ系 (664–666) はリストにありません。`;
        case 'ALL_VIVILLON_OBTAINED':
          return '全20種のビビヨン模様が除外済みです！664・665・666をリストから外せます。';
        case 'CONFLICT_SHINY':
          return '競合：「色違い」と「!色違い」が同時に有効なため、0件になります。';
        case 'CONFLICT_COSTUME':
          return '競合：「とくべつ」と「!とくべつ」が同時に有効なため、0件になります。';
        default:
          return w.message;
      }
    }
    switch (w.code) {
      case 'ORPHAN_VIVILLON_EXCLUSIONS':
        return `You have ${excludedCount} Vivillon pattern${excludedCount === 1 ? '' : 's'} excluded, but Scatterbug/Spewpa/Vivillon (664–666) are no longer on your list.`;
      case 'ALL_VIVILLON_OBTAINED':
        return 'You have all 20 Vivillon patterns excluded! You can remove 664, 665, and 666 from your list.';
      case 'CONFLICT_SHINY':
        return 'Conflict: both "shiny" and "!shiny" are active at the same time, which will return 0 Pokémon.';
      case 'CONFLICT_COSTUME':
        return 'Conflict: both "costume" and "!costume" are active at the same time, which will return 0 Pokémon.';
      default:
        return w.message;
    }
  };

  const activeBuiltIns = useMemo(
    () => new Set(config.builtInFilters.map(normalizeToken)),
    [config.builtInFilters]
  );

  const toggleBuiltIn = (token: string) => {
    if (readOnly) return;
    const norm = normalizeToken(token);
    const has = activeBuiltIns.has(norm);
    const next = has
      ? config.builtInFilters.filter((f) => normalizeToken(f) !== norm)
      : [...config.builtInFilters, token];
    onChange(
      { ...config, builtInFilters: next },
      has
        ? t(`Desactivado filtro ${token}`, `Disabled filter ${token}`)
        : t(`Activado filtro ${token}`, `Enabled filter ${token}`)
    );
  };

  const canEditPersonalTags = !readOnly || Boolean(onChangeOwnCustomTags);

  const addCustomTag = (e: React.FormEvent) => {
    e.preventDefault();
    if (!canEditPersonalTags) return;
    const clean = newTag.replace(/^!+/, '').trim();
    if (!clean) return;
    if (config.customTags.some((tag) => normalizeToken(tag) === normalizeToken(clean))) {
      setNewTag('');
      return;
    }
    const nextTags = [...config.customTags, clean];
    if (readOnly && onChangeOwnCustomTags) {
      onChangeOwnCustomTags(
        nextTags,
        t(`Añadida etiqueta personal !${clean}`, `Added personal tag !${clean}`)
      );
    } else {
      onChange(
        { ...config, customTags: nextTags },
        t(`Añadida etiqueta !${clean}`, `Added tag !${clean}`)
      );
    }
    setNewTag('');
  };

  const removeCustomTag = (tag: string) => {
    if (!canEditPersonalTags) return;
    const nextTags = config.customTags.filter((item) => item !== tag);
    if (readOnly && onChangeOwnCustomTags) {
      onChangeOwnCustomTags(
        nextTags,
        t(`Quitada etiqueta personal !${tag}`, `Removed personal tag !${tag}`)
      );
    } else {
      onChange(
        { ...config, customTags: nextTags },
        t(`Quitada etiqueta !${tag}`, `Removed tag !${tag}`)
      );
    }
  };

  const simResult = useMemo(() => {
    const mon: SimulatedPokemon = {
      dex: parseInt(testDex, 10) || 1,
      nickname: testNickname.trim() || undefined,
      tags: testTags
        .split(',')
        .map((t) => t.trim())
        .filter(Boolean),
    };
    return evaluatePogoSearch(generatedCode, mon);
  }, [generatedCode, testDex, testNickname, testTags]);

  return (
    <div className="space-y-3">
      {!readOnly && unknownItemsCount > 0 && onOpenUnknownResolver && (
        <div className="p-3.5 rounded-3xl bg-amber-500/15 border border-amber-500/35 flex items-center justify-between gap-3">
          <div className="flex items-start gap-2 text-xs text-amber-800 min-w-0">
            <AlertTriangle className="w-4 h-4 text-amber-500 shrink-0 mt-0.5" />
            <span>
              {lang === 'ja' ? (
                <>
                  現在のコードに<strong>未認識の項目が{unknownItemsCount}件</strong>あります。
                </>
              ) : isEn ? (
                <>
                  There {unknownItemsCount === 1 ? 'is' : 'are'}{' '}
                  <strong>
                    {unknownItemsCount} unrecognized item{unknownItemsCount === 1 ? '' : 's'}
                  </strong>{' '}
                  in your current code.
                </>
              ) : (
                <>
                  Hay{' '}
                  <strong>
                    {unknownItemsCount} elemento{unknownItemsCount === 1 ? '' : 's'} sin reconocer
                  </strong>{' '}
                  en tu código actual.
                </>
              )}
            </span>
          </div>
          <button
            type="button"
            onClick={onOpenUnknownResolver}
            className="px-3 py-1.5 rounded-full bg-amber-500 text-zinc-950 font-bold text-[11px] shrink-0"
          >
            {t('Revisar', 'Review')}
          </button>
        </div>
      )}

      {warnings.length > 0 && (
        <div className="p-3.5 rounded-3xl bg-amber-50 border border-amber-200 space-y-1">
          {warnings.map((w, idx) => (
            <div key={idx} className="text-xs text-amber-900 flex items-start gap-2">
              <AlertTriangle className="w-3.5 h-3.5 text-amber-600 shrink-0 mt-0.5" />
              <span>{localizeWarning(w)}</span>
            </div>
          ))}
        </div>
      )}

      <div className="soft-card rounded-3xl p-4 space-y-3">
        <div className="text-xs font-extrabold text-zinc-900">
          {t('Filtros excluidos del código', 'Excluded code filters')}
        </div>
        <div className="flex flex-wrap gap-1.5">
          {BUILT_IN_FILTERS.map((f) => {
            const active = activeBuiltIns.has(normalizeToken(f.token));
            return (
              <button
                key={f.token}
                type="button"
                disabled={readOnly}
                title={
                  lang === 'ja'
                    ? (f.jaDescription ?? f.enDescription ?? f.description)
                    : isEn
                      ? (f.enDescription ?? f.description)
                      : f.description
                }
                onClick={() => toggleBuiltIn(f.token)}
                className={`px-3 py-1.5 rounded-full text-xs font-semibold border transition ${
                  active
                    ? 'team-pill-active'
                    : 'bg-zinc-50 border-zinc-200 text-zinc-600'
                }`}
              >
                {lang === 'ja'
                  ? (f.jaLabel ?? f.enLabel ?? f.label)
                  : isEn
                    ? (f.enLabel ?? f.label)
                    : f.label}
              </button>
            );
          })}
        </div>
      </div>

      <div className="soft-card rounded-3xl p-4 space-y-3">
        <div className="space-y-1">
          <div className="flex items-center justify-between gap-2">
            <div className="text-xs font-extrabold text-zinc-900">
              {t(
                `Tus etiquetas excluidas (${config.customTags.length})`,
                `Your excluded tags (${config.customTags.length})`
              )}
            </div>
            <span className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-600 text-[9.5px] font-bold">
              {t('Solo para ti', 'Private to you')}
            </span>
          </div>
          <p className="text-[10.5px] text-zinc-500 leading-snug">
            {viewingOwnerName
              ? t(
                  `Se añadirán automáticamente tus !etiqueta al copiar el código de ${viewingOwnerName}. Cada entrenador usa solo las suyas al buscar en su juego.`,
                  `Your !tags will be appended automatically when copying ${viewingOwnerName}'s code. Each trainer only uses their own tags in-game.`
                )
              : t(
                  'Se añaden como !etiqueta al copiar tu código, el de un amigo y al limpiar tu inventario. Nunca se comparten con los demás.',
                  'Appended as !tag when copying your code, a friend’s code, or cleaning your storage. Never shared with others.'
                )}
          </p>
        </div>

        {canEditPersonalTags && (
          <form onSubmit={addCustomTag} className="flex gap-2">
            <input
              type="text"
              value={newTag}
              onChange={(e) => setNewTag(e.target.value)}
              placeholder={t(
                'Ej: pvp, intercambio, favorito...',
                'e.g. pvp, trade, favorite...'
              )}
              className="flex-1 px-3.5 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900 focus:outline-none focus:ring-2 focus:ring-zinc-300"
            />
            <button
              type="submit"
              className="px-4 py-2 rounded-full team-btn font-bold text-xs flex items-center gap-1"
            >
              <Plus className="w-3.5 h-3.5" />
              {t('Añadir', 'Add')}
            </button>
          </form>
        )}

        <div className="flex flex-wrap gap-1.5">
          {config.customTags.length === 0 ? (
            <span className="text-xs text-zinc-400">
              {t('Sin etiquetas personalizadas.', 'No custom tags yet.')}
            </span>
          ) : (
            config.customTags.map((tag) => {
              const isRawClause = tag.startsWith('=');
              const display = isRawClause ? tag.slice(1) : `!${tag}`;
              return (
                <span
                  key={tag}
                  className="inline-flex items-center gap-1 px-3 py-1 rounded-full bg-zinc-100 text-xs font-mono font-semibold text-zinc-800"
                >
                  {display}
                  {canEditPersonalTags && (
                    <button
                      type="button"
                      aria-label={t(`Quitar etiqueta ${display}`, `Remove tag ${display}`)}
                      onClick={() => removeCustomTag(tag)}
                      className="text-zinc-400 hover:text-rose-500"
                    >
                      <X className="w-3 h-3" />
                    </button>
                  )}
                </span>
              );
            })
          )}
        </div>
      </div>

      <div className="soft-card rounded-3xl overflow-hidden">
        <button
          type="button"
          onClick={() => setShowSim((v) => !v)}
          className="w-full px-4 py-3 flex items-center justify-between text-xs font-bold text-zinc-700"
        >
          <span>{t('Probar código con un Pokémon', 'Test code against a Pokémon')}</span>
          {showSim ? (
            <ChevronUp className="w-4 h-4 text-zinc-400" />
          ) : (
            <ChevronDown className="w-4 h-4 text-zinc-400" />
          )}
        </button>

        {showSim && (
          <div className="px-4 pb-4 pt-2 border-t border-zinc-100 space-y-2.5">
            <div className="flex flex-wrap gap-1.5">
              {simulatorPresets.map((p) => (
                <button
                  key={p.label}
                  type="button"
                  onClick={() => {
                    setTestDex(String(p.mon.dexId ?? p.mon.dex ?? 25));
                    setTestNickname(p.mon.nickname ?? '');
                    setTestTags((p.mon.tags ?? []).join(','));
                  }}
                  className="px-2.5 py-1 rounded-full bg-zinc-100 text-[11px] font-medium text-zinc-700"
                >
                  {p.label}
                </button>
              ))}
            </div>

            <div className="grid grid-cols-3 gap-2">
              <input
                type="number"
                value={testDex}
                onChange={(e) => setTestDex(e.target.value)}
                placeholder={t('# Dex', 'Dex #')}
                className="px-3 py-1.5 rounded-full bg-zinc-100 text-xs font-mono text-zinc-900"
              />
              <input
                type="text"
                value={testNickname}
                onChange={(e) => setTestNickname(e.target.value)}
                placeholder={t('Apodo', 'Nickname')}
                className="px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900"
              />
              <input
                type="text"
                value={testTags}
                onChange={(e) => setTestTags(e.target.value)}
                placeholder={t('Etiquetas', 'Tags')}
                className="px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900"
              />
            </div>

            <div
              className={`px-3.5 py-2 rounded-2xl border text-xs font-semibold flex items-center gap-2 ${
                simResult
                  ? 'bg-emerald-50 border-emerald-200 text-emerald-800'
                  : 'bg-zinc-50 border-zinc-200 text-zinc-500'
              }`}
            >
              {simResult ? (
                <CheckCircle2 className="w-4 h-4 shrink-0" />
              ) : (
                <XCircle className="w-4 h-4 shrink-0" />
              )}
              {simResult
                ? t('Aparece en Pokémon GO', 'Matches in Pokémon GO')
                : t('Queda excluido del buscador', 'Excluded from search')}
            </div>
          </div>
        )}
      </div>
    </div>
  );
};

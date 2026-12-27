import React, { useEffect, useMemo, useState } from 'react';
import {
  AlertTriangle,
  Check,
  Search,
  Sparkles,
  Tag,
  Trash2,
  X,
  ShieldCheck,
} from 'lucide-react';
import { EVOLUTION_CHAINS, POKEDEX, POKEDEX_BY_ID, formatDexNumber } from '../data/pokedex';
import {
  VIVILLON_PATTERNS,
  getVivillonLocalizedName,
  getVivillonLocalizedTag,
  normalizeToken,
} from '../data/vivillon';
import { BUILT_IN_FILTERS } from '../engine/pogoFilterEngine';
import type {
  UnknownCodeItem,
  UnknownTokenResolution,
  UnknownTokenSuggestion,
} from '../engine/unknownTokenEngine';
import { tr, useI18n } from '../i18n/useI18n';
import type { AppLanguage } from '../types/appTypes';

interface UnknownCodeResolverModalProps {
  open: boolean;
  contextLabel: string;
  isNewImport: boolean;
  items: UnknownCodeItem[];
  onApply: (resolutions: Record<string, UnknownTokenResolution>) => void;
  onCancel: () => void;
}

function defaultResolutionForItem(item: UnknownCodeItem): UnknownTokenResolution {
  const first = item.suggestions[0];
  if (first) {
    if (
      (first.kind === 'pokemon' ||
        first.kind === 'pokemon_family' ||
        first.kind === 'dex_range' ||
        first.kind === 'expand_region') &&
      first.dexIds?.length
    ) {
      return { action: 'convert_to_dex', dexIds: first.dexIds, notes: item.notes };
    }
    if (
      (first.kind === 'mark_pokemon_obtained' || first.kind === 'mark_family_obtained') &&
      first.dexIds?.length
    ) {
      // Auto-select exact matches or unambiguous single-candidate partials; for ambiguous multi-candidate partials let the user verify
      if (item.source === 'negated_pokemon' || item.suggestions.length === 1) {
        return { action: 'mark_obtained', dexIds: first.dexIds };
      }
      return { action: 'mark_obtained', dexIds: first.dexIds };
    }
    if (first.kind === 'built_in_filter' && first.builtInToken) {
      return { action: 'convert_to_built_in', builtInToken: first.builtInToken };
    }
    if (first.kind === 'vivillon' && first.vivillonId && first.vivillonTag) {
      return {
        action: 'convert_to_vivillon',
        vivillonId: first.vivillonId,
        vivillonTag: first.vivillonTag,
      };
    }
  }
  if (item.source === 'out_of_range_dex' || item.source === 'orphan_comment') {
    return { action: 'delete' };
  }
  return { action: 'keep' };
}

function resolutionFromSuggestion(
  sug: UnknownTokenSuggestion,
  notes: string[]
): UnknownTokenResolution | null {
  if (
    (sug.kind === 'pokemon' ||
      sug.kind === 'pokemon_family' ||
      sug.kind === 'dex_range' ||
      sug.kind === 'expand_region') &&
    sug.dexIds?.length
  ) {
    return { action: 'convert_to_dex', dexIds: sug.dexIds, notes };
  }
  if (
    (sug.kind === 'mark_pokemon_obtained' || sug.kind === 'mark_family_obtained') &&
    sug.dexIds?.length
  ) {
    return { action: 'mark_obtained', dexIds: sug.dexIds };
  }
  if (sug.kind === 'built_in_filter' && sug.builtInToken) {
    return { action: 'convert_to_built_in', builtInToken: sug.builtInToken };
  }
  if (sug.kind === 'vivillon' && sug.vivillonId && sug.vivillonTag) {
    return {
      action: 'convert_to_vivillon',
      vivillonId: sug.vivillonId,
      vivillonTag: sug.vivillonTag,
    };
  }
  return null;
}

function isSameResolution(a: UnknownTokenResolution | undefined, b: UnknownTokenResolution): boolean {
  if (!a || a.action !== b.action) return false;
  if (a.action === 'convert_to_dex' && b.action === 'convert_to_dex') {
    return a.dexIds.join(',') === b.dexIds.join(',');
  }
  if (a.action === 'mark_obtained' && b.action === 'mark_obtained') {
    return a.dexIds.join(',') === b.dexIds.join(',');
  }
  if (a.action === 'convert_to_built_in' && b.action === 'convert_to_built_in') {
    return a.builtInToken === b.builtInToken;
  }
  if (a.action === 'convert_to_vivillon' && b.action === 'convert_to_vivillon') {
    return a.vivillonId === b.vivillonId;
  }
  if (a.action === 'convert_to_excluded_tag' && b.action === 'convert_to_excluded_tag') {
    return normalizeToken(a.tag) === normalizeToken(b.tag);
  }
  return true;
}

function localizeUnknownReason(reason: string, lang: AppLanguage): string {
  if (lang === 'es') return reason;
  const exactMap: Record<string, string> = {
    'Número de Pokédex fuera de rango (solo existen del #001 al #1025).':
      'Pokédex number out of range (only #001 to #1025 exist).',
    'Nota "//..." sin ningún Pokémon delante al que asociarla.':
      'Note "//..." has no Pokémon before it to attach to.',
    'Región entera en la lista: puedes expandirla a sus Pokémon individuales en la Pokédex y quitar esta palabra del código.':
      'Whole region in list: you can expand it to its individual Pokémon in the Pokédex and remove this keyword from the code.',
    'Rango numérico sin expandir: no marca los Pokémon individuales en la Pokédex.':
      'Unexpanded number range: does not mark individual Pokémon in the Pokédex.',
    'Escrito por nombre (o nombre incompleto) en vez de número de Pokédex.':
      'Written by name (or partial name) instead of Pokédex number.',
    'Elemento en la lista de búsqueda que no corresponde a ningún número de Pokédex.':
      'Search list item that does not match any Pokédex number.',
    'Región entera tras "&": puedes expandir sus Pokémon en tu Pokédex y quitar la etiqueta de región del código.':
      'Whole region after "&": you can expand its Pokémon in your Pokédex and remove the region keyword from the code.',
    'Cláusula positiva tras "&" que la app no reconoce como filtro oficial.':
      'Positive clause after "&" not recognized as an official Pokémon GO filter.',
    'Parece un patrón de Vivillon con errata en lugar de una etiqueta propia.':
      'Looks like a misspelled Vivillon pattern rather than a custom tag.',
    'Parece un filtro oficial de Pokémon GO en inglés o con errata.':
      'Looks like an English or misspelled official Pokémon GO filter.',
    'Exclusión de línea evolutiva (+) ya obtenida: se quitará el Pokémon y todas sus evoluciones de tu lista y se limpiará esta etiqueta.':
      'Excluded evolution family (+) already obtained: removes this Pokémon and all its evolutions from your list and cleans up this tag.',
    'Exclusión de Pokémon ya obtenido: puedes marcarlo como obtenido en tu Pokédex y quitar esta etiqueta del código.':
      'Excluded Pokémon already obtained: you can mark it as obtained in your Pokédex and remove this tag from the code.',
  };
  if (exactMap[reason]) return tr(reason, exactMap[reason], lang);

  const partialPlusMatch = reason.match(/^Nombre incompleto con "\+" \(([^)]+)\):/);
  if (partialPlusMatch) {
    return lang === 'ja'
      ? `「+」付きの部分一致名 (${partialPlusMatch[1]})：該当するポケモンを選択すると進化系統全体が未所持リストから除外されます。`
      : `Partial name with "+" (${partialPlusMatch[1]}): choose which Pokémon it refers to and its entire evolution family will be removed from your missing list.`;
  }
  const partialMatch = reason.match(/^Parece el nombre incompleto de un Pokémon excluido \(([^)]+)\)\./);
  if (partialMatch) {
    return lang === 'ja'
      ? `除外されたポケモンの部分一致名 (${partialMatch[1]}) のようです。所持済みにしてコードを整理しますか？`
      : `Looks like a partial name of an excluded Pokémon (${partialMatch[1]}). Which one should be marked as obtained to clean up the code?`;
  }
  return reason;
}

function localizeSuggestionLabel(sug: UnknownTokenSuggestion, lang: AppLanguage): string {
  if (lang === 'es') return sug.label;

  if (sug.kind === 'expand_region') {
    const m = sug.label.match(/^Expandir región (.+?) \((\d+) Pokémon\) y quitar "(.+)"$/);
    if (m) {
      if (lang === 'ja') return `${m[1]}地方を展開 (${m[2]}匹) して「${m[3]}」を削除`;
      const regionName = m[1] === 'Teselia' ? 'Unova' : m[1];
      return `Expand ${regionName} region (${m[2]} Pokémon) & remove "${m[3]}"`;
    }
  }

  if (sug.kind === 'mark_family_obtained') {
    const m1 = sug.label.match(/^Familia (#\d+ .+?) obtenida \((.+)\)$/);
    if (m1) return lang === 'ja' ? `${m1[1]}系統を所持済みに (${m1[2]})` : `${m1[1]} family obtained (${m1[2]})`;
    const m2 = sug.label.match(/^Toda la familia de (.+?) obtenida \((.+)\)$/);
    if (m2) return lang === 'ja' ? `${m2[1]}進化系統すべて所持済みに (${m2[2]})` : `Entire ${m2[1]} family obtained (${m2[2]})`;
  }

  if (sug.kind === 'mark_pokemon_obtained') {
    const m1 = sug.label.match(/^Marcar (#\d+ .+?) como obtenido$/);
    if (m1) return lang === 'ja' ? `${m1[1]}を所持済みにする` : `Mark ${m1[1]} as obtained`;
    const m2 = sug.label.match(/^Solo (#\d+ .+?) como obtenido$/);
    if (m2) return lang === 'ja' ? `${m2[1]}のみ所持済みにする` : `Only ${m2[1]} as obtained`;
  }

  if (sug.kind === 'pokemon_family') {
    const m1 = sug.label.match(/^Toda la familia de (.+?) \((.+)\)$/);
    if (m1) return lang === 'ja' ? `${m1[1]}進化系統すべて (${m1[2]})` : `Entire ${m1[1]} family (${m1[2]})`;
    const m2 = sug.label.match(/^Familia de (.+?) \((\d+) Pokémon\)$/);
    if (m2) return lang === 'ja' ? `${m2[1]}進化系統 (${m2[2]}匹)` : `${m2[1]} family (${m2[2]} Pokémon)`;
  }

  if (sug.kind === 'dex_range') {
    const m = sug.label.match(/^Expandir a (\d+) Pokémon \((.+)\)$/);
    if (m) return lang === 'ja' ? `${m[1]}匹に展開 (${m[2]})` : `Expand to ${m[1]} Pokémon (${m[2]})`;
  }

  if (sug.kind === 'built_in_filter' && sug.builtInToken) {
    const def = BUILT_IN_FILTERS.find(
      (f) => normalizeToken(f.token) === normalizeToken(sug.builtInToken!)
    );
    if (lang === 'ja') {
      const jaLbl = def?.jaLabel ?? def?.enLabel;
      return jaLbl ? `公式フィルター「${sug.builtInToken}」(${jaLbl})` : `公式フィルター「${sug.builtInToken}」`;
    }
    if (def?.enLabel) {
      return `Official filter "${sug.builtInToken}" (${def.enLabel})`;
    }
    return `Official filter "${sug.builtInToken}"`;
  }

  if (sug.kind === 'vivillon' && sug.vivillonId) {
    const pat = VIVILLON_PATTERNS.find((v) => v.id === sug.vivillonId);
    if (pat) {
      const locTag = getVivillonLocalizedTag(pat.id, pat.defaultTag, lang);
      if (lang === 'ja') return `ビビヨン模様「${getVivillonLocalizedName(pat, 'ja')}」(!${locTag})`;
      return `Vivillon pattern "${getVivillonLocalizedName(pat, 'en')}" (!${locTag})`;
    }
  }

  return sug.label;
}

export const UnknownCodeResolverModal: React.FC<UnknownCodeResolverModalProps> = ({
  open,
  contextLabel,
  isNewImport,
  items,
  onApply,
  onCancel,
}) => {
  const { lang, t } = useI18n();
  const [resolutions, setResolutions] = useState<Record<string, UnknownTokenResolution>>({});
  const [manualSearchKey, setManualSearchKey] = useState<string | null>(null);
  const [manualQuery, setManualQuery] = useState('');

  useEffect(() => {
    if (!open) return;
    const initial: Record<string, UnknownTokenResolution> = {};
    for (const item of items) {
      initial[item.key] = defaultResolutionForItem(item);
    }
    setResolutions(initial);
    setManualSearchKey(null);
    setManualQuery('');
  }, [open, items]);

  const manualMatches = useMemo(() => {
    const q = normalizeToken(manualQuery);
    if (!q) return [];
    const numeric = /^\d+$/.test(q) ? parseInt(q, 10) : null;
    return POKEDEX.filter((p) => {
      if (numeric !== null) {
        return p.id === numeric || String(p.id).startsWith(q);
      }
      return normalizeToken(p.name).includes(q);
    }).slice(0, 6);
  }, [manualQuery]);

  if (!open || items.length === 0) return null;

  const setAllTo = (mode: 'keep' | 'delete') => {
    const next: Record<string, UnknownTokenResolution> = {};
    for (const item of items) {
      next[item.key] = { action: mode };
    }
    setResolutions(next);
  };

  return (
    <div
      className="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
      role="dialog"
      aria-modal="true"
      aria-label={t('Elementos no reconocidos en el código', 'Unrecognized items in code')}
    >
      <div className="w-full max-w-lg rounded-3xl overflow-hidden soft-card border shadow-2xl flex flex-col max-h-[88vh]">
        {/* Header */}
        <div className="px-5 pt-5 pb-3.5 border-b border-zinc-200/80 bg-amber-500/10 flex items-start justify-between gap-3">
          <div className="flex items-start gap-3 min-w-0">
            <div className="w-10 h-10 rounded-2xl bg-amber-500/20 text-amber-500 flex items-center justify-center shrink-0 mt-0.5">
              <AlertTriangle className="w-5 h-5" />
            </div>
            <div className="min-w-0">
              <div className="text-[11px] font-extrabold uppercase tracking-wider text-amber-500">
                {isNewImport
                  ? t('Revisión antes de importar', 'Review before importing')
                  : t('Revisión del código actual', 'Review current code')}
              </div>
              <h2 className="text-base font-black text-zinc-900 leading-tight mt-0.5">
                {t(
                  `${items.length} elemento${items.length === 1 ? '' : 's'} sin reconocer`,
                  `${items.length} unrecognized item${items.length === 1 ? '' : 's'}`
                )}
              </h2>
              <p className="text-[11px] text-zinc-500 mt-0.5">
                {contextLabel} · {t('Elige qué hacer con cada uno.', 'Choose what to do with each one.')}
              </p>
            </div>
          </div>
          <button
            type="button"
            onClick={onCancel}
            aria-label={t('Cerrar revisión', 'Close review')}
            className="p-2 rounded-full bg-zinc-200/80 text-zinc-600 shrink-0"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Quick bulk helpers when > 1 item */}
        {items.length > 1 && (
          <div className="px-4 py-2 border-b border-zinc-200/70 flex items-center justify-between gap-2 bg-zinc-100/50">
            <span className="text-[11px] font-semibold text-zinc-500">
              {t('Acción rápida:', 'Quick action:')}
            </span>
            <div className="flex items-center gap-1.5">
              <button
                type="button"
                onClick={() => setAllTo('keep')}
                className="px-2.5 py-1 rounded-full bg-zinc-200/80 hover:bg-zinc-200 text-[11px] font-semibold text-zinc-700"
              >
                {t('Mantener todos', 'Keep all')}
              </button>
              <button
                type="button"
                onClick={() => setAllTo('delete')}
                className="px-2.5 py-1 rounded-full bg-rose-500/15 hover:bg-rose-500/25 text-[11px] font-semibold text-rose-600"
              >
                {t('Eliminar todos', 'Delete all')}
              </button>
            </div>
          </div>
        )}

        {/* Per-item cards */}
        <div className="px-4 py-3.5 overflow-y-auto space-y-3">
          {items.map((item) => {
            const selected = resolutions[item.key];
            const cleanTagCandidate = item.displayToken.replace(/^[=!+/]+/, '').trim();
            const isManualOpen = manualSearchKey === item.key;

            const isNegatedPokemonItem =
              item.source === 'negated_pokemon' || item.source === 'negated_pokemon_partial';

            // Show badge when user manually picked a Pokémon that wasn't in auto-suggestions
            const manualPickedLabel =
              (selected?.action === 'convert_to_dex' || selected?.action === 'mark_obtained') &&
              !item.suggestions.some(
                (s) => s.dexIds && s.dexIds.join(',') === selected.dexIds.join(',')
              )
                ? selected.dexIds
                    .map((id) => {
                      const sp = POKEDEX_BY_ID.get(id);
                      return sp ? `#${formatDexNumber(id)} ${sp.name}` : `#${id}`;
                    })
                    .join(', ')
                : null;

            return (
              <div
                key={item.key}
                className="p-3.5 rounded-2xl bg-zinc-100/80 border border-zinc-200/80 space-y-2.5"
              >
                <div className="flex items-start justify-between gap-2">
                  <div className="min-w-0">
                    <span className="inline-block px-2.5 py-0.5 rounded-lg bg-zinc-900 text-amber-300 font-mono text-xs font-bold break-all">
                      {item.displayToken}
                    </span>
                    <p className="text-[11px] text-zinc-600 mt-1.5 leading-snug">
                      {localizeUnknownReason(item.reason, lang)}
                    </p>
                  </div>
                </div>

                {/* Action buttons */}
                <div className="flex flex-wrap gap-1.5">
                  {item.suggestions.map((sug, sIdx) => {
                    const targetRes = resolutionFromSuggestion(sug, item.notes);
                    if (!targetRes) return null;
                    const active = isSameResolution(selected, targetRes);
                    const localizedSugLabel = localizeSuggestionLabel(sug, lang);
                    return (
                      <button
                        key={sIdx}
                        type="button"
                        onClick={() => {
                          setResolutions((prev) => ({ ...prev, [item.key]: targetRes }));
                          if (isManualOpen) setManualSearchKey(null);
                        }}
                        className={`px-2.5 py-1.5 rounded-xl text-[11px] font-bold border flex items-center gap-1.5 transition ${
                          active
                            ? 'team-pill-active shadow-xs'
                            : 'bg-white/90 border-zinc-200 text-zinc-700 hover:bg-zinc-50'
                        }`}
                      >
                        <Sparkles className="w-3.5 h-3.5 shrink-0" />
                        <span>
                          {sug.kind === 'expand_region' ||
                          sug.kind === 'mark_pokemon_obtained' ||
                          sug.kind === 'mark_family_obtained' ||
                          (lang !== 'es' && sug.kind === 'dex_range')
                            ? localizedSugLabel
                            : lang === 'ja'
                              ? `${localizedSugLabel}に変換`
                              : t(
                                  `Convertir a ${localizedSugLabel}`,
                                  `Convert to ${localizedSugLabel}`
                                )}
                        </span>
                      </button>
                    );
                  })}

                  {/* Manual Pokémon picker button */}
                  <button
                    type="button"
                    onClick={() => {
                      if (isManualOpen) {
                        setManualSearchKey(null);
                        setManualQuery('');
                      } else {
                        setManualSearchKey(item.key);
                        setManualQuery('');
                      }
                    }}
                    className={`px-2.5 py-1.5 rounded-xl text-[11px] font-bold border flex items-center gap-1.5 transition ${
                      manualPickedLabel || isManualOpen
                        ? 'team-pill-active shadow-xs'
                        : 'bg-white/90 border-zinc-200 text-zinc-700 hover:bg-zinc-50'
                    }`}
                  >
                    <Search className="w-3.5 h-3.5 shrink-0" />
                    <span>
                      {manualPickedLabel
                        ? `Pokémon: ${manualPickedLabel}`
                        : t('Elegir Pokémon…', 'Choose Pokémon…')}
                    </span>
                  </button>

                  {/* Convert to excluded !tag (when it isn't already an excluded tag) */}
                  {cleanTagCandidate &&
                    item.source !== 'out_of_range_dex' &&
                    item.source !== 'orphan_comment' && (
                      <button
                        type="button"
                        onClick={() => {
                          setResolutions((prev) => ({
                            ...prev,
                            [item.key]: {
                              action: 'convert_to_excluded_tag',
                              tag: cleanTagCandidate,
                            },
                          }));
                          if (isManualOpen) setManualSearchKey(null);
                        }}
                        className={`px-2.5 py-1.5 rounded-xl text-[11px] font-bold border flex items-center gap-1.5 transition ${
                          selected?.action === 'convert_to_excluded_tag'
                            ? 'bg-indigo-600 text-white border-indigo-600'
                            : 'bg-white/90 border-zinc-200 text-zinc-700 hover:bg-zinc-50'
                        }`}
                      >
                        <Tag className="w-3.5 h-3.5 shrink-0" />
                        <span>
                          {t(`Etiqueta !${cleanTagCandidate}`, `Tag !${cleanTagCandidate}`)}
                        </span>
                      </button>
                    )}

                  {/* Keep as-is */}
                  <button
                    type="button"
                    onClick={() => {
                      setResolutions((prev) => ({ ...prev, [item.key]: { action: 'keep' } }));
                      if (isManualOpen) setManualSearchKey(null);
                    }}
                    className={`px-2.5 py-1.5 rounded-xl text-[11px] font-bold border flex items-center gap-1.5 transition ${
                      selected?.action === 'keep'
                        ? 'bg-zinc-800 text-white border-zinc-800'
                        : 'bg-white/90 border-zinc-200 text-zinc-700 hover:bg-zinc-50'
                    }`}
                  >
                    <ShieldCheck className="w-3.5 h-3.5 shrink-0" />
                    <span>{t('Mantener tal cual', 'Keep as-is')}</span>
                  </button>

                  {/* Delete */}
                  <button
                    type="button"
                    onClick={() => {
                      setResolutions((prev) => ({ ...prev, [item.key]: { action: 'delete' } }));
                      if (isManualOpen) setManualSearchKey(null);
                    }}
                    className={`px-2.5 py-1.5 rounded-xl text-[11px] font-bold border flex items-center gap-1.5 transition ${
                      selected?.action === 'delete'
                        ? 'bg-rose-600 text-white border-rose-600'
                        : 'bg-white/90 border-zinc-200 text-rose-600 hover:bg-rose-50'
                    }`}
                  >
                    <Trash2 className="w-3.5 h-3.5 shrink-0" />
                    <span>{t('Eliminar', 'Delete')}</span>
                  </button>
                </div>

                {/* Inline Pokémon search box */}
                {isManualOpen && (
                  <div className="pt-1 space-y-1.5">
                    <input
                      type="text"
                      value={manualQuery}
                      onChange={(e) => setManualQuery(e.target.value)}
                      placeholder={t(
                        'Buscar Pokémon por nombre o nº (ej. Pikachu o 25)...',
                        'Search Pokémon by name or # (e.g. Pikachu or 25)...'
                      )}
                      autoFocus
                      className="w-full px-3 py-1.5 rounded-xl bg-white border border-zinc-300 text-xs text-zinc-900 focus:outline-none focus:border-zinc-500"
                    />
                    {manualMatches.length > 0 && (
                      <div className="flex flex-wrap gap-1">
                        {manualMatches.map((sp) => {
                          const chain = item.isFamilyPlus
                            ? EVOLUTION_CHAINS.get(sp.chainId) ?? [sp.id]
                            : [sp.id];
                          const familyNames =
                            chain.length > 1
                              ? chain
                                  .map((id) => POKEDEX_BY_ID.get(id)?.name ?? `#${id}`)
                                  .join(', ')
                              : '';
                          return (
                            <button
                              key={sp.id}
                              type="button"
                              onClick={() => {
                                setResolutions((prev) => ({
                                  ...prev,
                                  [item.key]: isNegatedPokemonItem
                                    ? {
                                        action: 'mark_obtained',
                                        dexIds: chain,
                                      }
                                    : {
                                        action: 'convert_to_dex',
                                        dexIds: chain,
                                        notes: item.notes,
                                      },
                                }));
                                setManualSearchKey(null);
                                setManualQuery('');
                              }}
                              className="px-2.5 py-1 rounded-lg bg-zinc-200/90 hover:bg-zinc-300 text-[11px] font-semibold text-zinc-800"
                            >
                              #{formatDexNumber(sp.id)} {sp.name}
                              {familyNames ? ` (+ ${familyNames})` : ''}
                            </button>
                          );
                        })}
                      </div>
                    )}
                  </div>
                )}
              </div>
            );
          })}
        </div>

        {/* Footer */}
        <div className="px-4 py-3.5 border-t border-zinc-200/80 bg-zinc-50 flex items-center gap-2">
          <button
            type="button"
            onClick={onCancel}
            className="px-4 py-2.5 rounded-full bg-zinc-200/80 text-zinc-700 font-bold text-xs"
          >
            {isNewImport ? t('Cancelar', 'Cancel') : t('Más tarde', 'Later')}
          </button>
          <button
            type="button"
            onClick={() => onApply(resolutions)}
            className="flex-1 py-2.5 rounded-full team-btn font-bold text-xs flex items-center justify-center gap-1.5"
          >
            <Check className="w-4 h-4" />
            <span>
              {t(`Aplicar decisiones (${items.length})`, `Apply decisions (${items.length})`)}
            </span>
          </button>
        </div>
      </div>
    </div>
  );
};

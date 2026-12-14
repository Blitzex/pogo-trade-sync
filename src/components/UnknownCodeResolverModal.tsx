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
import { normalizeToken } from '../data/vivillon';
import type {
  UnknownCodeItem,
  UnknownTokenResolution,
  UnknownTokenSuggestion,
} from '../engine/unknownTokenEngine';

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

export const UnknownCodeResolverModal: React.FC<UnknownCodeResolverModalProps> = ({
  open,
  contextLabel,
  isNewImport,
  items,
  onApply,
  onCancel,
}) => {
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
      aria-label="Elementos no reconocidos en el código"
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
                {isNewImport ? 'Revisión antes de importar' : 'Revisión del código actual'}
              </div>
              <h2 className="text-base font-black text-zinc-900 leading-tight mt-0.5">
                {items.length} elemento{items.length === 1 ? '' : 's'} sin reconocer
              </h2>
              <p className="text-[11px] text-zinc-500 mt-0.5">
                {contextLabel} · Elige qué hacer con cada uno.
              </p>
            </div>
          </div>
          <button
            type="button"
            onClick={onCancel}
            aria-label="Cerrar revisión"
            className="p-2 rounded-full bg-zinc-200/80 text-zinc-600 shrink-0"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Quick bulk helpers when > 1 item */}
        {items.length > 1 && (
          <div className="px-4 py-2 border-b border-zinc-200/70 flex items-center justify-between gap-2 bg-zinc-100/50">
            <span className="text-[11px] font-semibold text-zinc-500">Acción rápida:</span>
            <div className="flex items-center gap-1.5">
              <button
                type="button"
                onClick={() => setAllTo('keep')}
                className="px-2.5 py-1 rounded-full bg-zinc-200/80 hover:bg-zinc-200 text-[11px] font-semibold text-zinc-700"
              >
                Mantener todos
              </button>
              <button
                type="button"
                onClick={() => setAllTo('delete')}
                className="px-2.5 py-1 rounded-full bg-rose-500/15 hover:bg-rose-500/25 text-[11px] font-semibold text-rose-600"
              >
                Eliminar todos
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
                    <p className="text-[11px] text-zinc-600 mt-1.5 leading-snug">{item.reason}</p>
                  </div>
                </div>

                {/* Action buttons */}
                <div className="flex flex-wrap gap-1.5">
                  {item.suggestions.map((sug, sIdx) => {
                    const targetRes = resolutionFromSuggestion(sug, item.notes);
                    if (!targetRes) return null;
                    const active = isSameResolution(selected, targetRes);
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
                          sug.kind === 'mark_family_obtained'
                            ? sug.label
                            : `Convertir a ${sug.label}`}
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
                    <span>{manualPickedLabel ? `Pokémon: ${manualPickedLabel}` : 'Elegir Pokémon…'}</span>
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
                        <span>Etiqueta !{cleanTagCandidate}</span>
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
                    <span>Mantener tal cual</span>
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
                    <span>Eliminar</span>
                  </button>
                </div>

                {/* Inline Pokémon search box */}
                {isManualOpen && (
                  <div className="pt-1 space-y-1.5">
                    <input
                      type="text"
                      value={manualQuery}
                      onChange={(e) => setManualQuery(e.target.value)}
                      placeholder="Buscar Pokémon por nombre o nº (ej. Pikachu o 25)..."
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
            {isNewImport ? 'Cancelar' : 'Más tarde'}
          </button>
          <button
            type="button"
            onClick={() => onApply(resolutions)}
            className="flex-1 py-2.5 rounded-full team-btn font-bold text-xs flex items-center justify-center gap-1.5"
          >
            <Check className="w-4 h-4" />
            <span>Aplicar decisiones ({items.length})</span>
          </button>
        </div>
      </div>
    </div>
  );
};

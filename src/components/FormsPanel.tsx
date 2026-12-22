import React, { useEffect, useMemo, useState } from 'react';
import { Search, X, CheckCircle2, Circle, Globe } from 'lucide-react';
import {
  POKEMON_FORM_GROUPS,
  getFormVariantFallbackUrl,
  getFormVariantSpriteUrl,
  type FormGroupKind,
  type PokemonFormGroup,
} from '../data/pokemonForms';
import { getFormLocationHint, getSpeciesLocationHint } from '../data/regionalLocations';
import { formatDexNumber, getPokemonSpriteUrl } from '../data/pokedex';
import { normalizeToken } from '../data/vivillon';
import type { FilterCategory, FilterConfig } from '../engine/pogoFilterEngine';
import { subscribeDataCatalogUpdates } from '../services/dataCatalogService';

interface FormsPanelProps {
  category: FilterCategory;
  config: FilterConfig;
  formsObtained: Record<string, boolean>;
  readOnly: boolean;
  onToggleFormObtained: (formId: string, label: string, nextObtained: boolean) => void;
  onChangeFilter: (next: FilterConfig, changeSummary: string) => void;
}

const GLOBAL_REGIONAL_EXCEPTIONS = ['!alola', '!galar', '!hisui', '!paldea'];

function formatHomeNumber(id: number): string {
  return String(id).padStart(4, '0');
}

export const FormsPanel: React.FC<FormsPanelProps> = ({
  category,
  config,
  formsObtained,
  readOnly,
  onToggleFormObtained,
  onChangeFilter,
}) => {
  const [search, setSearch] = useState('');
  const [kindFilter, setKindFilter] = useState<'all' | FormGroupKind>('all');
  const [statusFilter, setStatusFilter] = useState<'missing' | 'all' | 'obtained'>(() => {
    const hasMissing = POKEMON_FORM_GROUPS.some((g) =>
      g.variants.some((v) => !formsObtained[v.id])
    );
    return hasMissing ? 'missing' : 'all';
  });
  const [selectedDex, setSelectedDex] = useState<number | null>(null);
  const [catalogTick, setCatalogTick] = useState(0);

  useEffect(() => subscribeDataCatalogUpdates(() => setCatalogTick((t) => t + 1)), []);

  const formTotals = useMemo(() => {
    void catalogTick;
    let total = 0;
    let obtained = 0;
    for (const g of POKEMON_FORM_GROUPS) {
      for (const v of g.variants) {
        total++;
        if (formsObtained[v.id]) obtained++;
      }
    }
    return { total, obtained, missing: total - obtained };
  }, [formsObtained, catalogTick]);

  const activeBuiltIns = useMemo(
    () => new Set(config.builtInFilters.map(normalizeToken)),
    [config.builtInFilters]
  );

  const dexEntryById = useMemo(() => {
    const map = new Map<number, string[]>();
    for (const e of config.dexEntries) {
      map.set(e.dexId, e.notes);
    }
    return map;
  }, [config.dexEntries]);

  const filteredGroups = useMemo<PokemonFormGroup[]>(() => {
    const q = normalizeToken(search);
    const groups = POKEMON_FORM_GROUPS.map((g) => {
      if (kindFilter !== 'all' && g.kind !== kindFilter) return null;
      const variants = g.variants
        .filter((v) => {
          const has = Boolean(formsObtained[v.id]);
          if (statusFilter === 'missing' && has) return false;
          if (statusFilter === 'obtained' && !has) return false;
          if (!q) return true;
          return (
            normalizeToken(g.pokemonName).includes(q) ||
            normalizeToken(v.label).includes(q) ||
            (v.regionTag && normalizeToken(v.regionTag).includes(q)) ||
            (getFormLocationHint(v.id) && normalizeToken(getFormLocationHint(v.id)!).includes(q)) ||
            String(g.dexId) === q ||
            formatDexNumber(g.dexId).includes(q)
          );
        })
        .sort((a, b) => {
          // Missing forms always appear first (unified with Pokédex)
          const aHas = formsObtained[a.id] ? 1 : 0;
          const bHas = formsObtained[b.id] ? 1 : 0;
          return aHas - bHas;
        });
      if (variants.length === 0) return null;
      return { ...g, variants };
    }).filter((g): g is PokemonFormGroup => g !== null);

    // Groups with missing variants appear first, completed groups after
    return groups.sort((a, b) => {
      const aDone = a.variants.every((v) => formsObtained[v.id]) ? 1 : 0;
      const bDone = b.variants.every((v) => formsObtained[v.id]) ? 1 : 0;
      if (aDone !== bDone) return aDone - bDone;
      return a.dexId - b.dexId;
    });
  }, [search, kindFilter, statusFilter, formsObtained]);

  const activeGroup = useMemo(
    () =>
      selectedDex !== null
        ? filteredGroups.find((g) => g.dexId === selectedDex) ??
          POKEMON_FORM_GROUPS.find((g) => g.dexId === selectedDex) ??
          null
        : null,
    [selectedDex, filteredGroups]
  );

  const toggleGlobalRegionExclusion = (token: string) => {
    if (readOnly) return;
    const norm = normalizeToken(token);
    const has = activeBuiltIns.has(norm);
    const nextBuiltIns = has
      ? config.builtInFilters.filter((f) => normalizeToken(f) !== norm)
      : [...config.builtInFilters, token];
    onChangeFilter(
      { ...config, builtInFilters: nextBuiltIns },
      `${has ? 'Quitada' : 'Añadida'} excepción regional ${token} al código`
    );
  };

  const togglePerPokemonRegionNote = (dexId: number, pokemonName: string, regionTag: string) => {
    if (readOnly) return;
    const clean = regionTag.trim().toLowerCase();
    const existing = config.dexEntries.find((e) => e.dexId === dexId);
    if (existing) {
      const hasNote = existing.notes.some((n) => normalizeToken(n) === normalizeToken(clean));
      const nextNotes = hasNote
        ? existing.notes.filter((n) => normalizeToken(n) !== normalizeToken(clean))
        : [...existing.notes, clean];
      const nextEntries = config.dexEntries.map((e) =>
        e.dexId === dexId ? { ...e, notes: nextNotes } : e
      );
      onChangeFilter(
        { ...config, dexEntries: nextEntries },
        `${hasNote ? 'Quitada' : 'Añadida'} nota regional //${clean} en ${pokemonName}`
      );
    } else {
      const nextEntries = [...config.dexEntries, { dexId, notes: [clean] }].sort(
        (a, b) => a.dexId - b.dexId
      );
      onChangeFilter(
        { ...config, dexEntries: nextEntries },
        `Añadido ${pokemonName} con nota regional //${clean}`
      );
    }
  };

  return (
    <div className="space-y-2.5">
      {/* Exact Pokémon HOME Search + Filter Bar */}
      <div className="rounded-2xl overflow-hidden border border-zinc-200/80 shadow-sm">
        <div className="team-btn px-3 py-2 flex items-center gap-2">
          <Search className="w-4 h-4 shrink-0 opacity-90" />
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Buscar forma, Pokémon o lugar..."
            className="flex-1 bg-transparent text-xs font-semibold placeholder:opacity-75 focus:outline-none min-w-0"
          />
          {search && (
            <button type="button" onClick={() => setSearch('')} className="p-0.5">
              <X className="w-3.5 h-3.5" />
            </button>
          )}
        </div>

        <div className="bg-white px-2.5 py-2 flex items-center gap-1.5 overflow-x-auto no-scrollbar">
          {(
            [
              ['missing', `Faltan (${formTotals.missing})`],
              ['all', `Todas (${formTotals.total})`],
              ['obtained', `Tengo (${formTotals.obtained})`],
            ] as const
          ).map(([st, label]) => (
            <button
              key={st}
              type="button"
              onClick={() => setStatusFilter(st)}
              className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-bold border transition ${
                statusFilter === st
                  ? 'team-pill-active'
                  : 'bg-zinc-100 border-transparent text-zinc-500'
              }`}
            >
              {label}
            </button>
          ))}
          {(
            [
              ['regional', 'Regionales'],
              ['form', 'Multiforma'],
            ] as const
          ).map(([k, label]) => (
            <button
              key={k}
              type="button"
              onClick={() => setKindFilter((cur) => (cur === k ? 'all' : k))}
              className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-bold border transition ${
                kindFilter === k
                  ? 'team-pill-active'
                  : 'bg-zinc-100 border-transparent text-zinc-500'
              }`}
            >
              {label}
            </button>
          ))}
          {GLOBAL_REGIONAL_EXCEPTIONS.map((token) => {
            const active = activeBuiltIns.has(normalizeToken(token));
            return (
              <button
                key={token}
                type="button"
                disabled={readOnly}
                onClick={() => toggleGlobalRegionExclusion(token)}
                className={`shrink-0 px-2 py-1 rounded-full text-[10px] font-mono font-bold border transition ${
                  active ? 'team-btn border-transparent' : 'bg-zinc-100 border-transparent text-zinc-500'
                }`}
              >
                {token}
              </button>
            );
          })}
        </div>
      </div>

      {/* Exact Pokémon HOME 3-Column Square Cards */}
      <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
        {filteredGroups.map((group) => {
          const fullGroup =
            POKEMON_FORM_GROUPS.find((g) => g.dexId === group.dexId) ?? group;
          const obtainedInGroup = fullGroup.variants.filter((v) => formsObtained[v.id]).length;
          const allDone = obtainedInGroup === fullGroup.variants.length;
          const locHint = getSpeciesLocationHint(group.dexId);
          const isShiny = category === 'shiny';
          // For regional groups, display the regional form sprite (Alola/Galar/Hisui/Paldea) on the card!
          const regionalVariants =
            fullGroup.kind === 'regional' ? fullGroup.variants.slice(1) : [];
          const previewVariant =
            regionalVariants.find((v) => !formsObtained[v.id]) ??
            regionalVariants[0] ??
            group.variants[0];
          const cardSprite = previewVariant
            ? getFormVariantSpriteUrl(previewVariant, group.dexId, isShiny)
            : getPokemonSpriteUrl(group.dexId, isShiny);
          const cardFallback = previewVariant
            ? getFormVariantFallbackUrl(previewVariant, group.dexId, isShiny)
            : getPokemonSpriteUrl(group.dexId, isShiny);
          const regionLabels = Array.from(
            new Set(
              regionalVariants
                .map((v) => v.regionTag)
                .filter((r): r is string => Boolean(r))
                .map((r) => r.charAt(0).toUpperCase() + r.slice(1))
            )
          );
          return (
            <button
              key={group.dexId}
              type="button"
              aria-label={`Desplegar ${group.pokemonName}`}
              onClick={() => setSelectedDex(group.dexId)}
              className={`rounded-xl overflow-hidden border transition flex flex-col active:scale-95 ${
                allDone
                  ? 'bg-zinc-100/75 border-zinc-200/60 opacity-60'
                  : 'bg-white border-zinc-200/90 shadow-xs'
              }`}
            >
              <div
                className={`w-full px-2 py-1 flex items-center justify-between text-[10px] font-extrabold ${
                  !allDone ? 'team-pill-active border-b' : 'bg-zinc-200/70 text-zinc-500'
                }`}
              >
                <span className="font-mono">N.° {formatHomeNumber(group.dexId)}</span>
                {allDone ? (
                  <CheckCircle2 className="w-3 h-3 text-emerald-500" />
                ) : (
                  <span className="font-mono">
                    {obtainedInGroup}/{fullGroup.variants.length}
                  </span>
                )}
              </div>

              <div className="w-full px-1.5 pt-2 pb-1.5 flex flex-col items-center text-center">
                <img
                  src={cardSprite}
                  alt={group.pokemonName}
                  loading="lazy"
                  className="w-20 h-20 object-contain"
                  onError={(e) => {
                    const el = e.currentTarget;
                    if (el.src !== cardFallback) el.src = cardFallback;
                  }}
                />
                <div className="text-[11px] font-bold truncate w-full text-zinc-900 mt-1">
                  {group.pokemonName}
                </div>
                {regionLabels.length > 0 ? (
                  <div className="text-[9px] font-semibold team-text truncate w-full">
                    {regionLabels.join(' · ')}
                  </div>
                ) : locHint ? (
                  <div className="text-[9px] text-zinc-500 truncate w-full">{locHint}</div>
                ) : null}
              </div>
            </button>
          );
        })}
      </div>

      {/* Modal Sheet for Variants */}
      {activeGroup && (
        <div
          className="fixed inset-0 z-50 bg-black/60 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
          onClick={() => setSelectedDex(null)}
        >
          <div
            className="w-full max-w-lg max-h-[82vh] overflow-y-auto bg-white border border-zinc-200 rounded-3xl p-5 space-y-3 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2.5">
                <img
                  src={getPokemonSpriteUrl(activeGroup.dexId, category === 'shiny')}
                  alt={activeGroup.pokemonName}
                  className="w-10 h-10 object-contain"
                />
                <div>
                  <h3 className="text-sm font-extrabold text-zinc-900">
                    N.° {formatHomeNumber(activeGroup.dexId)} {activeGroup.pokemonName}
                  </h3>
                  <p className="text-[11px] text-zinc-500">
                    Toca cada forma para marcarla como obtenida
                  </p>
                </div>
              </div>
              <button
                type="button"
                onClick={() => setSelectedDex(null)}
                className="p-2 rounded-full bg-zinc-100 text-zinc-600"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <div className="grid grid-cols-3 gap-2">
              {activeGroup.variants.map((variant) => {
                const has = Boolean(formsObtained[variant.id]);
                const formLoc = getFormLocationHint(variant.id);
                const activeNotes = dexEntryById.get(activeGroup.dexId) ?? [];
                const hasRegionNote =
                  Boolean(variant.regionTag) &&
                  activeNotes.some(
                    (n) => normalizeToken(n) === normalizeToken(variant.regionTag!)
                  );

                return (
                  <div
                    key={variant.id}
                    className={`rounded-xl overflow-hidden border flex flex-col transition ${
                      has
                        ? 'bg-zinc-100 border-zinc-200 opacity-60'
                        : 'bg-zinc-50 border-zinc-200/90'
                    }`}
                  >
                    <button
                      type="button"
                      disabled={readOnly}
                      onClick={() =>
                        onToggleFormObtained(
                          variant.id,
                          `${activeGroup.pokemonName} (${variant.label})`,
                          !has
                        )
                      }
                      className="p-2 w-full flex flex-col items-center text-center"
                    >
                      <div className="w-full flex justify-end">
                        {has ? (
                          <CheckCircle2 className="w-3.5 h-3.5 text-emerald-500" />
                        ) : (
                          <Circle className="w-3.5 h-3.5 text-zinc-400" />
                        )}
                      </div>
                      <img
                        src={getFormVariantSpriteUrl(
                          variant,
                          activeGroup.dexId,
                          category === 'shiny'
                        )}
                        alt={`${activeGroup.pokemonName} ${variant.label}`}
                        loading="lazy"
                        className="w-16 h-16 object-contain my-0.5"
                        onError={(e) => {
                          const el = e.currentTarget;
                          const fallback = getFormVariantFallbackUrl(
                            variant,
                            activeGroup.dexId,
                            category === 'shiny'
                          );
                          const base = getPokemonSpriteUrl(
                            activeGroup.dexId,
                            category === 'shiny'
                          );
                          if (el.src !== fallback) {
                            el.src = fallback;
                          } else if (el.src !== base) {
                            el.src = base;
                          }
                        }}
                      />
                      <div className="text-[11px] font-bold leading-tight text-zinc-900 line-clamp-2">
                        {variant.label}
                      </div>
                      {formLoc && (
                        <div className="mt-0.5 text-[9px] text-zinc-500 flex items-center justify-center gap-0.5 line-clamp-1">
                          <Globe className="w-2.5 h-2.5 shrink-0" />
                          <span className="truncate">{formLoc}</span>
                        </div>
                      )}
                    </button>

                    {activeGroup.kind === 'regional' && variant.regionTag && !readOnly && (
                      <button
                        type="button"
                        onClick={() =>
                          togglePerPokemonRegionNote(
                            activeGroup.dexId,
                            activeGroup.pokemonName,
                            variant.regionTag!
                          )
                        }
                        className={`mx-1.5 mb-1.5 py-0.5 rounded-full text-[10px] font-mono font-semibold border ${
                          hasRegionNote
                            ? 'team-pill-active'
                            : 'bg-white border-zinc-200 text-zinc-500'
                        }`}
                      >
                        //{variant.regionTag}
                      </button>
                    )}
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

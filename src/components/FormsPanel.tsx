import React, { useMemo, useState } from 'react';
import { Search, X, CheckCircle2, Circle, Globe } from 'lucide-react';
import {
  POKEMON_FORM_GROUPS,
  getFormAssetUrl,
  type FormGroupKind,
  type PokemonFormGroup,
} from '../data/pokemonForms';
import { getFormLocationHint, getSpeciesLocationHint } from '../data/regionalLocations';
import { formatDexNumber, getPokemonSpriteUrl } from '../data/pokedex';
import { normalizeToken } from '../data/vivillon';
import type { FilterCategory, FilterConfig } from '../engine/pogoFilterEngine';

interface FormsPanelProps {
  category: FilterCategory;
  config: FilterConfig;
  formsObtained: Record<string, boolean>;
  readOnly: boolean;
  onToggleFormObtained: (formId: string, label: string, nextObtained: boolean) => void;
  onChangeFilter: (next: FilterConfig, changeSummary: string) => void;
}

const GLOBAL_REGIONAL_EXCEPTIONS = ['!alola', '!galar', '!hisui', '!paldea'];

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
  const [statusFilter, setStatusFilter] = useState<'all' | 'missing' | 'obtained'>('all');
  const [selectedDex, setSelectedDex] = useState<number | null>(null);

  const activeBuiltIns = useMemo(
    () => new Set(config.builtInFilters.map(normalizeToken)),
    [config.builtInFilters]
  );

  const dexEntryById = useMemo(() => {
    const map = new Map<number, string[]>();
    for (const e of config.dexEntries) {
      map.set(e.dex, e.notes);
    }
    return map;
  }, [config.dexEntries]);

  const filteredGroups = useMemo<PokemonFormGroup[]>(() => {
    const q = normalizeToken(search);
    return POKEMON_FORM_GROUPS.map((g) => {
      if (kindFilter !== 'all' && g.kind !== kindFilter) return null;
      const variants = g.variants.filter((v) => {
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
      });
      if (variants.length === 0) return null;
      return { ...g, variants };
    }).filter((g): g is PokemonFormGroup => g !== null);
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
    const existing = config.dexEntries.find((e) => e.dex === dexId);
    if (existing) {
      const hasNote = existing.notes.some((n) => normalizeToken(n) === normalizeToken(clean));
      const nextNotes = hasNote
        ? existing.notes.filter((n) => normalizeToken(n) !== normalizeToken(clean))
        : [...existing.notes, clean];
      const nextEntries = config.dexEntries.map((e) =>
        e.dex === dexId ? { ...e, notes: nextNotes } : e
      );
      onChangeFilter(
        { ...config, dexEntries: nextEntries },
        `${hasNote ? 'Quitada' : 'Añadida'} nota regional //${clean} en ${pokemonName}`
      );
    } else {
      const nextEntries = [...config.dexEntries, { dex: dexId, notes: [clean] }].sort(
        (a, b) => a.dex - b.dex
      );
      onChangeFilter(
        { ...config, dexEntries: nextEntries },
        `Añadido ${pokemonName} con nota regional //${clean}`
      );
    }
  };

  return (
    <div className="space-y-3">
      {/* Unified Light Search + Filter Pills */}
      <div className="space-y-2.5">
        <div className="relative">
          <Search className="w-4 h-4 text-zinc-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Buscar forma, Pokémon o región..."
            className="w-full pl-10 pr-10 py-2.5 rounded-full bg-white border border-zinc-200/90 text-sm text-zinc-900 placeholder:text-zinc-400 shadow-xs focus:outline-none focus:border-zinc-400"
          />
          {search && (
            <button
              type="button"
              onClick={() => setSearch('')}
              className="absolute right-3.5 top-1/2 -translate-y-1/2 text-zinc-400"
            >
              <X className="w-4 h-4" />
            </button>
          )}
        </div>

        <div className="flex gap-1.5 overflow-x-auto no-scrollbar pb-0.5">
          {(
            [
              ['all', `Todas (${POKEMON_FORM_GROUPS.length})`],
              ['regional', 'Regionales'],
              ['form', 'Multiforma'],
            ] as const
          ).map(([k, label]) => (
            <button
              key={k}
              type="button"
              onClick={() => setKindFilter(k)}
              className={`shrink-0 px-3.5 py-1.5 rounded-full text-xs font-bold border transition ${
                kindFilter === k
                  ? 'team-btn border-transparent'
                  : 'bg-white border-zinc-200 text-zinc-600'
              }`}
            >
              {label}
            </button>
          ))}
          <button
            type="button"
            onClick={() => setStatusFilter((s) => (s === 'missing' ? 'all' : 'missing'))}
            className={`shrink-0 px-3.5 py-1.5 rounded-full text-xs font-bold border transition ${
              statusFilter === 'missing'
                ? 'team-btn border-transparent'
                : 'bg-white border-zinc-200 text-zinc-600'
            }`}
          >
            Me faltan
          </button>
          <button
            type="button"
            onClick={() => setStatusFilter((s) => (s === 'obtained' ? 'all' : 'obtained'))}
            className={`shrink-0 px-3.5 py-1.5 rounded-full text-xs font-bold border transition ${
              statusFilter === 'obtained'
                ? 'bg-emerald-600 text-white border-transparent'
                : 'bg-white border-zinc-200 text-zinc-600'
            }`}
          >
            Obtenidas
          </button>
        </div>

        <div className="flex items-center gap-1.5 overflow-x-auto no-scrollbar">
          <span className="text-[11px] font-semibold text-zinc-400 shrink-0">Excluir:</span>
          {GLOBAL_REGIONAL_EXCEPTIONS.map((token) => {
            const active = activeBuiltIns.has(normalizeToken(token));
            return (
              <button
                key={token}
                type="button"
                disabled={readOnly}
                onClick={() => toggleGlobalRegionExclusion(token)}
                className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-mono font-semibold border transition ${
                  active
                    ? 'team-pill-active'
                    : 'bg-white border-zinc-200 text-zinc-500'
                }`}
              >
                {token}
              </button>
            );
          })}
        </div>
      </div>

      {/* Unified 3-column White Card Grid */}
      <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2.5">
        {filteredGroups.map((group) => {
          const obtainedInGroup = group.variants.filter((v) => formsObtained[v.id]).length;
          const allDone = obtainedInGroup === group.variants.length;
          const locHint = getSpeciesLocationHint(group.dexId);
          return (
            <button
              key={group.dexId}
              type="button"
              aria-label={`Desplegar ${group.pokemonName}`}
              onClick={() => setSelectedDex(group.dexId)}
              className={`rounded-3xl border p-2.5 flex flex-col items-center text-center transition shadow-xs active:scale-95 ${
                allDone
                  ? 'bg-zinc-100/80 border-zinc-200/70 opacity-65'
                  : 'bg-white border-zinc-200/90'
              }`}
            >
              <div className="w-full flex items-center justify-between text-[10px] text-zinc-400">
                <span className="font-mono">#{formatDexNumber(group.dexId)}</span>
                {allDone ? (
                  <CheckCircle2 className="w-4 h-4 text-emerald-500" />
                ) : (
                  <span className="font-mono font-bold text-zinc-600">
                    {obtainedInGroup}/{group.variants.length}
                  </span>
                )}
              </div>

              <img
                src={getPokemonSpriteUrl(group.dexId, category === 'shiny')}
                alt={group.pokemonName}
                loading="lazy"
                className="w-16 h-16 object-contain my-1"
              />

              <div className="text-xs font-bold truncate w-full text-zinc-900">
                {group.pokemonName}
              </div>

              <div className="text-[10px] text-zinc-500 truncate w-full mt-0.5">
                {locHint ? locHint : group.kind === 'regional' ? 'Regional' : `${group.variants.length} formas`}
              </div>
            </button>
          );
        })}
      </div>

      {/* Modal Sheet for Selected Species Variants */}
      {activeGroup && (
        <div
          className="fixed inset-0 z-50 bg-zinc-950/45 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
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
                    #{formatDexNumber(activeGroup.dexId)} {activeGroup.pokemonName}
                  </h3>
                  <p className="text-[11px] text-zinc-500">
                    Toca una forma para marcarla como obtenida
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
                    className={`rounded-2xl border p-2 flex flex-col items-center text-center transition ${
                      has
                        ? 'bg-zinc-100 border-zinc-200 opacity-65'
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
                      className="w-full flex flex-col items-center"
                    >
                      <div className="w-full flex justify-end">
                        {has ? (
                          <CheckCircle2 className="w-3.5 h-3.5 text-emerald-500" />
                        ) : (
                          <Circle className="w-3.5 h-3.5 text-zinc-300" />
                        )}
                      </div>
                      <img
                        src={
                          getFormAssetUrl(
                            variant.iconFile,
                            variant.shinyIconFile,
                            category === 'shiny'
                          ) ?? getPokemonSpriteUrl(activeGroup.dexId, category === 'shiny')
                        }
                        alt={`${activeGroup.pokemonName} ${variant.label}`}
                        loading="lazy"
                        className="w-14 h-14 object-contain my-1"
                        onError={(e) => {
                          (e.currentTarget as HTMLImageElement).src = getPokemonSpriteUrl(
                            activeGroup.dexId,
                            category === 'shiny'
                          );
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
                        className={`mt-1.5 w-full py-0.5 rounded-full text-[10px] font-mono font-semibold border ${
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

import React, { useMemo, useState } from 'react';
import { Layers, Search, X, Check, ChevronDown, Globe, MapPin } from 'lucide-react';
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

const GLOBAL_REGIONAL_EXCEPTIONS = [
  { token: '!alola', label: '!alola' },
  { token: '!galar', label: '!galar' },
  { token: '!hisui', label: '!hisui' },
  { token: '!paldea', label: '!paldea' },
];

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
  const [expandedDex, setExpandedDex] = useState<Record<number, boolean>>({});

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

  const stats = useMemo(() => {
    let total = 0;
    let obtained = 0;
    for (const g of POKEMON_FORM_GROUPS) {
      for (const v of g.variants) {
        total++;
        if (formsObtained[v.id]) obtained++;
      }
    }
    return { total, obtained };
  }, [formsObtained]);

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
    let nextEntries;
    if (existing) {
      const hasNote = existing.notes.some((n) => normalizeToken(n) === normalizeToken(clean));
      const nextNotes = hasNote
        ? existing.notes.filter((n) => normalizeToken(n) !== normalizeToken(clean))
        : [...existing.notes, clean];
      nextEntries = config.dexEntries.map((e) =>
        e.dex === dexId ? { ...e, notes: nextNotes } : e
      );
      onChangeFilter(
        { ...config, dexEntries: nextEntries },
        `${hasNote ? 'Quitada' : 'Añadida'} nota regional //${clean} en ${pokemonName}`
      );
    } else {
      nextEntries = [...config.dexEntries, { dex: dexId, notes: [clean] }].sort(
        (a, b) => a.dex - b.dex
      );
      onChangeFilter(
        { ...config, dexEntries: nextEntries },
        `Añadido ${pokemonName} con nota regional //${clean}`
      );
    }
  };

  const isSearching = search.trim().length > 0;

  return (
    <div className="space-y-4">
      <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-4 space-y-3">
        <div className="flex items-start justify-between gap-2">
          <div>
            <h2 className="text-sm font-bold flex items-center gap-2">
              <Layers className="w-4 h-4 text-teal-400" />
              Pokémon con Formas ({category === 'hundo' ? 'Cienes 100%' : 'Shinies'})
            </h2>
            <p className="text-xs text-slate-400 mt-0.5">
              Marca visualmente qué formas tienes y cuáles te faltan (Spinda, Castform, Burmy, Furfrou, Flabébé, Regionales...). <strong>No altera el código</strong>, salvo si activas una excepción regional (<code>!alola</code>, <code>!galar</code>, <code>//galar</code>...).
            </p>
          </div>
          <span className="shrink-0 px-2.5 py-1 rounded-full bg-teal-500/15 border border-teal-400/40 text-xs font-bold text-teal-200">
            {stats.obtained} / {stats.total}
          </span>
        </div>

        {/* Optional Global Regional Exceptions for Pokémon GO Search Code */}
        <div className="p-2.5 rounded-xl bg-slate-950/75 border border-slate-800 space-y-1.5">
          <p className="text-[11px] font-semibold text-slate-300 flex items-center gap-1.5">
            <Globe className="w-3.5 h-3.5 text-cyan-400" />
            Excepciones regionales en el código Pokémon GO (opcional):
          </p>
          <div className="flex flex-wrap gap-1.5">
            {GLOBAL_REGIONAL_EXCEPTIONS.map((ex) => {
              const active = activeBuiltIns.has(normalizeToken(ex.token));
              return (
                <button
                  key={ex.token}
                  type="button"
                  disabled={readOnly}
                  onClick={() => toggleGlobalRegionExclusion(ex.token)}
                  className={`px-2.5 py-1 rounded-lg text-xs font-mono font-bold border transition ${
                    active
                      ? 'bg-cyan-500 text-slate-950 border-cyan-400'
                      : 'bg-slate-900 text-slate-300 border-slate-700 hover:border-cyan-400'
                  }`}
                >
                  {ex.label}
                </button>
              );
            })}
          </div>
        </div>

        <div className="flex gap-1.5 overflow-x-auto">
          {([
            ['all', `Todas (${POKEMON_FORM_GROUPS.length})`],
            ['regional', 'Regionales (54)'],
            ['form', 'Otras formas (41)'],
          ] as const).map(([k, label]) => (
            <button
              key={k}
              type="button"
              onClick={() => setKindFilter(k)}
              className={`shrink-0 px-3 py-1.5 rounded-full text-xs font-semibold border transition ${
                kindFilter === k
                  ? 'bg-teal-400 text-slate-950 border-teal-300'
                  : 'bg-slate-950 text-slate-300 border-slate-800'
              }`}
            >
              {label}
            </button>
          ))}
          {([
            ['missing', 'Faltan'],
            ['obtained', 'Tengo'],
          ] as const).map(([s, label]) => (
            <button
              key={s}
              type="button"
              onClick={() => setStatusFilter((prev) => (prev === s ? 'all' : s))}
              className={`shrink-0 px-3 py-1.5 rounded-full text-xs font-semibold border transition ${
                statusFilter === s
                  ? 'bg-emerald-500 text-slate-950 border-emerald-400'
                  : 'bg-slate-950 text-slate-300 border-slate-800'
              }`}
            >
              {label}
            </button>
          ))}
        </div>
      </div>

      <div className="relative">
        <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
        <input
          type="text"
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          placeholder="Buscar especie o forma (Spinda, Furfrou, Burmy, Galar, Alola, Hisui, Paldea)..."
          className="w-full pl-9 pr-9 py-2.5 rounded-xl bg-slate-900 border border-slate-800 text-sm focus:outline-none focus:border-teal-400"
        />
        {search && (
          <button
            type="button"
            onClick={() => setSearch('')}
            className="absolute right-2.5 top-1/2 -translate-y-1/2 text-slate-400"
          >
            <X className="w-4 h-4" />
          </button>
        )}
      </div>

      <div className="space-y-2.5">
        {filteredGroups.map((group) => {
          const isExpanded = isSearching || Boolean(expandedDex[group.dexId]);
          const obtainedInGroup = group.variants.filter((v) => Boolean(formsObtained[v.id])).length;
          const activeNotes = dexEntryById.get(group.dexId) ?? [];

          return (
            <section
              key={`${group.kind}-${group.dexId}`}
              className="bg-slate-900/85 border border-slate-800 rounded-2xl overflow-hidden"
            >
              <button
                type="button"
                onClick={() =>
                  setExpandedDex((prev) => ({ ...prev, [group.dexId]: !prev[group.dexId] }))
                }
                className="w-full p-3 flex items-center justify-between gap-2 bg-slate-950/60 text-left"
              >
                <div className="flex items-center gap-3 min-w-0">
                  <img
                    src={getPokemonSpriteUrl(group.dexId, category === 'shiny')}
                    alt={group.pokemonName}
                    loading="lazy"
                    className="w-11 h-11 object-contain bg-slate-900 rounded-xl p-1 shrink-0 border border-slate-800"
                  />
                  <div className="min-w-0">
                    <div className="flex items-center gap-2">
                      <span className="font-bold text-sm truncate">{group.pokemonName}</span>
                      <span className="text-[10px] font-mono text-slate-400">
                        #{formatDexNumber(group.dexId)}
                      </span>
                      <span
                        className={`px-1.5 py-0.5 rounded text-[9px] font-bold ${
                          group.kind === 'regional'
                            ? 'bg-cyan-500/15 text-cyan-300'
                            : 'bg-teal-500/15 text-teal-300'
                        }`}
                      >
                        {group.kind === 'regional' ? 'Regional' : 'Formas'}
                      </span>
                    </div>
                    <div className="text-[11px] text-slate-400 mt-0.5">
                      {obtainedInGroup} / {group.variants.length} obtenidas
                      {getSpeciesLocationHint(group.dexId) && (
                        <span className="block text-[10px] text-cyan-300/90 mt-0.5 truncate">
                          📍 {getSpeciesLocationHint(group.dexId)}
                        </span>
                      )}
                    </div>
                  </div>
                </div>
                <ChevronDown
                  className={`w-4 h-4 text-slate-400 shrink-0 transition ${
                    isExpanded ? '' : '-rotate-90'
                  }`}
                />
              </button>

              {isExpanded && (
                <div className="p-3 border-t border-slate-800/80 grid grid-cols-2 sm:grid-cols-3 gap-2">
                  {group.variants.map((variant) => {
                    const has = Boolean(formsObtained[variant.id]);
                    const fallbackUrl = getPokemonSpriteUrl(group.dexId, category === 'shiny');
                    const iconUrl =
                      getFormAssetUrl(
                        variant.iconFile,
                        variant.shinyIconFile,
                        category === 'shiny'
                      ) ?? fallbackUrl;
                    const noteActive =
                      Boolean(variant.regionTag) &&
                      activeNotes.some(
                        (n) => normalizeToken(n) === normalizeToken(variant.regionTag!)
                      );

                    return (
                      <div
                        key={variant.id}
                        className={`rounded-xl border p-2.5 flex flex-col justify-between gap-2 transition ${
                          has
                            ? 'bg-emerald-950/35 border-emerald-500/55'
                            : 'bg-slate-950/60 border-slate-800'
                        }`}
                      >
                        <button
                          type="button"
                          disabled={readOnly}
                          onClick={() =>
                            onToggleFormObtained(
                              variant.id,
                              `${group.pokemonName} (${variant.label})`,
                              !has
                            )
                          }
                          className="w-full flex flex-col items-center text-center gap-1"
                        >
                          <div className="w-full flex items-center justify-between">
                            <span className="text-[11px] font-bold leading-tight text-left">
                              {variant.label}
                            </span>
                            {has && (
                              <span className="w-4 h-4 rounded-full bg-emerald-500/25 text-emerald-300 flex items-center justify-center shrink-0">
                                <Check className="w-2.5 h-2.5" />
                              </span>
                            )}
                          </div>

                          <img
                            src={iconUrl}
                            alt={`${group.pokemonName} ${variant.label}`}
                            loading="lazy"
                            className="w-12 h-12 object-contain"
                            onError={(e) => {
                              const img = e.currentTarget as HTMLImageElement;
                              if (img.src !== fallbackUrl) img.src = fallbackUrl;
                            }}
                          />

                          <span
                            className={`text-[10px] font-semibold ${
                              has ? 'text-emerald-300' : 'text-slate-400'
                            }`}
                          >
                            {has ? 'Ya lo tengo' : 'Me falta'}
                          </span>

                          {getFormLocationHint(variant.id) && (
                            <span className="text-[9px] text-cyan-300/90 leading-tight flex items-start gap-0.5 text-center mt-0.5">
                              <MapPin className="w-2.5 h-2.5 shrink-0 mt-0.5" />
                              <span>{getFormLocationHint(variant.id)}</span>
                            </span>
                          )}
                        </button>

                        {group.kind === 'regional' && variant.regionTag && !readOnly && (
                          <button
                            type="button"
                            onClick={() =>
                              togglePerPokemonRegionNote(
                                group.dexId,
                                group.pokemonName,
                                variant.regionTag!
                              )
                            }
                            className={`w-full py-1 px-1.5 rounded-lg text-[10px] font-mono border transition ${
                              noteActive
                                ? 'bg-indigo-500 text-white border-indigo-400 font-bold'
                                : 'bg-slate-900 text-slate-400 border-slate-800 hover:text-indigo-200'
                            }`}
                            title="Añadir o quitar esta nota regional en el código de Pokémon GO"
                          >
                            {noteActive ? `En código: //${variant.regionTag}` : `Añadir //${variant.regionTag}`}
                          </button>
                        )}
                      </div>
                    );
                  })}
                </div>
              )}
            </section>
          );
        })}
      </div>
    </div>
  );
};

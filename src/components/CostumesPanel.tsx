import React, { useMemo, useState } from 'react';
import { Search, Plus, X, Trash2, ChevronDown, CheckCircle2, Circle, Ban } from 'lucide-react';
import {
  DEFAULT_COSTUMES,
  getCostumeIconUrl,
  type CostumeItem,
  type CostumeStatus,
} from '../data/costumes';
import { POKEDEX_BY_ID, formatDexNumber, getPokemonSpriteUrl } from '../data/pokedex';
import { normalizeToken } from '../data/vivillon';
import type { FilterCategory } from '../engine/pogoFilterEngine';

interface CostumesPanelProps {
  category: FilterCategory;
  statuses: Record<string, CostumeStatus>;
  customCostumes: CostumeItem[];
  readOnly: boolean;
  onUpdateStatus: (costumeId: string, status: CostumeStatus, label: string) => void;
  onAddCustomCostume: (item: CostumeItem) => void;
  onDeleteCustomCostume: (costumeId: string) => void;
}

interface SpeciesCostumeGroup {
  dexId: number;
  pokemonName: string;
  items: CostumeItem[];
  wantedCount: number;
  obtainedCount: number;
  ignoredCount: number;
}

const STATUS_LABEL: Record<CostumeStatus, string> = {
  wanted: 'Me falta',
  obtained: 'Ya lo tengo',
  ignored: 'No lo quiero',
};

export const CostumesPanel: React.FC<CostumesPanelProps> = ({
  category,
  statuses,
  customCostumes,
  readOnly,
  onUpdateStatus,
  onAddCustomCostume,
  onDeleteCustomCostume,
}) => {
  const [search, setSearch] = useState('');
  const [filterMode, setFilterMode] = useState<'all' | CostumeStatus>('all');
  const [showAdd, setShowAdd] = useState(false);
  const [newDex, setNewDex] = useState('25');
  const [newCostumeName, setNewCostumeName] = useState('');
  const [newEventHint, setNewEventHint] = useState('');
  const [expandedDex, setExpandedDex] = useState<Record<number, boolean>>({});

  const allCostumes = useMemo(
    () => [...customCostumes, ...DEFAULT_COSTUMES],
    [customCostumes]
  );

  const counts = useMemo(() => {
    let wanted = 0;
    let obtained = 0;
    let ignored = 0;
    for (const c of allCostumes) {
      const st = statuses[c.id] ?? 'wanted';
      if (st === 'wanted') wanted++;
      else if (st === 'obtained') obtained++;
      else ignored++;
    }
    return { wanted, obtained, ignored };
  }, [allCostumes, statuses]);

  const speciesGroups = useMemo<SpeciesCostumeGroup[]>(() => {
    const q = normalizeToken(search);
    const map = new Map<number, SpeciesCostumeGroup>();

    for (const item of allCostumes) {
      const st = statuses[item.id] ?? 'wanted';
      if (filterMode !== 'all' && st !== filterMode) continue;

      if (q) {
        const matches =
          normalizeToken(item.pokemonName).includes(q) ||
          normalizeToken(item.costumeName).includes(q) ||
          normalizeToken(item.eventHint).includes(q) ||
          String(item.dexId) === q ||
          formatDexNumber(item.dexId).includes(q);
        if (!matches) continue;
      }

      let group = map.get(item.dexId);
      if (!group) {
        group = {
          dexId: item.dexId,
          pokemonName: item.pokemonName,
          items: [],
          wantedCount: 0,
          obtainedCount: 0,
          ignoredCount: 0,
        };
        map.set(item.dexId, group);
      }

      group.items.push(item);
      if (st === 'wanted') group.wantedCount++;
      else if (st === 'obtained') group.obtainedCount++;
      else group.ignoredCount++;
    }

    return Array.from(map.values()).sort((a, b) => a.dexId - b.dexId);
  }, [allCostumes, statuses, filterMode, search]);

  const handleCreateCustom = (e: React.FormEvent) => {
    e.preventDefault();
    if (readOnly) return;
    const dexNum = parseInt(newDex, 10);
    const costumeTrim = newCostumeName.trim();
    if (!dexNum || dexNum < 1 || dexNum > 1025 || !costumeTrim) return;
    const species = POKEDEX_BY_ID.get(dexNum);
    const item: CostumeItem = {
      id: `custom-${dexNum}-${Date.now()}`,
      dexId: dexNum,
      pokemonName: species?.name ?? `Pokémon #${dexNum}`,
      costumeName: costumeTrim,
      eventHint: newEventHint.trim() || 'Personalizado',
      isCustom: true,
    };
    onAddCustomCostume(item);
    setExpandedDex((prev) => ({ ...prev, [dexNum]: true }));
    setNewCostumeName('');
    setNewEventHint('');
    setShowAdd(false);
  };

  const toggleExpand = (dexId: number) => {
    setExpandedDex((prev) => ({ ...prev, [dexId]: !prev[dexId] }));
  };

  const cycleStatus = (item: CostumeItem, current: CostumeStatus) => {
    if (readOnly) return;
    const next: CostumeStatus =
      current === 'wanted' ? 'obtained' : current === 'obtained' ? 'ignored' : 'wanted';
    onUpdateStatus(item.id, next, `${item.pokemonName} (${item.costumeName}) -> ${STATUS_LABEL[next]}`);
  };

  const isSearching = search.trim().length > 0;

  return (
    <div className="space-y-3">
      {/* Unified Pokédex-style Search + Compact Pills */}
      <div className="space-y-2">
        <div className="flex gap-2">
          <div className="relative flex-1">
            <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder={`Buscar en ${speciesGroups.length} especies / ${allCostumes.length} disfraces...`}
              className="w-full pl-9 pr-9 py-2.5 rounded-xl bg-slate-900 border border-slate-800 text-sm focus:outline-none focus:border-cyan-400"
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
          {!readOnly && (
            <button
              type="button"
              onClick={() => setShowAdd((v) => !v)}
              className="px-3 rounded-xl bg-slate-900 border border-slate-800 text-xs font-bold text-cyan-300 flex items-center gap-1 shrink-0"
            >
              <Plus className="w-4 h-4" /> Nuevo
            </button>
          )}
        </div>

        <div className="flex gap-1.5 overflow-x-auto pb-0.5">
          {([
            ['all', `Disfraces (${category === 'hundo' ? '100%' : 'Shinies'}) · ${speciesGroups.length} especies`],
            ['wanted', `Faltan (${counts.wanted})`],
            ['obtained', `Tengo (${counts.obtained})`],
            ['ignored', `No quiero (${counts.ignored})`],
          ] as const).map(([key, label]) => (
            <button
              key={key}
              type="button"
              onClick={() => setFilterMode(key)}
              className={`shrink-0 px-3 py-1.5 rounded-full text-xs font-semibold border transition ${
                filterMode === key
                  ? category === 'hundo'
                    ? 'bg-cyan-500 text-slate-950 border-cyan-400'
                    : 'bg-amber-400 text-slate-950 border-amber-300'
                  : 'bg-slate-900 text-slate-300 border-slate-800'
              }`}
            >
              {label}
            </button>
          ))}
        </div>
      </div>

      {showAdd && !readOnly && (
        <form
          onSubmit={handleCreateCustom}
          className="bg-slate-900 border border-cyan-500/40 rounded-2xl p-3.5 space-y-2.5"
        >
          <div className="flex items-center justify-between">
            <span className="text-xs font-bold text-cyan-300">Añadir disfraz personalizado</span>
            <button type="button" onClick={() => setShowAdd(false)} className="text-slate-400">
              <X className="w-4 h-4" />
            </button>
          </div>
          <div className="grid grid-cols-3 gap-2">
            <input
              type="number"
              min={1}
              max={1025}
              value={newDex}
              onChange={(e) => setNewDex(e.target.value)}
              placeholder="Nº Dex"
              className="px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-xs font-mono"
              required
            />
            <input
              type="text"
              value={newCostumeName}
              onChange={(e) => setNewCostumeName(e.target.value)}
              placeholder="Nombre del disfraz"
              className="col-span-2 px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-xs"
              required
            />
          </div>
          <div className="flex gap-2">
            <input
              type="text"
              value={newEventHint}
              onChange={(e) => setNewEventHint(e.target.value)}
              placeholder="Evento (opcional)"
              className="flex-1 px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-xs"
            />
            <button
              type="submit"
              className="px-4 py-2 rounded-xl bg-cyan-500 text-slate-950 text-xs font-bold"
            >
              Guardar
            </button>
          </div>
        </form>
      )}

      {/* Species Cards Expanding into Unified 3-Column Pokédex Card Grids */}
      <div className="space-y-2">
        {speciesGroups.map((group) => {
          const isExpanded = isSearching || Boolean(expandedDex[group.dexId]);
          return (
            <section
              key={group.dexId}
              className="bg-slate-900/80 border border-slate-800 rounded-2xl overflow-hidden"
            >
              <div className="p-2.5 flex items-center justify-between gap-2">
                <button
                  type="button"
                  onClick={() => toggleExpand(group.dexId)}
                  className="flex items-center gap-2.5 min-w-0 flex-1 text-left"
                >
                  <img
                    src={getPokemonSpriteUrl(group.dexId, category === 'shiny')}
                    alt={group.pokemonName}
                    loading="lazy"
                    className="w-10 h-10 object-contain bg-slate-950 rounded-xl p-0.5 shrink-0 border border-slate-800"
                  />
                  <div className="min-w-0">
                    <div className="flex items-center gap-1.5">
                      <span className="font-bold text-xs truncate">{group.pokemonName}</span>
                      <span className="text-[10px] font-mono text-slate-400">
                        #{formatDexNumber(group.dexId)}
                      </span>
                    </div>
                    <div className="flex flex-wrap gap-1.5 text-[10px] text-slate-400">
                      <span>{group.items.length} disfraces</span>
                      {group.obtainedCount > 0 && (
                        <span className="text-emerald-300">· {group.obtainedCount} tengo</span>
                      )}
                      {group.ignoredCount > 0 && (
                        <span className="text-rose-300">· {group.ignoredCount} no quiero</span>
                      )}
                    </div>
                  </div>
                </button>

                <div className="flex items-center gap-1 shrink-0">
                  {!readOnly && (
                    <button
                      type="button"
                      onClick={() => {
                        setNewDex(String(group.dexId));
                        setShowAdd(true);
                      }}
                      title={`Añadir disfraz a ${group.pokemonName}`}
                      className="p-1.5 rounded-lg bg-slate-950 text-cyan-300 border border-slate-800"
                    >
                      <Plus className="w-3.5 h-3.5" />
                    </button>
                  )}
                  <button
                    type="button"
                    onClick={() => toggleExpand(group.dexId)}
                    aria-label={`Desplegar ${group.pokemonName}`}
                    className="p-1.5 rounded-lg bg-slate-950 text-slate-400 border border-slate-800"
                  >
                    <ChevronDown
                      className={`w-4 h-4 transition ${isExpanded ? '' : '-rotate-90'}`}
                    />
                  </button>
                </div>
              </div>

              {isExpanded && (
                <div className="p-2 border-t border-slate-800/80 grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
                  {group.items.map((item) => {
                    const st: CostumeStatus = statuses[item.id] ?? 'wanted';
                    const fallbackUrl = getPokemonSpriteUrl(item.dexId, category === 'shiny');
                    const iconUrl =
                      getCostumeIconUrl(item, category === 'shiny') ?? fallbackUrl;

                    return (
                      <div
                        key={item.id}
                        className={`rounded-xl border p-2 flex flex-col items-center justify-between transition ${
                          st === 'obtained'
                            ? 'border-emerald-500/60 bg-emerald-950/35 shadow-md'
                            : st === 'ignored'
                            ? 'border-rose-500/50 bg-rose-950/25 opacity-70'
                            : 'border-cyan-500/45 bg-cyan-950/25'
                        }`}
                      >
                        <button
                          type="button"
                          disabled={readOnly}
                          onClick={() => cycleStatus(item, st)}
                          className="w-full flex flex-col items-center text-center"
                        >
                          <div className="w-full flex items-center justify-between text-[9px] font-mono">
                            <span
                              className={
                                st === 'obtained'
                                  ? 'text-emerald-300'
                                  : st === 'ignored'
                                  ? 'text-rose-300'
                                  : 'text-cyan-300'
                              }
                            >
                              {st === 'wanted' ? 'Falta' : st === 'obtained' ? 'Tengo' : 'No'}
                            </span>
                            {st === 'obtained' ? (
                              <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                            ) : st === 'ignored' ? (
                              <Ban className="w-3.5 h-3.5 text-rose-400" />
                            ) : (
                              <Circle className="w-3.5 h-3.5 text-cyan-400" />
                            )}
                          </div>

                          <img
                            src={iconUrl}
                            alt={`${item.pokemonName} ${item.costumeName}`}
                            loading="lazy"
                            className="w-14 h-14 object-contain my-0.5 select-none"
                            onError={(e) => {
                              const img = e.currentTarget as HTMLImageElement;
                              if (img.src !== fallbackUrl) img.src = fallbackUrl;
                            }}
                          />

                          <div className="text-[11px] font-semibold leading-tight line-clamp-2">
                            {item.costumeName}
                          </div>
                          <div className="text-[9px] text-slate-400 truncate w-full mt-0.5">
                            {item.eventHint}
                          </div>
                        </button>

                        {!readOnly && (
                          <div className="mt-1.5 grid grid-cols-3 gap-0.5 w-full">
                            {(['wanted', 'obtained', 'ignored'] as CostumeStatus[]).map((opt) => (
                              <button
                                key={opt}
                                type="button"
                                onClick={() =>
                                  onUpdateStatus(
                                    item.id,
                                    opt,
                                    `${item.pokemonName} (${item.costumeName}) -> ${STATUS_LABEL[opt]}`
                                  )
                                }
                                className={`py-0.5 rounded text-[9px] font-bold transition ${
                                  st === opt
                                    ? opt === 'wanted'
                                      ? 'bg-cyan-500 text-slate-950'
                                      : opt === 'obtained'
                                      ? 'bg-emerald-500 text-slate-950'
                                      : 'bg-rose-500 text-white'
                                    : 'bg-slate-950/70 text-slate-500'
                                }`}
                              >
                                {opt === 'wanted' ? 'Falta' : opt === 'obtained' ? 'Tengo' : 'No quiero'}
                              </button>
                            ))}
                          </div>
                        )}

                        {item.isCustom && !readOnly && (
                          <button
                            type="button"
                            onClick={() => onDeleteCustomCostume(item.id)}
                            aria-label="Eliminar disfraz personalizado"
                            className="mt-1 text-[9px] text-rose-400 flex items-center gap-0.5"
                          >
                            <Trash2 className="w-2.5 h-2.5" /> Borrar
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

import React, { useMemo, useState } from 'react';
import { Shirt, Search, Plus, X, Trash2, ChevronDown } from 'lucide-react';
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

const STATUS_META: Record<
  CostumeStatus,
  { label: string; badge: string; activeBtn: string }
> = {
  wanted: {
    label: 'Me falta',
    badge: 'bg-cyan-500/20 text-cyan-200 border-cyan-400/40',
    activeBtn: 'bg-cyan-500 text-slate-950 font-bold',
  },
  obtained: {
    label: 'Ya lo tengo',
    badge: 'bg-emerald-500/20 text-emerald-200 border-emerald-400/40',
    activeBtn: 'bg-emerald-500 text-slate-950 font-bold',
  },
  ignored: {
    label: 'No lo quiero',
    badge: 'bg-rose-500/20 text-rose-200 border-rose-400/40',
    activeBtn: 'bg-rose-500 text-white font-bold',
  },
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
  // Track expanded species cards (collapsed by default for fast browsing across 130+ species)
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
      eventHint: newEventHint.trim() || 'Disfraz personalizado',
      isCustom: true,
    };
    onAddCustomCostume(item);
    setExpandedDex((prev) => ({ ...prev, [dexNum]: true }));
    setNewCostumeName('');
    setNewEventHint('');
    setShowAdd(false);
  };

  const openAddForSpecies = (dexId: number) => {
    setNewDex(String(dexId));
    setShowAdd(true);
  };

  const toggleExpand = (dexId: number) => {
    setExpandedDex((prev) => ({ ...prev, [dexId]: !prev[dexId] }));
  };

  const isSearching = search.trim().length > 0;

  return (
    <div className="space-y-4">
      <div className="bg-slate-900/80 border border-slate-800 rounded-2xl p-4 space-y-2">
        <div className="flex items-start justify-between gap-2">
          <div>
            <h2 className="text-sm font-bold flex items-center gap-2">
              <Shirt className="w-4 h-4 text-amber-400" />
              Disfraces ({category === 'hundo' ? 'Cienes 100%' : 'Shinies'}) · {speciesGroups.length} especies
            </h2>
            <p className="text-xs text-slate-400 mt-0.5">
              Catálogo completo ({allCostumes.length} disfraces oficiales con sus iconos reales). Toca cualquier especie (ej. Pikachu, Snorlax, Eevee) para abrir todos sus disfraces en la misma casilla.
            </p>
          </div>
          {!readOnly && (
            <button
              type="button"
              onClick={() => setShowAdd((v) => !v)}
              className="shrink-0 px-3 py-1.5 rounded-xl bg-amber-500/20 border border-amber-400/40 text-amber-200 text-xs font-bold flex items-center gap-1"
            >
              <Plus className="w-3.5 h-3.5" />
              Nuevo
            </button>
          )}
        </div>

        <div className="flex gap-1.5 overflow-x-auto pt-1">
          {([
            ['all', `Todos (${allCostumes.length})`],
            ['wanted', `🎯 Me faltan (${counts.wanted})`],
            ['obtained', `✅ Ya tengo (${counts.obtained})`],
            ['ignored', `🚫 No quiero (${counts.ignored})`],
          ] as const).map(([key, label]) => (
            <button
              key={key}
              type="button"
              onClick={() => setFilterMode(key)}
              className={`shrink-0 px-3 py-1.5 rounded-full text-xs font-semibold border transition ${
                filterMode === key
                  ? 'bg-amber-400 text-slate-950 border-amber-300'
                  : 'bg-slate-950 text-slate-300 border-slate-800'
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
          className="bg-slate-900 border border-amber-500/40 rounded-2xl p-4 space-y-3"
        >
          <div className="flex items-center justify-between">
            <span className="text-xs font-bold text-amber-300">Añadir disfraz personalizado</span>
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
              placeholder="Ej: Gorro de fiesta"
              className="col-span-2 px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-xs"
              required
            />
          </div>
          <div className="flex gap-2">
            <input
              type="text"
              value={newEventHint}
              onChange={(e) => setNewEventHint(e.target.value)}
              placeholder="Evento (opcional, ej: GO Fest 2026)"
              className="flex-1 px-3 py-2 rounded-xl bg-slate-950 border border-slate-700 text-xs"
            />
            <button
              type="submit"
              className="px-4 py-2 rounded-xl bg-amber-500 hover:bg-amber-400 text-slate-950 text-xs font-bold"
            >
              Guardar
            </button>
          </div>
        </form>
      )}

      <div className="relative">
        <Search className="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2" />
        <input
          type="text"
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          placeholder="Buscar especie o disfraz (Pikachu, Snorlax, Eevee, Halloween, cowboy)..."
          className="w-full pl-9 pr-9 py-2.5 rounded-xl bg-slate-900 border border-slate-800 text-sm focus:outline-none focus:border-amber-400"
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

      {speciesGroups.length === 0 ? (
        <div className="text-center py-8 bg-slate-900/50 rounded-2xl border border-slate-800 text-xs text-slate-400">
          No hay disfraces que coincidan con este filtro.
        </div>
      ) : (
        <div className="space-y-2.5">
          {speciesGroups.map((group) => {
            // Auto-expand when actively searching; otherwise follow user's toggle
            const isExpanded = isSearching || Boolean(expandedDex[group.dexId]);
            return (
              <section
                key={group.dexId}
                className="bg-slate-900/85 border border-slate-800 rounded-2xl overflow-hidden"
              >
                {/* Species Header */}
                <div className="p-3 flex items-center justify-between gap-2 bg-slate-950/60">
                  <button
                    type="button"
                    onClick={() => toggleExpand(group.dexId)}
                    className="flex items-center gap-3 min-w-0 flex-1 text-left"
                  >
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
                      </div>
                      <div className="flex flex-wrap gap-1.5 mt-1 text-[10px]">
                        <span className="px-1.5 py-0.5 rounded bg-slate-800 text-slate-300 font-semibold">
                          {group.items.length} {group.items.length === 1 ? 'disfraz' : 'disfraces'}
                        </span>
                        {group.wantedCount > 0 && (
                          <span className="px-1.5 py-0.5 rounded bg-cyan-500/15 text-cyan-200">
                            {group.wantedCount} faltan
                          </span>
                        )}
                        {group.obtainedCount > 0 && (
                          <span className="px-1.5 py-0.5 rounded bg-emerald-500/15 text-emerald-200">
                            {group.obtainedCount} tengo
                          </span>
                        )}
                        {group.ignoredCount > 0 && (
                          <span className="px-1.5 py-0.5 rounded bg-rose-500/15 text-rose-200">
                            {group.ignoredCount} no quiero
                          </span>
                        )}
                      </div>
                    </div>
                  </button>

                  <div className="flex items-center gap-1 shrink-0">
                    {!readOnly && (
                      <button
                        type="button"
                        onClick={() => openAddForSpecies(group.dexId)}
                        title={`Añadir disfraz a ${group.pokemonName}`}
                        className="p-1.5 rounded-lg bg-slate-900 hover:bg-slate-800 text-amber-300 border border-slate-800"
                      >
                        <Plus className="w-3.5 h-3.5" />
                      </button>
                    )}
                    <button
                      type="button"
                      onClick={() => toggleExpand(group.dexId)}
                      aria-label={`Desplegar ${group.pokemonName}`}
                      className="p-1.5 rounded-lg bg-slate-900 text-slate-400 hover:text-white border border-slate-800"
                    >
                      <ChevronDown
                        className={`w-4 h-4 transition ${isExpanded ? '' : '-rotate-90'}`}
                      />
                    </button>
                  </div>
                </div>

                {/* All Costume Options Nested Inside This Species Card */}
                {isExpanded && (
                  <div className="divide-y divide-slate-800/70 border-t border-slate-800/80">
                    {group.items.map((item) => {
                      const st: CostumeStatus = statuses[item.id] ?? 'wanted';
                      const iconUrl =
                        getCostumeIconUrl(item, category === 'shiny') ??
                        getPokemonSpriteUrl(item.dexId, category === 'shiny');
                      const fallbackUrl = getPokemonSpriteUrl(item.dexId, category === 'shiny');

                      return (
                        <div
                          key={item.id}
                          className="px-3 py-2.5 flex flex-col sm:flex-row sm:items-center justify-between gap-2"
                        >
                          <div className="flex items-center gap-2.5 min-w-0">
                            <img
                              src={iconUrl}
                              alt={`${item.pokemonName} ${item.costumeName}`}
                              loading="lazy"
                              className="w-11 h-11 object-contain bg-slate-950 rounded-xl p-0.5 shrink-0 border border-slate-800/80"
                              onError={(e) => {
                                const img = e.currentTarget as HTMLImageElement;
                                if (img.src !== fallbackUrl) {
                                  img.src = fallbackUrl;
                                }
                              }}
                            />
                            <div className="min-w-0">
                              <div className="flex items-center gap-1.5 flex-wrap">
                                <span className="text-xs font-semibold text-amber-100 leading-tight">
                                  {item.costumeName}
                                </span>
                                <span
                                  className={`px-1.5 py-0.5 rounded-full text-[9px] border shrink-0 ${STATUS_META[st].badge}`}
                                >
                                  {STATUS_META[st].label}
                                </span>
                              </div>
                              <div className="text-[11px] text-slate-400">{item.eventHint}</div>
                            </div>
                          </div>

                          <div className="flex items-center gap-1.5 shrink-0">
                            {(['wanted', 'obtained', 'ignored'] as CostumeStatus[]).map((option) => (
                              <button
                                key={option}
                                type="button"
                                disabled={readOnly}
                                onClick={() =>
                                  onUpdateStatus(
                                    item.id,
                                    option,
                                    `${item.pokemonName} (${item.costumeName}) -> ${STATUS_META[option].label}`
                                  )
                                }
                                className={`flex-1 sm:flex-initial px-2.5 py-1.5 rounded-lg text-[11px] transition ${
                                  st === option
                                    ? STATUS_META[option].activeBtn
                                    : 'bg-slate-950 text-slate-400 border border-slate-800 hover:text-slate-200'
                                }`}
                              >
                                {option === 'wanted'
                                  ? 'Falta'
                                  : option === 'obtained'
                                  ? 'Tengo'
                                  : 'No quiero'}
                              </button>
                            ))}
                            {item.isCustom && !readOnly && (
                              <button
                                type="button"
                                onClick={() => onDeleteCustomCostume(item.id)}
                                aria-label="Eliminar disfraz personalizado"
                                className="p-1.5 rounded-lg bg-slate-950 text-slate-400 hover:text-rose-400 border border-slate-800"
                              >
                                <Trash2 className="w-3.5 h-3.5" />
                              </button>
                            )}
                          </div>
                        </div>
                      );
                    })}
                  </div>
                )}
              </section>
            );
          })}
        </div>
      )}
    </div>
  );
};

import React, { useMemo, useState } from 'react';
import { Search, Plus, X, Trash2, CheckCircle2, Circle, Ban } from 'lucide-react';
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
  const [selectedDex, setSelectedDex] = useState<number | null>(null);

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

  const activeGroup = useMemo(
    () =>
      selectedDex !== null
        ? speciesGroups.find((g) => g.dexId === selectedDex) ?? null
        : null,
    [selectedDex, speciesGroups]
  );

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
    setSelectedDex(dexNum);
    setNewCostumeName('');
    setNewEventHint('');
    setShowAdd(false);
  };

  const cycleStatus = (item: CostumeItem, current: CostumeStatus) => {
    if (readOnly) return;
    const next: CostumeStatus =
      current === 'wanted' ? 'obtained' : current === 'obtained' ? 'ignored' : 'wanted';
    onUpdateStatus(
      item.id,
      next,
      `${item.pokemonName} (${item.costumeName}) -> ${STATUS_LABEL[next]}`
    );
  };

  return (
    <div className="space-y-3">
      {/* Same Search + Filter Bar as Pokédex */}
      <div className="space-y-2">
        <div className="flex gap-2">
          <div className="relative flex-1">
            <Search className="w-4 h-4 text-slate-500 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Buscar disfraz o Pokémon..."
              className="w-full pl-9 pr-9 py-2.5 rounded-xl bg-slate-900 border border-slate-800 text-sm focus:outline-none focus:border-cyan-400"
            />
            {search && (
              <button
                type="button"
                onClick={() => setSearch('')}
                className="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400"
              >
                <X className="w-4 h-4" />
              </button>
            )}
          </div>
          {!readOnly && (
            <button
              type="button"
              onClick={() => setShowAdd((v) => !v)}
              title="Añadir disfraz personalizado"
              className="px-3 rounded-xl bg-slate-900 border border-slate-800 text-slate-200 flex items-center justify-center shrink-0"
            >
              <Plus className="w-4 h-4" />
            </button>
          )}
        </div>

        <div className="flex gap-1.5 overflow-x-auto no-scrollbar pb-0.5">
          {(
            [
              [
                'all',
                `Disfraces (${category === 'hundo' ? '100%' : 'Shinies'}) · ${speciesGroups.length} especies`,
              ],
              ['wanted', `Me faltan (${counts.wanted})`],
              ['obtained', `Obtenidos (${counts.obtained})`],
              ['ignored', `No quiero (${counts.ignored})`],
            ] as const
          ).map(([key, label]) => (
            <button
              key={key}
              type="button"
              onClick={() => setFilterMode(key)}
              className={`shrink-0 px-3 py-1.5 rounded-full text-xs font-medium border transition ${
                filterMode === key
                  ? 'bg-cyan-500/20 border-cyan-400 text-cyan-200'
                  : 'bg-slate-900 border-slate-800 text-slate-400'
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        {showAdd && !readOnly && (
          <form
            onSubmit={handleCreateCustom}
            className="p-3 rounded-2xl bg-slate-900 border border-slate-800 space-y-2"
          >
            <div className="flex gap-2">
              <input
                type="number"
                min={1}
                max={1025}
                value={newDex}
                onChange={(e) => setNewDex(e.target.value)}
                placeholder="# Dex"
                className="w-20 px-2.5 py-1.5 rounded-xl bg-slate-950 border border-slate-800 text-xs"
              />
              <input
                type="text"
                value={newCostumeName}
                onChange={(e) => setNewCostumeName(e.target.value)}
                placeholder="Nombre del disfraz"
                className="flex-1 px-2.5 py-1.5 rounded-xl bg-slate-950 border border-slate-800 text-xs"
              />
            </div>
            <div className="flex gap-2">
              <input
                type="text"
                value={newEventHint}
                onChange={(e) => setNewEventHint(e.target.value)}
                placeholder="Evento (opcional)"
                className="flex-1 px-2.5 py-1.5 rounded-xl bg-slate-950 border border-slate-800 text-xs"
              />
              <button
                type="submit"
                className="px-3.5 py-1.5 rounded-xl bg-cyan-500 text-slate-950 font-bold text-xs"
              >
                Guardar
              </button>
            </div>
          </form>
        )}
      </div>

      {/* Unified 3-column Pokédex Square Card Grid */}
      <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2.5">
        {speciesGroups.map((group) => {
          const allDone = group.wantedCount === 0;
          return (
            <button
              key={group.dexId}
              type="button"
              aria-label={`Desplegar ${group.pokemonName}`}
              onClick={() => setSelectedDex(group.dexId)}
              className={`relative rounded-2xl border p-2.5 flex flex-col items-center text-center transition active:scale-95 ${
                allDone
                  ? 'bg-slate-900/50 border-slate-800/80 opacity-65'
                  : 'bg-slate-900 border-slate-800 hover:border-cyan-400/60'
              }`}
            >
              <div className="w-full flex items-center justify-between text-[10px] text-slate-400">
                <span className="font-mono">#{formatDexNumber(group.dexId)}</span>
                {allDone ? (
                  <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                ) : (
                  <span className="font-mono text-[10px] text-slate-300">
                    {group.items.length}
                  </span>
                )}
              </div>

              <img
                src={getPokemonSpriteUrl(group.dexId, category === 'shiny')}
                alt={group.pokemonName}
                loading="lazy"
                className="w-16 h-16 object-contain my-1"
              />

              <div className="text-xs font-semibold truncate w-full text-slate-100">
                {group.pokemonName}
              </div>

              <div className="text-[10px] text-slate-400 truncate w-full mt-0.5">
                {group.wantedCount > 0 ? `Faltan ${group.wantedCount}` : 'Completo'}
              </div>
            </button>
          );
        })}
      </div>

      {speciesGroups.length === 0 && (
        <div className="text-center py-10 text-xs text-slate-400">
          No hay disfraces que coincidan con el filtro.
        </div>
      )}

      {/* Clean Modal Sheet for Selected Species Costumes */}
      {activeGroup && (
        <div
          className="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
          onClick={() => setSelectedDex(null)}
        >
          <div
            className="w-full max-w-lg max-h-[82vh] overflow-y-auto bg-slate-900 border border-slate-800 rounded-2xl p-4 space-y-3"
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
                  <h3 className="text-sm font-bold text-slate-100">
                    #{formatDexNumber(activeGroup.dexId)} {activeGroup.pokemonName}
                  </h3>
                  <p className="text-[11px] text-slate-400">
                    {activeGroup.items.length}{' '}
                    {activeGroup.items.length === 1 ? 'disfraz' : 'disfraces'}
                  </p>
                </div>
              </div>
              <button
                type="button"
                onClick={() => setSelectedDex(null)}
                className="p-1.5 rounded-lg bg-slate-800 text-slate-300"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <div className="grid grid-cols-3 gap-2">
              {activeGroup.items.map((item) => {
                const st: CostumeStatus = statuses[item.id] ?? 'wanted';
                const spriteUrl = getCostumeIconUrl(item, category === 'shiny');
                const fallbackUrl = getPokemonSpriteUrl(item.dexId, category === 'shiny');

                return (
                  <div
                    key={item.id}
                    className={`rounded-2xl border p-2 flex flex-col items-center text-center transition ${
                      st === 'wanted'
                        ? 'bg-slate-950 border-slate-800'
                        : st === 'obtained'
                        ? 'bg-slate-950/60 border-emerald-500/35 opacity-80'
                        : 'bg-slate-950/40 border-slate-800/60 opacity-50'
                    }`}
                  >
                    <div className="w-full flex items-center justify-between">
                      {item.isCustom && !readOnly ? (
                        <button
                          type="button"
                          onClick={() => onDeleteCustomCostume(item.id)}
                          title="Eliminar disfraz"
                          className="text-slate-500 hover:text-rose-400"
                        >
                          <Trash2 className="w-3 h-3" />
                        </button>
                      ) : (
                        <span />
                      )}
                      {st === 'obtained' ? (
                        <CheckCircle2 className="w-3.5 h-3.5 text-emerald-400" />
                      ) : st === 'ignored' ? (
                        <Ban className="w-3.5 h-3.5 text-slate-500" />
                      ) : (
                        <Circle className="w-3.5 h-3.5 text-slate-500" />
                      )}
                    </div>

                    <button
                      type="button"
                      disabled={readOnly}
                      onClick={() => cycleStatus(item, st)}
                      className="w-full flex flex-col items-center"
                    >
                      <img
                        src={spriteUrl ?? fallbackUrl}
                        alt={`${item.pokemonName} ${item.costumeName}`}
                        loading="lazy"
                        onError={(e) => {
                          const el = e.currentTarget;
                          if (el.src !== fallbackUrl) el.src = fallbackUrl;
                        }}
                        className="w-14 h-14 object-contain my-1"
                      />
                      <div className="text-[11px] font-semibold leading-tight text-slate-100 line-clamp-2 min-h-[26px]">
                        {item.costumeName}
                      </div>
                    </button>

                    {!readOnly && (
                      <div className="mt-1.5 flex gap-1 w-full">
                        <button
                          type="button"
                          onClick={() =>
                            onUpdateStatus(
                              item.id,
                              st === 'obtained' ? 'wanted' : 'obtained',
                              `${item.pokemonName} (${item.costumeName}) -> ${STATUS_LABEL[st === 'obtained' ? 'wanted' : 'obtained']}`
                            )
                          }
                          className={`flex-1 py-1 rounded-lg text-[9px] font-semibold border ${
                            st === 'obtained'
                              ? 'bg-emerald-500/20 border-emerald-400 text-emerald-200'
                              : 'bg-slate-900 border-slate-800 text-slate-300'
                          }`}
                        >
                          {st === 'obtained' ? 'Falta' : 'Tengo'}
                        </button>
                        <button
                          type="button"
                          onClick={() =>
                            onUpdateStatus(
                              item.id,
                              'ignored',
                              `${item.pokemonName} (${item.costumeName}) -> ${STATUS_LABEL.ignored}`
                            )
                          }
                          className={`flex-1 py-1 rounded-lg text-[9px] font-semibold border ${
                            st === 'ignored'
                              ? 'bg-slate-700 border-slate-500 text-white'
                              : 'bg-slate-900 border-slate-800 text-slate-400'
                          }`}
                        >
                          No quiero
                        </button>
                      </div>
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

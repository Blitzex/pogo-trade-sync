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

function formatHomeNumber(id: number): string {
  return String(id).padStart(4, '0');
}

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
  const [filterMode, setFilterMode] = useState<'wanted' | 'all' | 'obtained' | 'ignored'>('wanted');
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

  const totalSpeciesCount = useMemo(
    () => new Set(allCostumes.map((c) => c.dexId)).size,
    [allCostumes]
  );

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

    const statusRank = (id: string) => {
      const st = statuses[id] ?? 'wanted';
      return st === 'wanted' ? 0 : st === 'obtained' ? 1 : 2;
    };

    return Array.from(map.values())
      .map((g) => ({
        ...g,
        items: [...g.items].sort((a, b) => statusRank(a.id) - statusRank(b.id)),
      }))
      .sort((a, b) => {
        const aMissing = a.wantedCount > 0 ? 0 : 1;
        const bMissing = b.wantedCount > 0 ? 0 : 1;
        if (aMissing !== bMissing) return aMissing - bMissing;
        return a.dexId - b.dexId;
      });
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
    <div className="space-y-2.5">
      {/* Exact Pokémon HOME Search + Filter Bar */}
      <div className="rounded-2xl overflow-hidden border border-zinc-200/80 shadow-sm">
        <div className="team-btn px-3 py-2 flex items-center gap-2">
          <Search className="w-4 h-4 shrink-0 opacity-90" />
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder="Buscar disfraz, clon, película o Pokémon..."
            className="flex-1 bg-transparent text-xs font-semibold placeholder:opacity-75 focus:outline-none min-w-0"
          />
          {search && (
            <button type="button" onClick={() => setSearch('')} className="p-0.5">
              <X className="w-3.5 h-3.5" />
            </button>
          )}
          {!readOnly && (
            <button
              type="button"
              onClick={() => setShowAdd((v) => !v)}
              title="Añadir disfraz personalizado"
              className="w-6 h-6 rounded-full bg-black/15 flex items-center justify-center shrink-0"
            >
              <Plus className="w-3.5 h-3.5" />
            </button>
          )}
        </div>

        <div className="bg-white px-2.5 py-2 flex items-center gap-1.5 overflow-x-auto no-scrollbar">
          {(
            [
              ['wanted', `Faltan (${counts.wanted})`],
              [
                'all',
                `Disfraces (${category === 'hundo' ? '100%' : 'Shinies'}) · ${totalSpeciesCount} especies`,
              ],
              ['obtained', `Tengo (${counts.obtained})`],
              ['ignored', `No quiero (${counts.ignored})`],
            ] as const
          ).map(([key, label]) => (
            <button
              key={key}
              type="button"
              onClick={() => setFilterMode(key)}
              className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-bold border transition ${
                filterMode === key
                  ? 'team-pill-active'
                  : 'bg-zinc-100 border-transparent text-zinc-500'
              }`}
            >
              {label}
            </button>
          ))}
        </div>
      </div>

      {showAdd && !readOnly && (
        <form onSubmit={handleCreateCustom} className="soft-card rounded-2xl p-3 space-y-2">
          <div className="flex gap-2">
            <input
              type="number"
              min={1}
              max={1025}
              value={newDex}
              onChange={(e) => setNewDex(e.target.value)}
              placeholder="# Dex"
              className="w-20 px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900"
            />
            <input
              type="text"
              value={newCostumeName}
              onChange={(e) => setNewCostumeName(e.target.value)}
              placeholder="Nombre del disfraz"
              className="flex-1 px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900"
            />
          </div>
          <div className="flex gap-2">
            <input
              type="text"
              value={newEventHint}
              onChange={(e) => setNewEventHint(e.target.value)}
              placeholder="Evento (opcional)"
              className="flex-1 px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900"
            />
            <button type="submit" className="px-4 py-1.5 rounded-full team-btn font-bold text-xs">
              Guardar
            </button>
          </div>
        </form>
      )}

      {/* Exact Pokémon HOME 3-Column Square Cards */}
      <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
        {speciesGroups.map((group) => {
          const allDone = group.wantedCount === 0;
          const previewUrl =
            group.items.length === 1
              ? getCostumeIconUrl(group.items[0], category === 'shiny') ??
                getPokemonSpriteUrl(group.dexId, category === 'shiny')
              : getPokemonSpriteUrl(group.dexId, category === 'shiny');
          const fallbackUrl = getPokemonSpriteUrl(group.dexId, category === 'shiny');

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
                  <span className="font-mono">{group.items.length}</span>
                )}
              </div>

              <div className="w-full px-1.5 pt-2 pb-1.5 flex flex-col items-center text-center">
                <img
                  src={previewUrl}
                  alt={group.pokemonName}
                  loading="lazy"
                  onError={(e) => {
                    const el = e.currentTarget;
                    if (el.src !== fallbackUrl) el.src = fallbackUrl;
                  }}
                  className="w-20 h-20 object-contain"
                />
                <div className="text-[11px] font-bold truncate w-full text-zinc-900 mt-1">
                  {group.pokemonName}
                </div>
                <div className="text-[9px] text-zinc-500 truncate w-full">
                  {group.items.length === 1
                    ? group.items[0].costumeName
                    : group.wantedCount > 0
                    ? `Faltan ${group.wantedCount}`
                    : 'Completo'}
                </div>
              </div>
            </button>
          );
        })}
      </div>

      {/* Modal Sheet for Selected Species Costumes */}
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
                    {activeGroup.items.length}{' '}
                    {activeGroup.items.length === 1 ? 'disfraz' : 'disfraces'}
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
              {activeGroup.items.map((item) => {
                const st: CostumeStatus = statuses[item.id] ?? 'wanted';
                const spriteUrl = getCostumeIconUrl(item, category === 'shiny');
                const fallbackUrl = getPokemonSpriteUrl(item.dexId, category === 'shiny');

                return (
                  <div
                    key={item.id}
                    className={`rounded-xl border p-2 flex flex-col items-center text-center transition ${
                      st === 'wanted'
                        ? 'bg-zinc-50 border-zinc-200/90'
                        : st === 'obtained'
                        ? 'bg-emerald-50 border-emerald-200'
                        : 'bg-zinc-100 border-zinc-200 opacity-55'
                    }`}
                  >
                    <div className="w-full flex items-center justify-between">
                      {item.isCustom && !readOnly ? (
                        <button
                          type="button"
                          onClick={() => onDeleteCustomCostume(item.id)}
                          title="Eliminar disfraz"
                          className="text-zinc-400 hover:text-rose-500"
                        >
                          <Trash2 className="w-3 h-3" />
                        </button>
                      ) : (
                        <span />
                      )}
                      {st === 'obtained' ? (
                        <CheckCircle2 className="w-3.5 h-3.5 text-emerald-500" />
                      ) : st === 'ignored' ? (
                        <Ban className="w-3.5 h-3.5 text-zinc-400" />
                      ) : (
                        <Circle className="w-3.5 h-3.5 text-zinc-400" />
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
                        className="w-16 h-16 object-contain my-0.5"
                      />
                      <div className="text-[11px] font-bold leading-tight text-zinc-900 line-clamp-2 min-h-[26px]">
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
                          className={`flex-1 py-1 rounded-full text-[9px] font-bold border ${
                            st === 'obtained'
                              ? 'bg-emerald-600 border-emerald-600 text-white'
                              : 'bg-white border-zinc-200 text-zinc-700'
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
                          className={`flex-1 py-1 rounded-full text-[9px] font-bold border ${
                            st === 'ignored'
                              ? 'bg-zinc-700 border-zinc-700 text-white'
                              : 'bg-white border-zinc-200 text-zinc-500'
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

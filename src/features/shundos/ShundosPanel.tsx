import React, { useMemo, useState } from 'react';
import { Search, Sparkles, X, CheckCircle2 } from 'lucide-react';
import { POKEDEX, formatDexNumber, getPokemonSpriteUrl } from '../../data/pokedex';
import { normalizeToken } from '../../data/vivillon';
import { ES_STRINGS } from '../../i18n/es';

interface ShundosPanelProps {
  shundos: number[];
  readOnly: boolean;
  ownerName?: string;
  onChange: (next: number[], summary: string) => void;
}

export const ShundosPanel: React.FC<ShundosPanelProps> = React.memo(
  ({ shundos, readOnly, ownerName, onChange }) => {
    const [search, setSearch] = useState('');
    const [onlyOwned, setOnlyOwned] = useState(shundos.length > 0 && readOnly);
    const [visibleLimit, setVisibleLimit] = useState(60);

    const ownedSet = useMemo(() => new Set(shundos), [shundos]);

    const filtered = useMemo(() => {
      const q = normalizeToken(search);
      return POKEDEX.filter((p) => {
        if (onlyOwned && !ownedSet.has(p.id)) return false;
        if (!q) return true;
        return (
          normalizeToken(p.name).includes(q) ||
          String(p.id) === q ||
          formatDexNumber(p.id).includes(q)
        );
      }).sort((a, b) => {
        // Owned Shundos float to the top so the showcase looks great immediately
        const aHas = ownedSet.has(a.id) ? 0 : 1;
        const bHas = ownedSet.has(b.id) ? 0 : 1;
        if (aHas !== bHas) return aHas - bHas;
        return a.id - b.id;
      });
    }, [search, onlyOwned, ownedSet]);

    const toggleShundo = (dexId: number, name: string) => {
      if (readOnly) return;
      const has = ownedSet.has(dexId);
      const next = has
        ? shundos.filter((id) => id !== dexId)
        : [...shundos, dexId].sort((a, b) => a - b);
      onChange(next, has ? `Quitado Shundo: ${name}` : `¡Nuevo Shundo 100% ★!: ${name}`);
    };

    const shown = filtered.slice(0, visibleLimit);

    return (
      <div className="space-y-3">
        {/* Header Card */}
        <div className="soft-card rounded-3xl p-4 space-y-2.5 border border-amber-400/25">
          <div className="flex items-center justify-between gap-2">
            <div className="flex items-center gap-2.5 min-w-0">
              <div className="w-9 h-9 rounded-2xl bg-amber-400/20 text-amber-400 flex items-center justify-center shrink-0">
                <Sparkles className="w-5 h-5" />
              </div>
              <div className="min-w-0">
                <div className="text-sm font-black text-zinc-900 truncate">
                  {ownerName ? `Shundos de ${ownerName}` : ES_STRINGS.shundos.title}
                </div>
                <div className="text-[11px] text-zinc-500">{ES_STRINGS.shundos.subtitle}</div>
              </div>
            </div>
            <span className="px-2.5 py-1 rounded-full bg-amber-400/20 text-amber-400 text-xs font-black shrink-0">
              {ES_STRINGS.shundos.countLabel(shundos.length)}
            </span>
          </div>

          {/* Search + Owned Filter */}
          <div className="flex items-center gap-2">
            <div className="relative flex-1 min-w-0">
              <Search className="w-3.5 h-3.5 text-zinc-400 absolute left-3 top-1/2 -translate-y-1/2" />
              <input
                type="text"
                value={search}
                onChange={(e) => {
                  setSearch(e.target.value);
                  setVisibleLimit(60);
                }}
                placeholder={ES_STRINGS.shundos.searchPlaceholder}
                className="w-full pl-8 pr-7 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900 placeholder:text-zinc-400 focus:outline-none"
              />
              {search && (
                <button
                  type="button"
                  onClick={() => setSearch('')}
                  className="absolute right-2.5 top-1/2 -translate-y-1/2 text-zinc-400"
                >
                  <X className="w-3.5 h-3.5" />
                </button>
              )}
            </div>
            <button
              type="button"
              onClick={() => setOnlyOwned((v) => !v)}
              className={`px-3 py-2 rounded-full text-[11px] font-bold shrink-0 border transition ${
                onlyOwned ? 'team-pill-active' : 'bg-zinc-100 border-transparent text-zinc-600'
              }`}
            >
              {onlyOwned ? ES_STRINGS.shundos.onlyOwned : ES_STRINGS.shundos.showAll}
            </button>
          </div>
        </div>

        {/* 3-Column Showcase Grid */}
        {shown.length === 0 ? (
          <div className="soft-card rounded-3xl p-6 text-center text-xs text-zinc-500">
            {ES_STRINGS.shundos.empty}
          </div>
        ) : (
          <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
            {shown.map((p) => {
              const has = ownedSet.has(p.id);
              return (
                <button
                  key={p.id}
                  type="button"
                  disabled={readOnly}
                  onClick={() => toggleShundo(p.id, p.name)}
                  className={`rounded-2xl overflow-hidden border transition flex flex-col items-center p-2 text-center active:scale-95 ${
                    has
                      ? 'bg-gradient-to-b from-amber-500/20 to-rose-500/15 border-amber-400/60 shadow-xs'
                      : 'bg-zinc-100/75 border-zinc-200/60 opacity-65'
                  }`}
                >
                  <div className="w-full flex items-center justify-between text-[9.5px] font-mono font-bold">
                    <span className={has ? 'text-amber-400' : 'text-zinc-500'}>
                      #{formatDexNumber(p.id)}
                    </span>
                    {has ? (
                      <span className="px-1.5 py-0.5 rounded-full bg-amber-400 text-zinc-950 text-[8.5px] font-black">
                        100% ★
                      </span>
                    ) : (
                      <CheckCircle2 className="w-3 h-3 text-zinc-400 opacity-30" />
                    )}
                  </div>
                  <img
                    src={getPokemonSpriteUrl(p.id, true)}
                    alt={p.name}
                    loading="lazy"
                    decoding="async"
                    className="w-16 h-16 object-contain my-0.5"
                  />
                  <div className="text-[11px] font-bold text-zinc-900 truncate w-full">
                    {p.name}
                  </div>
                </button>
              );
            })}
          </div>
        )}

        {filtered.length > visibleLimit && (
          <button
            type="button"
            onClick={() => setVisibleLimit((n) => n + 90)}
            className="w-full py-2.5 rounded-full soft-card text-xs font-bold text-zinc-700"
          >
            Mostrar más ({filtered.length - visibleLimit} restantes)
          </button>
        )}
      </div>
    );
  }
);
ShundosPanel.displayName = 'ShundosPanel';

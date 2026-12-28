import React from 'react';
import { Search, X, ChevronDown, ChevronUp } from 'lucide-react';
import { useI18n } from '../i18n/useI18n';

export interface DexFilterPill<T extends string = string> {
  key: T;
  label: string;
}

export interface DexFilterBarProps<
  TFilter extends string = string,
  TView extends string = string,
> {
  search?: string;
  onSearchChange?: (value: string) => void;
  searchPlaceholder?: string;
  viewTabs?: ReadonlyArray<DexFilterPill<TView>>;
  activeView?: TView;
  onViewChange?: (view: TView) => void;
  filterPills: ReadonlyArray<DexFilterPill<TFilter>>;
  activeFilter: TFilter;
  onFilterChange: (filter: TFilter) => void;
  showCollapseToggle?: boolean;
  allExpanded?: boolean;
  onToggleExpandAll?: () => void;
  extraRightControl?: React.ReactNode;
  /** Optional extra pills appended at the end of the filter strip */
  extraFilterPills?: React.ReactNode;
  /** Optional secondary filter strip rendered below the main pills */
  subBar?: React.ReactNode;
}

/**
 * Shared search + view-tab + filter-pill header bar used across Pokédex sub-panels
 * (MegaDex, GigaDex, Unown, Forms, Shundos/Nundos) for 100% consistent spacing,
 * border styling, and missing-first pill ergonomics.
 */
export function DexFilterBar<TFilter extends string = string, TView extends string = string>({
  search,
  onSearchChange,
  searchPlaceholder,
  viewTabs,
  activeView,
  onViewChange,
  filterPills,
  activeFilter,
  onFilterChange,
  showCollapseToggle = false,
  allExpanded = false,
  onToggleExpandAll,
  extraRightControl,
  extraFilterPills,
  subBar,
}: DexFilterBarProps<TFilter, TView>): React.ReactElement {
  const { t } = useI18n();

  return (
    <div className="rounded-2xl border border-zinc-200/80 shadow-sm bg-white p-2.5 space-y-2">
      {onSearchChange !== undefined && (
        <div className="flex items-center gap-1.5">
          <div className="relative flex-1 min-w-0">
            <Search className="w-3.5 h-3.5 text-zinc-400 absolute left-3 top-1/2 -translate-y-1/2" />
            <input
              type="text"
              value={search ?? ''}
              onChange={(e) => onSearchChange(e.target.value)}
              placeholder={
                searchPlaceholder ?? t('Buscar Pokémon...', 'Search Pokémon...', 'ポケモンを検索...')
              }
              className="w-full pl-8 pr-8 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900 placeholder:text-zinc-400 outline-none focus:ring-2 focus:ring-sky-500/40"
            />
            {search && (
              <button
                type="button"
                onClick={() => onSearchChange('')}
                className="absolute right-2.5 top-1/2 -translate-y-1/2 text-zinc-400 hover:text-zinc-600"
                aria-label={t('Limpiar búsqueda', 'Clear search', '検索をクリア')}
              >
                <X className="w-3.5 h-3.5" />
              </button>
            )}
          </div>
          {showCollapseToggle && onToggleExpandAll && (
            <button
              type="button"
              onClick={onToggleExpandAll}
              className="shrink-0 px-2.5 py-1.5 rounded-full bg-zinc-100 text-[11px] font-bold text-zinc-600 flex items-center gap-1"
            >
              {allExpanded ? (
                <ChevronUp className="w-3.5 h-3.5" />
              ) : (
                <ChevronDown className="w-3.5 h-3.5" />
              )}
              {allExpanded
                ? t('Plegar', 'Collapse', '閉じる')
                : t('Abrir', 'Expand', '開く')}
            </button>
          )}
          {extraRightControl}
        </div>
      )}

      {viewTabs && viewTabs.length > 0 && onViewChange && (
        <div className="flex items-center gap-1.5">
          {viewTabs.map((tab) => (
            <button
              key={tab.key}
              type="button"
              onClick={() => onViewChange(tab.key)}
              className={`flex-1 py-1 rounded-full text-[11px] font-bold border transition ${
                activeView === tab.key
                  ? 'team-pill-active'
                  : 'bg-zinc-100 border-transparent text-zinc-500'
              }`}
            >
              {tab.label}
            </button>
          ))}
        </div>
      )}

      <div className="flex items-center gap-1.5 overflow-x-auto no-scrollbar">
        {filterPills.map((pill) => (
          <button
            key={pill.key}
            type="button"
            onClick={() => onFilterChange(pill.key)}
            className={`shrink-0 px-3 py-1 rounded-full text-[11px] font-bold border transition ${
              activeFilter === pill.key
                ? 'team-pill-active'
                : 'bg-zinc-100 border-transparent text-zinc-500'
            }`}
          >
            {pill.label}
          </button>
        ))}
        {extraFilterPills}
      </div>

      {subBar}
    </div>
  );
}

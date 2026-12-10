import React, { useMemo } from 'react';
import { Sparkles, CalendarDays } from 'lucide-react';
import { ES_STRINGS } from '../../i18n/es';
import {
  getActiveBonusesForDate,
  loadCachedBonusOverride,
  type DailyBonusItem,
} from './dailyBonusEngine';

interface DailyBonusBannerProps {
  compact?: boolean;
}

const ACCENT_STYLES: Record<DailyBonusItem['accent'], string> = {
  emerald: 'bg-emerald-500/12 border-emerald-500/30 text-emerald-300',
  amber: 'bg-amber-500/12 border-amber-500/30 text-amber-300',
  sky: 'bg-sky-500/12 border-sky-500/30 text-sky-300',
  violet: 'bg-violet-500/12 border-violet-500/30 text-violet-300',
  rose: 'bg-rose-500/12 border-rose-500/30 text-rose-300',
};

export const DailyBonusBanner: React.FC<DailyBonusBannerProps> = React.memo(({ compact = false }) => {
  const bonuses = useMemo(() => {
    const override = loadCachedBonusOverride();
    return getActiveBonusesForDate(new Date(), override);
  }, []);

  const primary = bonuses[0];
  const secondary = bonuses[1];

  if (!primary) return null;

  return (
    <div className={`rounded-2xl border p-3 space-y-1.5 ${ACCENT_STYLES[primary.accent]}`}>
      <div className="flex items-center justify-between gap-2">
        <div className="flex items-center gap-1.5 text-[11px] font-black uppercase tracking-wider">
          <Sparkles className="w-3.5 h-3.5 shrink-0" />
          <span>{ES_STRINGS.bonuses.sectionTitle}</span>
        </div>
        <span className="text-[10px] font-bold opacity-80 flex items-center gap-1">
          <CalendarDays className="w-3 h-3 shrink-0" />
          {ES_STRINGS.bonuses.dailyDiscovery}
        </span>
      </div>

      <div className="text-xs font-extrabold text-zinc-900">{primary.title}</div>
      <div className="text-[11px] text-zinc-600 leading-snug">{primary.subtitle}</div>

      {!compact && secondary && (
        <div className="pt-1 border-t border-current/15 text-[10.5px] text-zinc-500 leading-snug">
          <strong className="text-zinc-700">{secondary.title}:</strong> {secondary.subtitle}
        </div>
      )}
    </div>
  );
});
DailyBonusBanner.displayName = 'DailyBonusBanner';

import React, { useEffect, useMemo, useState } from 'react';
import { Sparkles, ChevronDown, ChevronUp } from 'lucide-react';
import {
  getActiveBonusesForDate,
  loadCachedBonusOverride,
  type DailyBonusItem,
} from './dailyBonusEngine';
import {
  refreshDataCatalog,
  subscribeDataCatalogUpdates,
} from '../../services/dataCatalogService';
import { useI18n } from '../../i18n/useI18n';

let catalogAutoSyncedThisSession = false;

interface DailyBonusBannerProps {
  compact?: boolean;
}

const ACCENT_STYLES: Record<DailyBonusItem['accent'], string> = {
  emerald: 'bg-emerald-500/12 border-emerald-500/35 text-emerald-400',
  amber: 'bg-amber-500/12 border-amber-500/35 text-amber-400',
  sky: 'bg-sky-500/12 border-sky-500/35 text-sky-400',
  violet: 'bg-violet-500/12 border-violet-500/35 text-violet-400',
  rose: 'bg-rose-500/12 border-rose-500/35 text-rose-400',
};

export const DailyBonusBanner: React.FC<DailyBonusBannerProps> = React.memo(({ compact = false }) => {
  const { lang, t } = useI18n();
  const [expanded, setExpanded] = useState(false);
  const [catalogTick, setCatalogTick] = useState(0);

  useEffect(() => {
    const unsub = subscribeDataCatalogUpdates(() => setCatalogTick((t) => t + 1));
    if (!catalogAutoSyncedThisSession) {
      catalogAutoSyncedThisSession = true;
      void refreshDataCatalog();
    }
    return unsub;
  }, []);

  const bonuses = useMemo(() => {
    const override = loadCachedBonusOverride();
    return getActiveBonusesForDate(new Date(), override, lang);
  }, [catalogTick, lang]);

  const primary = bonuses[0];
  const secondary = bonuses[1];

  if (!primary) return null;

  return (
    <button
      type="button"
      onClick={() => secondary && setExpanded((v) => !v)}
      className={`w-full text-left rounded-xl border px-2.5 py-1.5 transition ${ACCENT_STYLES[primary.accent]}`}
    >
      <div className="flex items-center justify-between gap-2">
        <div className="flex items-center gap-1.5 min-w-0">
          <Sparkles className="w-3 h-3 shrink-0" />
          <span className="text-[11px] font-extrabold text-zinc-900 truncate">
            {primary.title}
          </span>
        </div>
        {secondary && !compact && (
          <span className="text-[10px] font-bold opacity-80 flex items-center gap-0.5 shrink-0">
            {t('Hoy', 'Today')}
            {expanded ? <ChevronUp className="w-3 h-3" /> : <ChevronDown className="w-3 h-3" />}
          </span>
        )}
      </div>
      <div className="text-[10px] text-zinc-600 leading-tight truncate mt-0.5">
        {primary.subtitle}
      </div>

      {expanded && secondary && !compact && (
        <div className="mt-1.5 pt-1 border-t border-current/20 text-[10px] text-zinc-600 leading-snug">
          <strong className="text-zinc-900">{secondary.title}:</strong> {secondary.subtitle}
        </div>
      )}
    </button>
  );
});
DailyBonusBanner.displayName = 'DailyBonusBanner';

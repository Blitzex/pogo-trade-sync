import React, { useEffect, useMemo, useState } from 'react';
import {
  Trophy,
  Plus,
  Minus,
  SlidersHorizontal,
  Share2,
  RotateCcw,
  UserPlus,
  Users,
  Trash2,
  Crown,
  Check,
  History,
  Undo2,
  Clock,
  AlertTriangle,
  ChevronDown,
  ChevronUp,
} from 'lucide-react';
import {
  COMPETITION_GROUP_LABELS,
  COMPETITION_PRESETS,
  DEFAULT_COMPETITION_RULES,
  applyPresetToRules,
  computeDayScore,
  computePlayerTotals,
} from '../data/competitionTemplates';
import { useI18n } from '../i18n/useI18n';
import { copyTextToClipboard } from '../services/storageService';
import type {
  CompetitionDayKey,
  CompetitionPresetId,
  CompetitionRule,
  CompetitionRuleGroup,
  CompetitionState,
  MemberSnapshot,
  TrainerProfile,
} from '../types/appTypes';

interface CompetitionPanelProps {
  competition: CompetitionState;
  activeProfile: TrainerProfile;
  remoteMembers: Record<string, MemberSnapshot>;
  onOpenFriends?: () => void;
  onChange: (next: CompetitionState) => void;
  onToast: (msg: string) => void;
}

type CompSubTab = 'capture' | 'ranking' | 'rules';

const GROUP_ORDER: CompetitionRuleGroup[] = [
  'wild',
  'special',
  'raid',
  'background',
  'mighty',
  'custom',
];

const EN_GROUP_LABELS: Record<CompetitionRuleGroup, string> = {
  wild: 'Wild & Penalties',
  special: 'Specials & Regionals',
  raid: 'Raids & Legendaries',
  background: 'Special Backgrounds',
  mighty: 'Mighty Pokémon (Wild Area)',
  custom: 'Custom Rules',
};

const EN_PRESET_COPY: Record<CompetitionPresetId, { name: string; subtitle: string }> = {
  standard: {
    name: 'Standard 8h',
    subtitle: 'Balanced template for any major event',
  },
  gofest: {
    name: 'GO Fest',
    subtitle: 'Shiny Unown, Regionals, Costumes, Raids & Backgrounds',
  },
  gotour: {
    name: 'GO Tour',
    subtitle: 'Regionals, Costumes, Legendaries & Backgrounds w/ Special Move',
  },
  wildarea: {
    name: 'Wild Area',
    subtitle: 'Enables Mighty Pokémon, Costumes, Legendaries & Backgrounds',
  },
  custom: {
    name: 'Custom',
    subtitle: 'Custom scoring rules',
  },
};

const EN_RULE_LABELS: Record<string, string> = {
  shiny: 'Shiny',
  hundo: '100% (Hundo)',
  shundo: 'Shiny 100% (Shundo)',
  cd_shiny: 'Community Day Shiny',
  nundo: '0% (Nundo)',
  costume_shiny: 'Costume Shiny',
  unown_shiny: 'Shiny Unown',
  regional_shiny: 'Regional Shiny',
  regional_100: 'Regional 100%',
  regional_shundo: 'Regional Shiny 100%',
  legendary_shiny: 'Legendary Shiny',
  legendary_100: 'Legendary 100%',
  legendary_shiny_bg: 'Legendary Shiny w/ Background',
  legendary_shundo: 'Legendary Shiny 100%',
  bg_shiny: 'Shiny w/ Background',
  bg_100: '100% w/ Background',
  bg_shundo: 'Shiny 100% w/ Background',
  bg_shundo_move: 'Shiny 100% w/ Background + Special Move',
  mighty_shiny: 'Mighty Shiny',
  mighty_100: 'Mighty 100%',
  mighty_shundo: 'Mighty Shiny 100%',
};

export function computeCompetitionRulesHash(rules: CompetitionRule[]): string {
  return rules
    .filter((r) => r.enabled)
    .map((r) => `${r.id}:${r.points}`)
    .sort()
    .join('|');
}

function parseHhMmToMinutes(val: string | undefined, fallbackMin: number): number {
  if (!val) return fallbackMin;
  const m = val.match(/^(\d{1,2}):(\d{2})$/);
  if (!m) return fallbackMin;
  return Math.min(23, Number(m[1])) * 60 + Math.min(59, Number(m[2]));
}

export const CompetitionPanel: React.FC<CompetitionPanelProps> = ({
  competition,
  activeProfile,
  remoteMembers,
  onOpenFriends,
  onChange,
  onToast,
}) => {
  const { isEn, t, strings } = useI18n();
  const [subTab, setSubTab] = useState<CompSubTab>('capture');
  const [editingTargetId, setEditingTargetId] = useState<string>('me');
  const [newGuestName, setNewGuestName] = useState('');
  const [newRuleLabel, setNewRuleLabel] = useState('');
  const [newRulePoints, setNewRulePoints] = useState('3');
  const [copiedSummary, setCopiedSummary] = useState(false);
  const [confirmResetOpen, setConfirmResetOpen] = useState(false);
  const [expandedRowId, setExpandedRowId] = useState<string | null>(null);
  const [nowMinuteTick, setNowMinuteTick] = useState(() => Math.floor(Date.now() / 60_000));

  const getRuleLabel = (ruleId: string, fallbackLabel: string): string =>
    isEn ? (EN_RULE_LABELS[ruleId] ?? fallbackLabel) : fallbackLabel;

  const displayedEventName =
    isEn && competition.eventName === 'Evento 8h · Competición'
      ? '8h Event · Competition'
      : competition.eventName;

  useEffect(() => {
    const id = setInterval(() => {
      if (!document.hidden) setNowMinuteTick(Math.floor(Date.now() / 60_000));
    }, 60_000);
    return () => clearInterval(id);
  }, []);

  const scheduleStart = competition.scheduleStart || '10:00';
  const scheduleEnd = competition.scheduleEnd || '18:00';

  const scheduleStatusText = useMemo(() => {
    void nowMinuteTick;
    const now = new Date();
    const curMin = now.getHours() * 60 + now.getMinutes();
    const startMin = parseHhMmToMinutes(scheduleStart, 600);
    const endMin = parseHhMmToMinutes(scheduleEnd, 1080);
    if (curMin < startMin) {
      const diff = startMin - curMin;
      return isEn
        ? `Starts in ${Math.floor(diff / 60)}h ${diff % 60}m`
        : `Empieza en ${Math.floor(diff / 60)}h ${diff % 60}m`;
    }
    if (curMin >= endMin) {
      return isEn
        ? `Ended (${scheduleStart}–${scheduleEnd})`
        : `Finalizado (${scheduleStart}–${scheduleEnd})`;
    }
    const left = endMin - curMin;
    return isEn
      ? `${Math.floor(left / 60)}h ${left % 60}m left`
      : `Quedan ${Math.floor(left / 60)}h ${left % 60}m`;
  }, [scheduleStart, scheduleEnd, nowMinuteTick, isEn]);

  const activeDay = competition.activeDay;
  const rules = competition.rules;
  const myRulesHash = useMemo(() => computeCompetitionRulesHash(rules), [rules]);
  const enabledRules = useMemo(() => rules.filter((r) => r.enabled), [rules]);

  // Detect if any room member is using different competition rules
  const mismatchedRoomRules = useMemo(() => {
    for (const member of Object.values(remoteMembers)) {
      if (member.profile.id === activeProfile.id) continue;
      const remoteRules = member.competition?.rules;
      if (!remoteRules || remoteRules.length === 0) continue;
      const remoteHash = computeCompetitionRulesHash(remoteRules);
      if (remoteHash !== myRulesHash) {
        return {
          username: member.profile.username,
          rules: remoteRules,
          eventName: member.competition?.eventName,
          presetId: member.competition?.presetId ?? 'custom',
        };
      }
    }
    return null;
  }, [remoteMembers, activeProfile.id, myRulesHash]);

  // Active target counts (either myself or a manual guest player)
  const activeGuest =
    editingTargetId === 'me'
      ? null
      : competition.guestPlayers.find((g) => g.id === editingTargetId) ?? null;

  const activeCountsByDay = activeGuest
    ? activeGuest.countsByDay
    : competition.myCountsByDay;

  const activeDayCounts = activeCountsByDay[activeDay] ?? {};
  const myTotals = useMemo(
    () => computePlayerTotals(competition.myCountsByDay, rules),
    [competition.myCountsByDay, rules]
  );
  const activeTargetDayScore = useMemo(
    () => computeDayScore(activeDayCounts, rules),
    [activeDayCounts, rules]
  );

  // Build unified live leaderboard: Me + Room Members + Manual Guests (with breakdown counts)
  const leaderboard = useMemo(() => {
    const rows: {
      id: string;
      name: string;
      source: 'me' | 'room' | 'guest';
      day1: number;
      day2: number;
      total: number;
      totalCatches: number;
      countsByDay: Record<CompetitionDayKey, Record<string, number>>;
    }[] = [];

    rows.push({
      id: 'me',
      name: activeProfile.username,
      source: 'me',
      countsByDay: competition.myCountsByDay,
      ...myTotals,
    });

    for (const member of Object.values(remoteMembers)) {
      if (member.profile.id === activeProfile.id) continue;
      const remoteComp = member.competition;
      const totals = computePlayerTotals(remoteComp?.myCountsByDay, rules);
      rows.push({
        id: `room-${member.profile.id}`,
        name: member.profile.username,
        source: 'room',
        countsByDay: remoteComp?.myCountsByDay ?? { day1: {}, day2: {} },
        ...totals,
      });
    }

    for (const guest of competition.guestPlayers) {
      const totals = computePlayerTotals(guest.countsByDay, rules);
      rows.push({
        id: guest.id,
        name: guest.name,
        source: 'guest',
        countsByDay: guest.countsByDay,
        ...totals,
      });
    }

    return rows.sort((a, b) => b.total - a.total || b.totalCatches - a.totalCatches);
  }, [activeProfile, myTotals, competition.myCountsByDay, remoteMembers, competition.guestPlayers, rules]);

  const groupedEnabledRules = useMemo(() => {
    const map = new Map<CompetitionRuleGroup, CompetitionRule[]>();
    for (const r of enabledRules) {
      const arr = map.get(r.group) ?? [];
      arr.push(r);
      map.set(r.group, arr);
    }
    return GROUP_ORDER.filter((g) => (map.get(g)?.length ?? 0) > 0).map((g) => ({
      group: g,
      title: isEn ? EN_GROUP_LABELS[g] : COMPETITION_GROUP_LABELS[g],
      items: map.get(g) ?? [],
    }));
  }, [enabledRules, isEn]);

  const updateCount = (rule: CompetitionRule, delta: 1 | -1) => {
    const now = Date.now();
    const timeStr = new Date(now).toLocaleTimeString(isEn ? 'en-US' : 'es-ES', {
      hour: '2-digit',
      minute: '2-digit',
    });

    if (activeGuest) {
      const currentVal = activeGuest.countsByDay[activeDay]?.[rule.id] ?? 0;
      const nextVal = Math.max(0, currentVal + delta);
      if (nextVal === currentVal) return;

      const updatedGuests = competition.guestPlayers.map((g) =>
        g.id === activeGuest.id
          ? {
              ...g,
              countsByDay: {
                ...g.countsByDay,
                [activeDay]: {
                  ...(g.countsByDay[activeDay] ?? {}),
                  [rule.id]: nextVal,
                },
              },
            }
          : g
      );
      onChange({
        ...competition,
        guestPlayers: updatedGuests,
        updatedAt: now,
      });
      return;
    }

    const currentVal = competition.myCountsByDay[activeDay]?.[rule.id] ?? 0;
    const nextVal = Math.max(0, currentVal + delta);
    if (nextVal === currentVal) return;

    const nextLog = [
      {
        id: `${now}-${rule.id}`,
        time: timeStr,
        ruleId: rule.id,
        ruleLabel: rule.label,
        delta,
        pointsDelta: delta * rule.points,
        day: activeDay,
        targetId: 'me',
      },
      ...competition.recentEvents,
    ].slice(0, 15);

    onChange({
      ...competition,
      myCountsByDay: {
        ...competition.myCountsByDay,
        [activeDay]: {
          ...(competition.myCountsByDay[activeDay] ?? {}),
          [rule.id]: nextVal,
        },
      },
      recentEvents: nextLog,
      updatedAt: now,
    });
  };

  const handleSelectPreset = (presetId: CompetitionPresetId) => {
    onChange({
      ...competition,
      presetId,
      rules: applyPresetToRules(presetId, competition.rules),
      updatedAt: Date.now(),
    });
    const p = COMPETITION_PRESETS.find((x) => x.id === presetId);
    const presetNameEn = p ? (EN_PRESET_COPY[p.id]?.name ?? p.name) : presetId;
    onToast(
      t(
        `Plantilla aplicada: ${p?.name ?? presetId}`,
        `Template applied: ${presetNameEn}`
      )
    );
  };

  const handleToggleRule = (ruleId: string) => {
    onChange({
      ...competition,
      presetId: 'custom',
      rules: competition.rules.map((r) =>
        r.id === ruleId ? { ...r, enabled: !r.enabled } : r
      ),
      updatedAt: Date.now(),
    });
  };

  const handleUpdateRulePoints = (ruleId: string, nextPoints: number) => {
    const clamped = Math.max(-50, Math.min(100, Math.round(nextPoints)));
    onChange({
      ...competition,
      presetId: 'custom',
      rules: competition.rules.map((r) =>
        r.id === ruleId
          ? { ...r, points: clamped, isPenalty: clamped < 0 }
          : r
      ),
      updatedAt: Date.now(),
    });
  };

  const handleAddCustomRule = (e: React.FormEvent) => {
    e.preventDefault();
    const label = newRuleLabel.trim();
    const pts = parseInt(newRulePoints, 10);
    if (!label || Number.isNaN(pts)) return;
    const id = `custom-${Date.now()}`;
    const newRule: CompetitionRule = {
      id,
      label,
      group: 'custom',
      points: Math.max(-50, Math.min(100, pts)),
      enabled: true,
      isPenalty: pts < 0,
    };
    onChange({
      ...competition,
      presetId: 'custom',
      rules: [...competition.rules, newRule],
      updatedAt: Date.now(),
    });
    setNewRuleLabel('');
    setNewRulePoints('3');
    onToast(
      t(
        `Regla añadida: ${label} (${pts >= 0 ? `+${pts}` : pts} pts)`,
        `Rule added: ${label} (${pts >= 0 ? `+${pts}` : pts} pts)`
      )
    );
  };

  const handleDeleteCustomRule = (ruleId: string) => {
    onChange({
      ...competition,
      rules: competition.rules.filter((r) => r.id !== ruleId),
      updatedAt: Date.now(),
    });
  };

  const handleAddGuest = (e: React.FormEvent) => {
    e.preventDefault();
    const name = newGuestName.trim();
    if (!name) return;
    const guestId = `guest-${Date.now()}`;
    onChange({
      ...competition,
      guestPlayers: [
        ...competition.guestPlayers,
        { id: guestId, name, countsByDay: { day1: {}, day2: {} } },
      ],
      updatedAt: Date.now(),
    });
    setNewGuestName('');
    onToast(t(`Jugador añadido: ${name}`, `Player added: ${name}`));
  };

  const handleRemoveGuest = (guestId: string) => {
    if (editingTargetId === guestId) setEditingTargetId('me');
    onChange({
      ...competition,
      guestPlayers: competition.guestPlayers.filter((g) => g.id !== guestId),
      updatedAt: Date.now(),
    });
  };

  const handleUndoLastEvent = () => {
    const last = competition.recentEvents[0];
    if (!last) return;
    const dayKey = last.day;
    const targetId = last.targetId ?? 'me';
    const remainingLog = competition.recentEvents.slice(1);
    const undoLabel = getRuleLabel(last.ruleId, last.ruleLabel);

    if (targetId !== 'me') {
      const updatedGuests = competition.guestPlayers.map((g) => {
        if (g.id !== targetId) return g;
        const curr = g.countsByDay[dayKey]?.[last.ruleId] ?? 0;
        const reverted = Math.max(0, curr - last.delta);
        return {
          ...g,
          countsByDay: {
            ...g.countsByDay,
            [dayKey]: { ...(g.countsByDay[dayKey] ?? {}), [last.ruleId]: reverted },
          },
        };
      });
      onChange({
        ...competition,
        guestPlayers: updatedGuests,
        recentEvents: remainingLog,
        updatedAt: Date.now(),
      });
      onToast(t(`Deshecho: ${last.ruleLabel}`, `Undone: ${undoLabel}`));
      return;
    }

    const curr = competition.myCountsByDay[dayKey]?.[last.ruleId] ?? 0;
    const reverted = Math.max(0, curr - last.delta);
    onChange({
      ...competition,
      myCountsByDay: {
        ...competition.myCountsByDay,
        [dayKey]: { ...(competition.myCountsByDay[dayKey] ?? {}), [last.ruleId]: reverted },
      },
      recentEvents: remainingLog,
      updatedAt: Date.now(),
    });
    onToast(t(`Deshecho: ${last.ruleLabel}`, `Undone: ${undoLabel}`));
  };

  const handleAdoptRoomRules = () => {
    if (!mismatchedRoomRules) return;
    onChange({
      ...competition,
      eventName: mismatchedRoomRules.eventName || competition.eventName,
      presetId: mismatchedRoomRules.presetId,
      rules: mismatchedRoomRules.rules,
      rulesHash: computeCompetitionRulesHash(mismatchedRoomRules.rules),
      updatedAt: Date.now(),
    });
    onToast(
      t(
        `Reglas adoptadas de ${mismatchedRoomRules.username}`,
        `Adopted rules from ${mismatchedRoomRules.username}`
      )
    );
  };

  const handleResetScoresConfirmed = () => {
    setConfirmResetOpen(false);
    onChange({
      ...competition,
      eventId: `evt-${Date.now()}`,
      myCountsByDay: { day1: {}, day2: {} },
      guestPlayers: competition.guestPlayers.map((g) => ({
        ...g,
        countsByDay: { day1: {}, day2: {} },
      })),
      recentEvents: [],
      updatedAt: Date.now(),
    });
    onToast(
      t(
        'Marcadores reiniciados a 0 para el nuevo evento',
        'Scores reset to 0 for the new event'
      )
    );
  };

  const handleRestoreDefaultRules = () => {
    onChange({
      ...competition,
      presetId: 'standard',
      rules: applyPresetToRules('standard', DEFAULT_COMPETITION_RULES),
      updatedAt: Date.now(),
    });
    onToast(t('Plantilla por defecto restaurada', 'Default template restored'));
  };

  const handleShareRanking = async () => {
    const medals = ['🥇', '🥈', '🥉'];
    const lines = [
      `🏆 ${displayedEventName}`,
      ...leaderboard.map((row, idx) => {
        const icon = medals[idx] ?? `${idx + 1}.`;
        return `${icon} ${row.name}: ${row.total} pts (D1: ${row.day1} · D2: ${row.day2})`;
      }),
    ];
    await copyTextToClipboard(lines.join('\n'));
    setCopiedSummary(true);
    onToast(
      t(
        'Clasificación copiada para WhatsApp / Discord',
        'Leaderboard copied for WhatsApp / Discord'
      )
    );
    setTimeout(() => setCopiedSummary(false), 1800);
  };

  return (
    <div className="space-y-3.5">
      {/* Event Hero Card */}
      <div className="soft-card rounded-3xl p-4 space-y-3">
        <div className="flex items-start justify-between gap-2">
          <div className="min-w-0 flex-1">
            <div className="text-[10px] font-extrabold uppercase tracking-wider team-text flex items-center gap-1">
              <Trophy className="w-3.5 h-3.5" />
              {t('Modo Competición · Evento 8h', 'Competition Mode · 8h Event')}
            </div>
            <input
              type="text"
              aria-label={t('Nombre del evento', 'Event name')}
              value={displayedEventName}
              onChange={(e) =>
                onChange({ ...competition, eventName: e.target.value, updatedAt: Date.now() })
              }
              className="w-full bg-transparent text-base font-black text-zinc-900 focus:outline-none mt-0.5"
            />
          </div>
          <div className="text-right shrink-0">
            <div
              data-testid="competition-my-total"
              className="text-2xl font-black font-mono team-text leading-none"
            >
              {myTotals.total}
            </div>
            <div className="text-[10px] text-zinc-500 font-bold mt-0.5">
              {t('pts totales', 'total pts')}
            </div>
          </div>
        </div>

        {/* Friends Live Sync + Local Guest Participants Bar */}
        <div className="flex flex-wrap items-center gap-1.5 pt-1 border-t border-zinc-200/60">
          {onOpenFriends && (
            <button
              type="button"
              onClick={onOpenFriends}
              className="px-2.5 py-1 rounded-full team-btn text-[10.5px] font-extrabold flex items-center gap-1"
            >
              <Users className="w-3 h-3 shrink-0" />
              {strings.navigation.directFriends} ({Object.keys(remoteMembers).length})
            </button>
          )}
          <span className="text-[10.5px] text-zinc-500 ml-auto">
            {competition.guestPlayers.length > 0
              ? t(
                  `${competition.guestPlayers.length} invitado${competition.guestPlayers.length === 1 ? '' : 's'} local${competition.guestPlayers.length === 1 ? '' : 'es'}`,
                  `${competition.guestPlayers.length} local guest${competition.guestPlayers.length === 1 ? '' : 's'}`
                )
              : t(
                  'Sincronizado con tus amigos + invitados locales',
                  'Synced with your friends + local guests'
                )}
          </span>
        </div>

        {/* Day 1 / Day 2 Switcher + Quick Actions */}
        <div className="flex items-center gap-2">
          <div className="flex-1 grid grid-cols-2 gap-1 p-1 rounded-full bg-zinc-100">
            {(
              [
                ['day1', t(`Día 1 (${myTotals.day1})`, `Day 1 (${myTotals.day1})`)],
                ['day2', t(`Día 2 (${myTotals.day2})`, `Day 2 (${myTotals.day2})`)],
              ] as [CompetitionDayKey, string][]
            ).map(([dKey, label]) => (
              <button
                key={dKey}
                type="button"
                onClick={() =>
                  onChange({ ...competition, activeDay: dKey, updatedAt: Date.now() })
                }
                className={`py-1.5 rounded-full text-xs font-extrabold transition ${
                  activeDay === dKey ? 'segmented-active shadow-xs' : 'text-zinc-500'
                }`}
              >
                {label}
              </button>
            ))}
          </div>

          <button
            type="button"
            onClick={handleShareRanking}
            className="px-3 py-2 rounded-full bg-zinc-100 text-zinc-700 text-xs font-bold flex items-center gap-1 shrink-0"
            title={t('Copiar clasificación', 'Copy leaderboard')}
            aria-label={t('Copiar clasificación', 'Copy leaderboard')}
          >
            {copiedSummary ? <Check className="w-3.5 h-3.5 text-emerald-500" /> : <Share2 className="w-3.5 h-3.5" />}
          </button>
          <button
            type="button"
            onClick={() => setConfirmResetOpen(true)}
            className="px-3 py-2 rounded-full bg-rose-100 text-rose-700 text-xs font-bold flex items-center gap-1 shrink-0"
            title={t('Reiniciar marcadores a 0', 'Reset scores to 0')}
            aria-label={t('Reiniciar marcadores a 0', 'Reset scores to 0')}
          >
            <RotateCcw className="w-3.5 h-3.5" />
          </button>
        </div>

        {/* Event schedule / countdown pill */}
        <div className="flex items-center justify-between gap-2 text-[11px] px-3 py-1.5 rounded-2xl bg-zinc-100/75 text-zinc-700">
          <span className="flex items-center gap-1.5 font-bold">
            <Clock className="w-3.5 h-3.5 team-text" />
            {t(`Horario ${scheduleStart}–${scheduleEnd}`, `Schedule ${scheduleStart}–${scheduleEnd}`)}
          </span>
          <span className="font-mono font-extrabold team-text">{scheduleStatusText}</span>
        </div>

        {/* Mandatory 2-step reset confirmation banner */}
        {confirmResetOpen && (
          <div className="p-3 rounded-2xl bg-rose-500/15 border border-rose-500/40 flex items-center justify-between gap-2 text-xs">
            <span className="font-bold text-rose-700">
              {t(
                '¿Seguro que quieres poner todos los marcadores a 0?',
                'Are you sure you want to reset all scores to 0?'
              )}
            </span>
            <div className="flex items-center gap-1.5 shrink-0">
              <button
                type="button"
                onClick={() => setConfirmResetOpen(false)}
                className="px-2.5 py-1 rounded-full bg-zinc-100 text-zinc-700 text-[11px] font-bold"
              >
                {t('Cancelar', 'Cancel')}
              </button>
              <button
                type="button"
                onClick={handleResetScoresConfirmed}
                className="px-2.5 py-1 rounded-full bg-rose-600 text-white text-[11px] font-bold"
              >
                {t('Sí, reiniciar', 'Yes, reset')}
              </button>
            </div>
          </div>
        )}

        {/* Room rules mismatch warning with 1-tap adopt */}
        {mismatchedRoomRules && (
          <div className="p-3 rounded-2xl bg-amber-500/15 border border-amber-500/40 flex items-center justify-between gap-2 text-xs">
            <span className="flex items-center gap-1.5 font-bold text-amber-800">
              <AlertTriangle className="w-4 h-4 shrink-0 text-amber-500" />
              {t(
                `${mismatchedRoomRules.username} usa otras reglas en esta competición`,
                `${mismatchedRoomRules.username} is using different rules in this competition`
              )}
            </span>
            <button
              type="button"
              onClick={handleAdoptRoomRules}
              className="shrink-0 px-3 py-1 rounded-full team-btn text-[11px] font-bold"
            >
              {t('Adoptar reglas', 'Adopt rules')}
            </button>
          </div>
        )}

        {/* Sub-tabs: Capturar | Ranking | Reglas */}
        <div className="grid grid-cols-3 border-b border-zinc-200/80 pt-1">
          {(
            [
              ['capture', t('Capturar', 'Capture')],
              ['ranking', t(`Ranking (${leaderboard.length})`, `Ranking (${leaderboard.length})`)],
              ['rules', t('Reglas', 'Rules')],
            ] as [CompSubTab, string][]
          ).map(([id, label]) => (
            <button
              key={id}
              type="button"
              onClick={() => setSubTab(id)}
              className={`pb-2 text-xs font-extrabold border-b-2 transition ${
                subTab === id
                  ? 'team-text border-[var(--team-accent)]'
                  : 'text-zinc-500 border-transparent'
              }`}
            >
              {label}
            </button>
          ))}
        </div>
      </div>

      {/* TAB 1: CAPTURE COUNTERS */}
      {subTab === 'capture' && (
        <div className="space-y-3">
          {/* Player selector when manual guests exist */}
          {competition.guestPlayers.length > 0 && (
            <div className="flex items-center gap-1.5 overflow-x-auto no-scrollbar pb-0.5">
              <button
                type="button"
                onClick={() => setEditingTargetId('me')}
                className={`shrink-0 px-3 py-1.5 rounded-full text-xs font-bold border ${
                  editingTargetId === 'me'
                    ? 'team-pill-active'
                    : 'bg-zinc-100 border-transparent text-zinc-600'
                }`}
              >
                {activeProfile.username} ({t('Tú', 'You')} · {computeDayScore(competition.myCountsByDay[activeDay], rules)}p)
              </button>
              {competition.guestPlayers.map((g) => (
                <button
                  key={g.id}
                  type="button"
                  onClick={() => setEditingTargetId(g.id)}
                  className={`shrink-0 px-3 py-1.5 rounded-full text-xs font-bold border ${
                    editingTargetId === g.id
                      ? 'team-pill-active'
                      : 'bg-zinc-100 border-transparent text-zinc-600'
                  }`}
                >
                  {g.name} ({computeDayScore(g.countsByDay[activeDay], rules)}p)
                </button>
              ))}
            </div>
          )}

          {/* Active target banner */}
          <div className="px-3.5 py-2 rounded-2xl bg-zinc-100/80 border border-zinc-200/70 flex items-center justify-between text-xs">
            <span className="font-bold text-zinc-700">
              {t('Sumando a:', 'Scoring for:')}{' '}
              <span className="text-zinc-900">
                {activeGuest ? activeGuest.name : activeProfile.username}
              </span>{' '}
              ({activeDay === 'day1' ? t('Día 1', 'Day 1') : t('Día 2', 'Day 2')})
            </span>
            <span className="font-mono font-black team-text">
              {activeTargetDayScore} {t('pts hoy', 'pts today')}
            </span>
          </div>

          {groupedEnabledRules.map((section) => (
            <div key={section.group} className="soft-card rounded-3xl p-3.5 space-y-2">
              <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500 px-1">
                {section.title}
              </div>

              <div className="space-y-1.5">
                {section.items.map((rule) => {
                  const qty = activeDayCounts[rule.id] ?? 0;
                  const subPts = qty * rule.points;
                  const isNeg = rule.points < 0;
                  const displayRuleLabel = getRuleLabel(rule.id, rule.label);
                  return (
                    <div
                      key={rule.id}
                      className={`px-3 py-2.5 rounded-2xl border flex items-center justify-between gap-2 transition ${
                        qty > 0
                          ? isNeg
                            ? 'bg-rose-100 border-rose-500/40'
                            : 'team-pill-active'
                          : 'bg-zinc-50 border-zinc-200/70'
                      }`}
                    >
                      <div className="min-w-0 flex-1">
                        <div className="text-xs font-extrabold text-zinc-900 leading-tight">
                          {displayRuleLabel}
                        </div>
                        <div className="flex items-center gap-2 mt-0.5">
                          <span
                            className={`text-[10px] font-mono font-black px-1.5 py-0.5 rounded-full ${
                              isNeg
                                ? 'bg-rose-100 text-rose-700'
                                : 'bg-emerald-100 text-emerald-700'
                            }`}
                          >
                            {rule.points > 0 ? `+${rule.points}` : rule.points} pts
                          </span>
                          {qty > 0 && (
                            <span className="text-[10px] font-mono font-bold text-zinc-500">
                              subtotal: {subPts > 0 ? `+${subPts}` : subPts}
                            </span>
                          )}
                        </div>
                      </div>

                      <div className="flex items-center gap-1.5 shrink-0">
                        <button
                          type="button"
                          aria-label={t(`Restar ${rule.label}`, `Subtract ${displayRuleLabel}`)}
                          disabled={qty === 0}
                          onClick={() => updateCount(rule, -1)}
                          className="w-8 h-8 rounded-full bg-zinc-200/90 text-zinc-800 flex items-center justify-center disabled:opacity-35"
                        >
                          <Minus className="w-3.5 h-3.5" />
                        </button>
                        <span className="w-7 text-center text-sm font-black font-mono text-zinc-900">
                          {qty}
                        </span>
                        <button
                          type="button"
                          aria-label={t(`Sumar ${rule.label}`, `Add ${displayRuleLabel}`)}
                          onClick={() => updateCount(rule, 1)}
                          className={`w-9 h-9 rounded-full flex items-center justify-center font-bold shadow-xs ${
                            isNeg ? 'bg-rose-600 text-white' : 'team-btn'
                          }`}
                        >
                          <Plus className="w-4 h-4" />
                        </button>
                      </div>
                    </div>
                  );
                })}
              </div>
            </div>
          ))}

          {/* Recent Captures Mini-Log with 1-tap Undo */}
          {competition.recentEvents.length > 0 && (
            <div className="soft-card rounded-3xl p-3.5 space-y-2">
              <div className="flex items-center justify-between px-1">
                <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500 flex items-center gap-1.5">
                  <History className="w-3.5 h-3.5" />
                  {t('Últimos registros', 'Recent entries')}
                </div>
                <button
                  type="button"
                  onClick={handleUndoLastEvent}
                  className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-zinc-100 hover:bg-zinc-200 text-[11px] font-bold text-zinc-700"
                >
                  <Undo2 className="w-3 h-3" />
                  {t('Deshacer último', 'Undo last')}
                </button>
              </div>
              <div className="space-y-1">
                {competition.recentEvents.slice(0, 6).map((ev) => (
                  <div
                    key={ev.id}
                    className="flex items-center justify-between text-[11px] px-2.5 py-1.5 rounded-xl bg-zinc-100/75"
                  >
                    <span className="text-zinc-700 truncate">
                      <span className="font-mono text-zinc-500 mr-1.5">{ev.time}</span>
                      {ev.delta > 0 ? '+1' : '-1'} {getRuleLabel(ev.ruleId, ev.ruleLabel)}
                    </span>
                    <span
                      className={`font-mono font-extrabold shrink-0 ml-2 ${
                        ev.pointsDelta < 0 ? 'text-rose-700' : 'text-emerald-700'
                      }`}
                    >
                      {ev.pointsDelta > 0 ? `+${ev.pointsDelta}` : ev.pointsDelta}
                    </span>
                  </div>
                ))}
              </div>
            </div>
          )}
        </div>
      )}

      {/* TAB 2: LIVE LEADERBOARD */}
      {subTab === 'ranking' && (
        <div className="space-y-3">
          <div className="soft-card rounded-3xl p-4 space-y-2.5">
            <div className="flex items-center justify-between">
              <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                <Crown className="w-4 h-4 text-amber-400" />
                {t('Clasificación en vivo', 'Live leaderboard')}
              </div>
              <button
                type="button"
                onClick={handleShareRanking}
                className="px-3 py-1 rounded-full team-btn text-[11px] font-bold flex items-center gap-1"
              >
                <Share2 className="w-3 h-3" />
                {t('Copiar tabla', 'Copy table')}
              </button>
            </div>

            <div className="space-y-2">
              {leaderboard.map((row, idx) => {
                const medal = idx === 0 ? '🥇' : idx === 1 ? '🥈' : idx === 2 ? '🥉' : `#${idx + 1}`;
                const isExpanded = expandedRowId === row.id;
                const breakdownItems = rules
                  .map((r) => {
                    const c1 = row.countsByDay.day1?.[r.id] ?? 0;
                    const c2 = row.countsByDay.day2?.[r.id] ?? 0;
                    const tot = c1 + c2;
                    return { rule: r, c1, c2, tot, pts: tot * r.points };
                  })
                  .filter((x) => x.tot > 0);

                return (
                  <div
                    key={row.id}
                    className={`rounded-2xl border overflow-hidden ${
                      idx === 0
                        ? 'bg-amber-100 border-amber-400/50'
                        : 'bg-zinc-50 border-zinc-200/70'
                    }`}
                  >
                    <div className="p-3 flex items-center justify-between gap-2">
                      <button
                        type="button"
                        onClick={() => setExpandedRowId(isExpanded ? null : row.id)}
                        className="flex items-center gap-2.5 min-w-0 flex-1 text-left"
                      >
                        <span className="text-base font-black w-7 text-center shrink-0">
                          {medal}
                        </span>
                        <div className="min-w-0 flex-1">
                          <div className="text-sm font-extrabold text-zinc-900 truncate flex items-center gap-1.5">
                            {row.name}
                            {row.source === 'me' && (
                              <span className="text-[10px] px-1.5 py-0.5 rounded-full team-pill-active border">
                                {t('Tú', 'You')}
                              </span>
                            )}
                            {row.source === 'room' && (
                              <span className="text-[10px] px-1.5 py-0.5 rounded-full bg-emerald-100 text-emerald-700">
                                {t('En vivo', 'Live')}
                              </span>
                            )}
                          </div>
                          <div className="text-[11px] text-zinc-500 font-mono">
                            {t(
                              `Día 1: ${row.day1} · Día 2: ${row.day2} · ${row.totalCatches} reg.`,
                              `Day 1: ${row.day1} · Day 2: ${row.day2} · ${row.totalCatches} logged`
                            )}
                          </div>
                        </div>
                        {isExpanded ? (
                          <ChevronUp className="w-4 h-4 text-zinc-400 shrink-0" />
                        ) : (
                          <ChevronDown className="w-4 h-4 text-zinc-400 shrink-0" />
                        )}
                      </button>

                      <div className="flex items-center gap-1.5 shrink-0">
                        <span className="text-lg font-black font-mono text-zinc-900">
                          {row.total} <span className="text-[10px] text-zinc-500">pts</span>
                        </span>
                        {row.source === 'guest' && (
                          <button
                            type="button"
                            onClick={() => handleRemoveGuest(row.id)}
                            aria-label={t(`Eliminar a ${row.name}`, `Remove ${row.name}`)}
                            className="p-1.5 text-zinc-400 hover:text-rose-500"
                          >
                            <Trash2 className="w-3.5 h-3.5" />
                          </button>
                        )}
                      </div>
                    </div>

                    {isExpanded && (
                      <div className="px-3 pb-3 pt-1.5 border-t border-zinc-200/60 space-y-1">
                        {breakdownItems.length === 0 ? (
                          <div className="text-[11px] text-zinc-500">
                            {t('Sin capturas registradas todavía.', 'No catches logged yet.')}
                          </div>
                        ) : (
                          breakdownItems.map((b) => (
                            <div
                              key={b.rule.id}
                              className="flex items-center justify-between text-[11px] font-mono text-zinc-700"
                            >
                              <span className="truncate font-sans font-semibold">
                                {getRuleLabel(b.rule.id, b.rule.label)} ({b.tot}×)
                              </span>
                              <span
                                className={
                                  b.pts < 0
                                    ? 'text-rose-700 font-bold'
                                    : 'text-emerald-700 font-bold'
                                }
                              >
                                {b.pts > 0 ? `+${b.pts}` : b.pts} pts
                              </span>
                            </div>
                          ))
                        )}
                      </div>
                    )}
                  </div>
                );
              })}
            </div>
          </div>

          {/* Add manual/guest player (e.g. friends not yet in the room) */}
          <form onSubmit={handleAddGuest} className="soft-card rounded-3xl p-4 space-y-2.5">
            <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
              <UserPlus className="w-4 h-4 team-text" />
              {t('Añadir jugador manual (sin app)', 'Add manual player (no app)')}
            </div>
            <p className="text-[11px] text-zinc-500">
              {t(
                'Tus amigos sincronizados aparecen solos en vivo. Aquí puedes añadir a alguien más del grupo (ej: Jugador 2, Jugador 3...) que no use la app para llevar su marcador.',
                'Your synced friends appear live automatically. Add anyone else in your group (e.g. Player 2, Player 3...) who does not use the app to track their score.'
              )}
            </p>
            <div className="flex gap-2">
              <input
                type="text"
                value={newGuestName}
                onChange={(e) => setNewGuestName(e.target.value)}
                placeholder={t('Nombre del jugador...', 'Player name...')}
                className="flex-1 px-3.5 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900 placeholder:text-zinc-400 focus:outline-none"
              />
              <button
                type="submit"
                className="px-4 py-2 rounded-full team-btn text-xs font-extrabold shrink-0"
              >
                {t('Añadir', 'Add')}
              </button>
            </div>
          </form>
        </div>
      )}

      {/* TAB 3: CONFIGURABLE RULES & PRESETS */}
      {subTab === 'rules' && (
        <div className="space-y-3">
          {/* Event Presets */}
          <div className="soft-card rounded-3xl p-4 space-y-2.5">
            <div className="flex items-center justify-between">
              <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
                <SlidersHorizontal className="w-4 h-4 team-text" />
                {t('Plantilla de evento', 'Event template')}
              </div>
              <button
                type="button"
                onClick={handleRestoreDefaultRules}
                className="text-[11px] font-bold text-zinc-500 hover:text-zinc-800"
              >
                {t('Restaurar por defecto', 'Restore defaults')}
              </button>
            </div>

            <div className="grid grid-cols-2 gap-2">
              {COMPETITION_PRESETS.map((preset) => (
                <button
                  key={preset.id}
                  type="button"
                  onClick={() => handleSelectPreset(preset.id)}
                  className={`p-2.5 rounded-2xl border text-left transition ${
                    competition.presetId === preset.id
                      ? 'team-pill-active'
                      : 'bg-zinc-50 border-zinc-200/70'
                  }`}
                >
                  <div className="text-xs font-extrabold text-zinc-900">
                    {isEn ? (EN_PRESET_COPY[preset.id]?.name ?? preset.name) : preset.name}
                  </div>
                  <div className="text-[10px] text-zinc-500 leading-snug mt-0.5">
                    {isEn
                      ? (EN_PRESET_COPY[preset.id]?.subtitle ?? preset.subtitle)
                      : preset.subtitle}
                  </div>
                </button>
              ))}
            </div>
          </div>

          {/* Event Schedule (Start / End time) */}
          <div className="soft-card rounded-3xl p-4 space-y-2.5">
            <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
              <Clock className="w-4 h-4 team-text" />
              {t('Horario del evento (temporizador)', 'Event schedule (timer)')}
            </div>
            <div className="grid grid-cols-2 gap-2">
              <label className="text-[11px] font-bold text-zinc-500 space-y-1">
                <span>{t('Inicio', 'Start')}</span>
                <input
                  type="time"
                  value={scheduleStart}
                  onChange={(e) =>
                    onChange({
                      ...competition,
                      scheduleStart: e.target.value,
                      updatedAt: Date.now(),
                    })
                  }
                  className="w-full px-3 py-2 rounded-2xl bg-zinc-100 text-xs font-mono text-zinc-900"
                />
              </label>
              <label className="text-[11px] font-bold text-zinc-500 space-y-1">
                <span>{t('Fin', 'End')}</span>
                <input
                  type="time"
                  value={scheduleEnd}
                  onChange={(e) =>
                    onChange({
                      ...competition,
                      scheduleEnd: e.target.value,
                      updatedAt: Date.now(),
                    })
                  }
                  className="w-full px-3 py-2 rounded-2xl bg-zinc-100 text-xs font-mono text-zinc-900"
                />
              </label>
            </div>
          </div>

          {/* Add Custom Rule */}
          <form onSubmit={handleAddCustomRule} className="soft-card rounded-3xl p-4 space-y-2.5">
            <div className="text-xs font-extrabold text-zinc-900">
              {t(
                'Crear regla personalizada (positiva o negativa)',
                'Create custom rule (positive or penalty)'
              )}
            </div>
            <div className="flex gap-2">
              <input
                type="text"
                value={newRuleLabel}
                onChange={(e) => setNewRuleLabel(e.target.value)}
                placeholder={t(
                  'Ej: Dinamax Shiny, Galar huido...',
                  'E.g. Dynamax Shiny, Galarian Bird fled...'
                )}
                className="flex-1 px-3.5 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900 placeholder:text-zinc-400 focus:outline-none"
              />
              <input
                type="number"
                value={newRulePoints}
                onChange={(e) => setNewRulePoints(e.target.value)}
                aria-label={t('Puntos de la regla', 'Rule points')}
                className="w-16 px-2.5 py-2 rounded-full bg-zinc-100 text-xs font-mono font-bold text-center text-zinc-900 focus:outline-none"
              />
              <button
                type="submit"
                className="px-3.5 py-2 rounded-full team-btn text-xs font-extrabold shrink-0"
              >
                +
              </button>
            </div>
          </form>

          {/* Editable Rules List */}
          <div className="soft-card rounded-3xl p-4 space-y-2">
            <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500">
              {t('Puntuaciones activas y penalizaciones', 'Active scores & penalties')}
            </div>
            {rules.map((rule) => {
              const displayRuleLabel = getRuleLabel(rule.id, rule.label);
              return (
                <div
                  key={rule.id}
                  className={`px-3 py-2 rounded-2xl border flex items-center justify-between gap-2 ${
                    rule.enabled
                      ? 'bg-zinc-50 border-zinc-200/70'
                      : 'bg-zinc-100/40 border-transparent opacity-55'
                  }`}
                >
                  <label className="flex items-center gap-2 min-w-0 flex-1 cursor-pointer">
                    <input
                      type="checkbox"
                      checked={rule.enabled}
                      onChange={() => handleToggleRule(rule.id)}
                      className="w-4 h-4 accent-[var(--team-accent)] shrink-0"
                    />
                    <span className="text-xs font-bold text-zinc-900 truncate">
                      {displayRuleLabel}
                    </span>
                  </label>

                  <div className="flex items-center gap-1 shrink-0">
                    <button
                      type="button"
                      onClick={() => handleUpdateRulePoints(rule.id, rule.points - 1)}
                      aria-label={t(
                        `Reducir puntos de ${rule.label}`,
                        `Decrease points for ${displayRuleLabel}`
                      )}
                      className="w-7 h-7 rounded-full bg-zinc-200 text-zinc-800 flex items-center justify-center text-xs font-black"
                    >
                      -
                    </button>
                    <span
                      className={`w-10 text-center text-xs font-mono font-black ${
                        rule.points < 0 ? 'text-rose-700' : 'text-emerald-700'
                      }`}
                    >
                      {rule.points > 0 ? `+${rule.points}` : rule.points}
                    </span>
                    <button
                      type="button"
                      onClick={() => handleUpdateRulePoints(rule.id, rule.points + 1)}
                      aria-label={t(
                        `Aumentar puntos de ${rule.label}`,
                        `Increase points for ${displayRuleLabel}`
                      )}
                      className="w-7 h-7 rounded-full bg-zinc-200 text-zinc-800 flex items-center justify-center text-xs font-black"
                    >
                      +
                    </button>
                    {rule.group === 'custom' && (
                      <button
                        type="button"
                        onClick={() => handleDeleteCustomRule(rule.id)}
                        aria-label={t(
                          `Eliminar regla ${rule.label}`,
                          `Delete rule ${displayRuleLabel}`
                        )}
                        className="p-1 text-zinc-400 hover:text-rose-500 ml-1"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    )}
                  </div>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
};

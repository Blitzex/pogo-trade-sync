import type { TrainerTeam } from '../types/appTypes';

export interface TeamThemePalette {
  id: TrainerTeam;
  label: string;
  statusBarHex: string;
  headerBg: string;
  headerBorder: string;
  primaryBtn: string;
  accentText: string;
  badgeBg: string;
  activePill: string;
  ring: string;
  avatarBg: string;
}

export const TEAM_THEMES: Record<TrainerTeam, TeamThemePalette> = {
  mystic: {
    id: 'mystic',
    label: 'Sabiduría',
    statusBarHex: '#f6f6f0',
    headerBg: 'bg-[#f6f6f0]/92',
    headerBorder: 'border-zinc-200/80',
    primaryBtn: 'bg-blue-600 hover:bg-blue-700 text-white shadow-sm',
    accentText: 'text-blue-600',
    badgeBg: 'bg-blue-100 border-blue-200 text-blue-700',
    activePill: 'bg-blue-600 text-white border-transparent shadow-xs',
    ring: 'ring-blue-500',
    avatarBg: 'bg-blue-100 text-blue-700',
  },
  valor: {
    id: 'valor',
    label: 'Valor',
    statusBarHex: '#f7f5f3',
    headerBg: 'bg-[#f7f5f3]/92',
    headerBorder: 'border-zinc-200/80',
    primaryBtn: 'bg-rose-600 hover:bg-rose-700 text-white shadow-sm',
    accentText: 'text-rose-600',
    badgeBg: 'bg-rose-100 border-rose-200 text-rose-700',
    activePill: 'bg-rose-600 text-white border-transparent shadow-xs',
    ring: 'ring-rose-500',
    avatarBg: 'bg-rose-100 text-rose-700',
  },
  instinct: {
    id: 'instinct',
    label: 'Instinto',
    statusBarHex: '#f7f6ef',
    headerBg: 'bg-[#f7f6ef]/92',
    headerBorder: 'border-zinc-200/80',
    primaryBtn: 'bg-amber-400 hover:bg-amber-500 text-zinc-900 shadow-sm',
    accentText: 'text-amber-700',
    badgeBg: 'bg-amber-100 border-amber-200 text-amber-800',
    activePill: 'bg-amber-400 text-zinc-900 border-transparent shadow-xs',
    ring: 'ring-amber-400',
    avatarBg: 'bg-amber-100 text-amber-800',
  },
};

export function getTeamTheme(team?: TrainerTeam): TeamThemePalette {
  return TEAM_THEMES[team ?? 'mystic'] ?? TEAM_THEMES.mystic;
}

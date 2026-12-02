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
    statusBarHex: '#071022',
    headerBg: 'bg-[#071022]/92',
    headerBorder: 'border-sky-500/25',
    primaryBtn: 'bg-sky-500 hover:bg-sky-400 text-white shadow-md shadow-sky-500/25',
    accentText: 'text-sky-300',
    badgeBg: 'bg-sky-500/20 border-sky-400/45 text-sky-200',
    activePill: 'bg-sky-500 text-white border-transparent shadow-sm',
    ring: 'ring-sky-400',
    avatarBg: 'bg-sky-500/25 text-sky-200',
  },
  valor: {
    id: 'valor',
    label: 'Valor',
    statusBarHex: '#18080c',
    headerBg: 'bg-[#18080c]/92',
    headerBorder: 'border-red-500/30',
    primaryBtn: 'bg-red-500 hover:bg-red-400 text-white shadow-md shadow-red-500/25',
    accentText: 'text-red-300',
    badgeBg: 'bg-red-500/20 border-red-400/45 text-red-200',
    activePill: 'bg-red-500 text-white border-transparent shadow-sm',
    ring: 'ring-red-400',
    avatarBg: 'bg-red-500/25 text-red-200',
  },
  instinct: {
    id: 'instinct',
    label: 'Instinto',
    statusBarHex: '#151105',
    headerBg: 'bg-[#151105]/92',
    headerBorder: 'border-amber-400/30',
    primaryBtn: 'bg-amber-400 hover:bg-amber-300 text-zinc-950 shadow-md shadow-amber-400/25',
    accentText: 'text-amber-300',
    badgeBg: 'bg-amber-400/20 border-amber-400/45 text-amber-200',
    activePill: 'bg-amber-400 text-zinc-950 border-transparent shadow-sm',
    ring: 'ring-amber-400',
    avatarBg: 'bg-amber-400/25 text-amber-200',
  },
};

export function getTeamTheme(team?: TrainerTeam): TeamThemePalette {
  return TEAM_THEMES[team ?? 'mystic'] ?? TEAM_THEMES.mystic;
}

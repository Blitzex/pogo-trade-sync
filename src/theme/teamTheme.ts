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
}

export const TEAM_THEMES: Record<TrainerTeam, TeamThemePalette> = {
  mystic: {
    id: 'mystic',
    label: 'Sabiduría',
    statusBarHex: '#0b101b',
    headerBg: 'bg-[#0b101b]/95',
    headerBorder: 'border-slate-800',
    primaryBtn: 'bg-sky-500 hover:bg-sky-400 text-slate-950',
    accentText: 'text-sky-300',
    badgeBg: 'bg-sky-500/15 border-sky-400/35 text-sky-200',
    activePill: 'bg-sky-500 text-slate-950 border-transparent',
    ring: 'ring-sky-400',
  },
  valor: {
    id: 'valor',
    label: 'Valor',
    statusBarHex: '#120c0e',
    headerBg: 'bg-[#120c0e]/95',
    headerBorder: 'border-red-500/20',
    primaryBtn: 'bg-red-500 hover:bg-red-400 text-white',
    accentText: 'text-red-300',
    badgeBg: 'bg-red-500/15 border-red-400/35 text-red-200',
    activePill: 'bg-red-500 text-white border-transparent',
    ring: 'ring-red-400',
  },
  instinct: {
    id: 'instinct',
    label: 'Instinto',
    statusBarHex: '#12100a',
    headerBg: 'bg-[#12100a]/95',
    headerBorder: 'border-amber-500/20',
    primaryBtn: 'bg-amber-400 hover:bg-amber-300 text-slate-950',
    accentText: 'text-amber-300',
    badgeBg: 'bg-amber-500/15 border-amber-400/35 text-amber-200',
    activePill: 'bg-amber-400 text-slate-950 border-transparent',
    ring: 'ring-amber-400',
  },
};

export function getTeamTheme(team?: TrainerTeam): TeamThemePalette {
  return TEAM_THEMES[team ?? 'mystic'] ?? TEAM_THEMES.mystic;
}

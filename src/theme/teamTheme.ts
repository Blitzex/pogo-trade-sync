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
    statusBarHex: '#071022',
    headerBg: 'bg-gradient-to-b from-blue-950/90 to-[#071022]/95',
    headerBorder: 'border-blue-500/30',
    primaryBtn: 'bg-gradient-to-r from-blue-500 to-cyan-500 hover:from-blue-400 hover:to-cyan-400 text-white shadow-blue-500/25',
    accentText: 'text-cyan-300',
    badgeBg: 'bg-blue-500/20 border-blue-400/45 text-cyan-200',
    activePill: 'bg-gradient-to-r from-blue-500 to-cyan-500 text-white border-transparent shadow-md shadow-blue-500/20',
    ring: 'ring-blue-400',
  },
  valor: {
    id: 'valor',
    label: 'Valor',
    statusBarHex: '#1a090d',
    headerBg: 'bg-gradient-to-b from-red-950/95 to-[#1a090d]/95',
    headerBorder: 'border-red-500/35',
    primaryBtn: 'bg-gradient-to-r from-red-500 to-orange-500 hover:from-red-400 hover:to-orange-400 text-white shadow-red-500/25',
    accentText: 'text-orange-300',
    badgeBg: 'bg-red-500/20 border-red-400/45 text-orange-200',
    activePill: 'bg-gradient-to-r from-red-500 to-orange-500 text-white border-transparent shadow-md shadow-red-500/20',
    ring: 'ring-red-400',
  },
  instinct: {
    id: 'instinct',
    label: 'Instinto',
    statusBarHex: '#171307',
    headerBg: 'bg-gradient-to-b from-amber-950/95 to-[#171307]/95',
    headerBorder: 'border-amber-500/35',
    primaryBtn: 'bg-gradient-to-r from-amber-400 to-yellow-500 hover:from-amber-300 hover:to-yellow-400 text-slate-950 shadow-amber-500/25',
    accentText: 'text-amber-300',
    badgeBg: 'bg-amber-500/20 border-amber-400/45 text-amber-200',
    activePill: 'bg-gradient-to-r from-amber-400 to-yellow-500 text-slate-950 border-transparent shadow-md shadow-amber-500/20',
    ring: 'ring-amber-400',
  },
};

export function getTeamTheme(team?: TrainerTeam): TeamThemePalette {
  return TEAM_THEMES[team ?? 'mystic'] ?? TEAM_THEMES.mystic;
}

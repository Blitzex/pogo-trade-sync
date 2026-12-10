import type { ThemeMode, TrainerTeam } from '../types/appTypes';

export interface AppThemeModeMeta {
  id: ThemeMode;
  label: string;
  subtitle: string;
  statusBarHex: string;
  isDark: boolean;
}

export const APP_THEME_MODES: Record<ThemeMode, AppThemeModeMeta> = {
  dark: {
    id: 'dark',
    label: 'Modo Oscuro · Lujo Ball',
    subtitle: 'Obsidiana, rojo carmesí y destellos dorados',
    statusBarHex: '#0e0d12',
    isDark: true,
  },
  light: {
    id: 'light',
    label: 'Modo Claro · Pokéball',
    subtitle: 'Blanco perla, rojo Pokéball y negro contraste',
    statusBarHex: '#f2f4f8',
    isDark: false,
  },
};

export interface TeamThemePalette {
  id: TrainerTeam;
  label: string;
  accentHex: string;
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
    accentHex: '#5865f2',
    statusBarHex: '#15171e',
    headerBg: 'bg-[#15171e]/92',
    headerBorder: 'border-white/8',
    primaryBtn: 'bg-[#5865f2] hover:bg-[#4752c4] text-white shadow-sm',
    accentText: 'text-[#94a3ff]',
    badgeBg: 'bg-[#5865f2]/20 border-[#5865f2]/45 text-[#94a3ff]',
    activePill: 'bg-[#5865f2] text-white border-transparent',
    ring: 'ring-[#5865f2]',
    avatarBg: 'bg-[#5865f2]/25 text-[#c7d2fe]',
  },
  valor: {
    id: 'valor',
    label: 'Valor',
    accentHex: '#f23f43',
    statusBarHex: '#171518',
    headerBg: 'bg-[#171518]/92',
    headerBorder: 'border-white/8',
    primaryBtn: 'bg-[#f23f43] hover:bg-[#da373c] text-white shadow-sm',
    accentText: 'text-[#ff8a8d]',
    badgeBg: 'bg-[#f23f43]/20 border-[#f23f43]/45 text-[#ff8a8d]',
    activePill: 'bg-[#f23f43] text-white border-transparent',
    ring: 'ring-[#f23f43]',
    avatarBg: 'bg-[#f23f43]/25 text-[#fecaca]',
  },
  instinct: {
    id: 'instinct',
    label: 'Instinto',
    accentHex: '#f0b232',
    statusBarHex: '#171614',
    headerBg: 'bg-[#171614]/92',
    headerBorder: 'border-white/8',
    primaryBtn: 'bg-[#f0b232] hover:bg-[#d99b1f] text-[#141310] shadow-sm',
    accentText: 'text-[#fcd34d]',
    badgeBg: 'bg-[#f0b232]/20 border-[#f0b232]/45 text-[#fcd34d]',
    activePill: 'bg-[#f0b232] text-[#141310] border-transparent',
    ring: 'ring-[#f0b232]',
    avatarBg: 'bg-[#f0b232]/25 text-[#fef08a]',
  },
};

export function getTeamTheme(team?: TrainerTeam): TeamThemePalette {
  return TEAM_THEMES[team ?? 'mystic'] ?? TEAM_THEMES.mystic;
}

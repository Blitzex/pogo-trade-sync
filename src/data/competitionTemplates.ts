import { tr } from '../i18n/es';
import type {
  CompetitionDayKey,
  CompetitionPresetId,
  CompetitionRule,
  CompetitionRuleGroup,
  CompetitionState,
} from '../types/appTypes';

export interface CompetitionPreset {
  id: CompetitionPresetId;
  name: string;
  subtitle: string;
  enabledGroups: CompetitionRuleGroup[];
  disabledRuleIds?: string[];
}

export const COMPETITION_GROUP_LABELS: Record<CompetitionRuleGroup, string> = {
  wild: 'Salvajes y Penalizaciones',
  special: 'Especiales y Regionales',
  raid: 'Incursiones y Legendarios',
  background: 'Fondos Especiales',
  mighty: 'Formidables (Área Silvestre)',
  custom: 'Reglas Personalizadas',
};

export const COMPETITION_GROUP_LABELS_EN: Record<CompetitionRuleGroup, string> = {
  wild: 'Wild & Penalties',
  special: 'Special & Regionals',
  raid: 'Raids & Legendaries',
  background: 'Special Backgrounds',
  mighty: 'Mighty Pokémon (Wild Area)',
  custom: 'Custom Rules',
};

export const COMPETITION_RULE_LABELS_EN: Readonly<Record<string, string>> = {
  shiny: 'Shiny',
  hundo: '100% (Hundo)',
  shundo: 'Shiny 100% (Shundo)',
  cd_shiny: 'Community Day Shiny',
  nundo: '0% (Nundo)',
  costume_shiny: 'Costume Shiny',
  unown_shiny: 'Unown Shiny',
  regional_shiny: 'Regional Shiny',
  regional_100: 'Regional 100%',
  regional_shundo: 'Regional Shiny 100%',
  legendary_shiny: 'Legendary Shiny',
  legendary_100: 'Legendary 100%',
  legendary_shiny_bg: 'Legendary Shiny w/ Background',
  legendary_shundo: 'Legendary Shiny 100%',
  bg_shiny: 'Shiny w/ Background',
  bg_100: '100% w/ Background',
  bg_shundo: 'Shundo w/ Background',
  bg_shundo_move: 'Shundo w/ Background + Special Move',
  mighty_shiny: 'Mighty Shiny',
  mighty_100: 'Mighty 100%',
  mighty_shundo: 'Mighty Shiny 100%',
};

export const COMPETITION_PRESET_EN: Readonly<Record<CompetitionPresetId, { name: string; subtitle: string }>> = {
  standard: {
    name: 'Standard 8h',
    subtitle: 'Balanced universal scoring for any big event',
  },
  gofest: {
    name: 'GO Fest',
    subtitle: 'Shiny Unown, Regionals, Costumes, Raids & Backgrounds',
  },
  gotour: {
    name: 'GO Tour',
    subtitle: 'Regionals, Costumes, Legendaries & Backgrounds with Special Moves',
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

export function getCompetitionGroupLabel(
  group: CompetitionRuleGroup,
  lang: 'es' | 'en' | 'ja' = 'es'
): string {
  if (lang === 'ja') return tr(COMPETITION_GROUP_LABELS[group], COMPETITION_GROUP_LABELS_EN[group], 'ja');
  return lang === 'en' ? COMPETITION_GROUP_LABELS_EN[group] : COMPETITION_GROUP_LABELS[group];
}

export function getCompetitionRuleLabel(
  rule: Pick<CompetitionRule, 'id' | 'label'>,
  lang: 'es' | 'en' | 'ja' = 'es'
): string {
  if (lang === 'ja') return tr(rule.label, COMPETITION_RULE_LABELS_EN[rule.id] ?? rule.label, 'ja');
  return lang === 'en' ? (COMPETITION_RULE_LABELS_EN[rule.id] ?? rule.label) : rule.label;
}

export function getCompetitionPresetCopy(
  preset: CompetitionPreset,
  lang: 'es' | 'en' | 'ja' = 'es'
): { name: string; subtitle: string } {
  if (lang === 'ja') {
    const en = COMPETITION_PRESET_EN[preset.id] ?? preset;
    return {
      name: tr(preset.name, en.name, 'ja'),
      subtitle: tr(preset.subtitle, en.subtitle, 'ja'),
    };
  }
  return lang === 'en'
    ? (COMPETITION_PRESET_EN[preset.id] ?? preset)
    : { name: preset.name, subtitle: preset.subtitle };
}

/**
 * Plantilla común lógica diseñada para eventos de 8 horas diarias (GO Fest, GO Tour, Área Silvestre...),
 * unificando probabilidades reales de Pokémon GO con penalización por Shiny de Día de la Comunidad.
 * Totalmente configurable (puntos positivos, negativos, activar/desactivar y reglas propias).
 */
export const DEFAULT_COMPETITION_RULES: CompetitionRule[] = [
  // Salvajes y penalizaciones
  { id: 'shiny', label: 'Shiny', group: 'wild', points: 1, enabled: true },
  { id: 'hundo', label: '100% (Hundo)', group: 'wild', points: 2, enabled: true },
  { id: 'shundo', label: 'Shiny 100% (Shundo)', group: 'wild', points: 12, enabled: true },
  { id: 'cd_shiny', label: 'Shiny de Día de la Comunidad', group: 'wild', points: -2, enabled: true, isPenalty: true },
  { id: 'nundo', label: '0% (Nundo)', group: 'wild', points: 2, enabled: false },

  // Especiales, Disfraces, Unown y Regionales
  { id: 'costume_shiny', label: 'Disfraz Shiny', group: 'special', points: 3, enabled: true },
  { id: 'unown_shiny', label: 'Unown Shiny', group: 'special', points: 3, enabled: true },
  { id: 'regional_shiny', label: 'Regional Shiny', group: 'special', points: 3, enabled: true },
  { id: 'regional_100', label: 'Regional 100%', group: 'special', points: 5, enabled: true },
  { id: 'regional_shundo', label: 'Regional Shiny 100%', group: 'special', points: 20, enabled: true },

  // Incursiones y Legendarios
  { id: 'legendary_shiny', label: 'Legendario Shiny', group: 'raid', points: 2, enabled: true },
  { id: 'legendary_100', label: 'Legendario 100%', group: 'raid', points: 4, enabled: true },
  { id: 'legendary_shiny_bg', label: 'Legendario Shiny con Fondo', group: 'raid', points: 5, enabled: true },
  { id: 'legendary_shundo', label: 'Legendario Shiny 100%', group: 'raid', points: 14, enabled: true },

  // Fondos Especiales
  { id: 'bg_shiny', label: 'Shiny con Fondo', group: 'background', points: 2, enabled: true },
  { id: 'bg_100', label: 'Fondo 100%', group: 'background', points: 5, enabled: true },
  { id: 'bg_shundo', label: 'Fondo Shiny 100%', group: 'background', points: 15, enabled: true },
  { id: 'bg_shundo_move', label: 'Fondo Shiny 100% + Ataque Esp.', group: 'background', points: 20, enabled: true },

  // Formidables (Mighty Pokémon — Área Silvestre)
  { id: 'mighty_shiny', label: 'Formidable Shiny', group: 'mighty', points: 2, enabled: false },
  { id: 'mighty_100', label: 'Formidable 100%', group: 'mighty', points: 3, enabled: false },
  { id: 'mighty_shundo', label: 'Formidable Shiny 100%', group: 'mighty', points: 8, enabled: false },
];

export const COMPETITION_PRESETS: CompetitionPreset[] = [
  {
    id: 'standard',
    name: 'Estándar 8h',
    subtitle: 'Plantilla común equilibrada para cualquier evento grande',
    enabledGroups: ['wild', 'special', 'raid', 'background', 'custom'],
    disabledRuleIds: ['nundo'],
  },
  {
    id: 'gofest',
    name: 'GO Fest',
    subtitle: 'Unown Shiny, Regionales, Disfraces, Incursiones y Fondos',
    enabledGroups: ['wild', 'special', 'raid', 'background', 'custom'],
    disabledRuleIds: ['nundo'],
  },
  {
    id: 'gotour',
    name: 'GO Tour',
    subtitle: 'Regionales, Disfraces, Legendarios y Fondos con Ataque Especial',
    enabledGroups: ['wild', 'special', 'raid', 'background', 'custom'],
    disabledRuleIds: ['nundo', 'unown_shiny'],
  },
  {
    id: 'wildarea',
    name: 'Área Silvestre',
    subtitle: 'Activa Formidables (Mighty), Disfraces, Legendarios y Fondos',
    enabledGroups: ['wild', 'special', 'raid', 'background', 'mighty', 'custom'],
    disabledRuleIds: ['nundo', 'unown_shiny'],
  },
];

export function applyPresetToRules(
  presetId: CompetitionPresetId,
  existingRules: CompetitionRule[] = DEFAULT_COMPETITION_RULES
): CompetitionRule[] {
  const preset = COMPETITION_PRESETS.find((p) => p.id === presetId);
  if (!preset) return existingRules.map((r) => ({ ...r }));

  const disabledSet = new Set(preset.disabledRuleIds ?? []);
  return existingRules.map((rule) => {
    if (rule.group === 'custom') return { ...rule };
    const groupOn = preset.enabledGroups.includes(rule.group);
    return {
      ...rule,
      enabled: groupOn && !disabledSet.has(rule.id),
    };
  });
}

export function createDefaultCompetitionState(
  eventName = 'Evento 8h · Competición',
  presetId: CompetitionPresetId = 'standard'
): CompetitionState {
  return {
    eventId: `evt-${Date.now()}`,
    eventName,
    presetId,
    activeDay: 'day1',
    rules: applyPresetToRules(presetId, DEFAULT_COMPETITION_RULES),
    myCountsByDay: {
      day1: {},
      day2: {},
    },
    guestPlayers: [],
    recentEvents: [],
    updatedAt: Date.now(),
  };
}

export function computeDayScore(
  counts: Record<string, number> | undefined,
  rules: CompetitionRule[]
): number {
  if (!counts) return 0;
  let total = 0;
  for (const r of rules) {
    if (!r.enabled) continue;
    const qty = counts[r.id] ?? 0;
    if (qty > 0) {
      total += qty * r.points;
    }
  }
  return total;
}

export function computePlayerTotals(
  countsByDay: Record<CompetitionDayKey, Record<string, number>> | undefined,
  rules: CompetitionRule[]
): { day1: number; day2: number; total: number; totalCatches: number } {
  const d1 = computeDayScore(countsByDay?.day1, rules);
  const d2 = computeDayScore(countsByDay?.day2, rules);
  let totalCatches = 0;
  for (const dayKey of ['day1', 'day2'] as CompetitionDayKey[]) {
    const map = countsByDay?.[dayKey];
    if (!map) continue;
    for (const r of rules) {
      if (!r.enabled) continue;
      totalCatches += Math.max(0, map[r.id] ?? 0);
    }
  }
  return { day1: d1, day2: d2, total: d1 + d2, totalCatches };
}

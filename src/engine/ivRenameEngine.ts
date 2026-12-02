export type IvDisplayStyle = 'superscript' | 'plain' | 'circled';

export interface IvRenameRules {
  ivStyle: IvDisplayStyle;
  tickSymbol: string;
  level40Threshold: number;
  level50Threshold: number;
  maxLength: number;
  includeShinySymbol: boolean;
  shinySymbol: string;
  includeShadowSymbol: boolean;
  shadowSymbol: string;
}

export const DEFAULT_IV_RENAME_RULES: IvRenameRules = {
  ivStyle: 'superscript',
  tickSymbol: '✓',
  level40Threshold: 40,
  level50Threshold: 50,
  maxLength: 12,
  includeShinySymbol: false,
  shinySymbol: '✦',
  includeShadowSymbol: false,
  shadowSymbol: '☠',
};

const SUPERSCRIPT_DIGITS = ['⁰', '¹', '²', '³', '⁴', '⁵', '⁶', '⁷', '⁸', '⁹'];
const CIRCLED_NUMS = [
  '⓪', '①', '②', '③', '④', '⑤', '⑥', '⑦', '⑧', '⑨', '⑩', '⑪', '⑫', '⑬', '⑭', '⑮',
];

export function clampIv(val: number): number {
  if (!Number.isFinite(val)) return 0;
  return Math.max(0, Math.min(15, Math.round(val)));
}

export function clampLevel(val: number): number {
  if (!Number.isFinite(val)) return 1;
  return Math.max(1, Math.min(51, Math.round(val * 2) / 2));
}

export function calculateIvPercent(atk: number, def: number, sta: number): number {
  const a = clampIv(atk);
  const d = clampIv(def);
  const s = clampIv(sta);
  return Math.round(((a + d + s) / 45) * 100);
}

export function toSuperscriptNumber(num: number): string {
  return String(Math.max(0, Math.round(num)))
    .split('')
    .map((ch) => {
      const idx = ch.charCodeAt(0) - 48;
      return idx >= 0 && idx <= 9 ? SUPERSCRIPT_DIGITS[idx] : ch;
    })
    .join('');
}

export function toCircledIvTriple(atk: number, def: number, sta: number): string {
  return `${CIRCLED_NUMS[clampIv(atk)]}${CIRCLED_NUMS[clampIv(def)]}${CIRCLED_NUMS[clampIv(sta)]}`;
}

export function getLevelTicks(
  level: number,
  rules: Pick<IvRenameRules, 'tickSymbol' | 'level40Threshold' | 'level50Threshold'> = DEFAULT_IV_RENAME_RULES
): string {
  const lvl = clampLevel(level);
  const tick = rules.tickSymbol || '✓';
  if (lvl >= rules.level50Threshold) return `${tick}${tick}`;
  if (lvl >= rules.level40Threshold) return tick;
  return '';
}

export interface RenameInput {
  speciesName: string;
  atk: number;
  def: number;
  sta: number;
  level: number;
  isShiny?: boolean;
  isShadow?: boolean;
  rules?: Partial<IvRenameRules>;
}

export interface RenameResult {
  nickname: string;
  ivPercent: number;
  ivSuffix: string;
  ticks: string;
  stars: '0*' | '1*' | '2*' | '3*' | '4*';
  wasTruncated: boolean;
}

export function getAppraisalStars(atk: number, def: number, sta: number): '0*' | '1*' | '2*' | '3*' | '4*' {
  const sum = clampIv(atk) + clampIv(def) + clampIv(sta);
  if (sum === 45) return '4*';
  if (sum >= 37) return '3*';
  if (sum >= 30) return '2*';
  if (sum >= 23) return '1*';
  return '0*';
}

/**
 * Formats a Pokémon nickname following the user's exact hierarchy:
 * e.g. `Kyurem` + 15/15/15 + Lv50 -> `Kyurem¹⁰⁰✓✓`
 *      `Kyurem` + 15/15/15 + Lv40 -> `Kyurem¹⁰⁰✓`
 *      `Kyurem` + 15/15/15 + Lv25 -> `Kyurem¹⁰⁰`
 * Automatically respects Pokémon GO's 12-character nickname limit by trimming
 * only the species name while keeping IV + level ticks intact.
 */
export function formatPokemonNickname(input: RenameInput): RenameResult {
  const rules: IvRenameRules = { ...DEFAULT_IV_RENAME_RULES, ...(input.rules ?? {}) };
  const atk = clampIv(input.atk);
  const def = clampIv(input.def);
  const sta = clampIv(input.sta);
  const ivPercent = calculateIvPercent(atk, def, sta);
  const stars = getAppraisalStars(atk, def, sta);

  let ivSuffix: string;
  if (rules.ivStyle === 'plain') {
    ivSuffix = String(ivPercent);
  } else if (rules.ivStyle === 'circled') {
    ivSuffix = toCircledIvTriple(atk, def, sta);
  } else {
    ivSuffix = toSuperscriptNumber(ivPercent);
  }

  const ticks = getLevelTicks(input.level, rules);
  const prefix =
    (rules.includeShinySymbol && input.isShiny ? rules.shinySymbol : '') +
    (rules.includeShadowSymbol && input.isShadow ? rules.shadowSymbol : '');

  const tail = `${ivSuffix}${ticks}`;
  const cleanName = input.speciesName.trim() || 'Pokémon';
  const maxLen = Math.max(6, Math.min(12, rules.maxLength || 12));

  // Count Unicode code points (how Pokémon GO counts nickname length)
  const prefixChars = Array.from(prefix);
  const tailChars = Array.from(tail);
  const nameChars = Array.from(cleanName);
  const availableForName = Math.max(1, maxLen - prefixChars.length - tailChars.length);

  const wasTruncated = nameChars.length > availableForName;
  const trimmedName = wasTruncated ? nameChars.slice(0, availableForName).join('') : cleanName;

  return {
    nickname: `${prefix}${trimmedName}${tail}`,
    ivPercent,
    ivSuffix,
    ticks,
    stars,
    wasTruncated,
  };
}

/**
 * Estimates discrete Pokémon GO IV (0–15) from an appraisal bar fill ratio [0..1].
 * Matches the pixel ratio scanner in native Android AppraisalScanner.java.
 */
export function estimateIvFromBarRatio(ratio: number, isFullRedBar = false): number {
  if (isFullRedBar || ratio >= 0.97) return 15;
  if (ratio <= 0.02) return 0;
  return clampIv(Math.round(ratio * 15));
}

export type TrainerAvatarCategory = 'pogo' | 'protagonist' | 'champion' | 'npc';

export interface TrainerAvatarOption {
  id: string; // e.g. 'trainer:red'
  file: string; // e.g. 'red.png' inside public/avatars/trainers/
  label: string;
  enLabel?: string;
  jaLabel?: string;
  category: TrainerAvatarCategory;
}

export const TRAINER_AVATAR_CATEGORIES: ReadonlyArray<{
  id: TrainerAvatarCategory;
  label: string;
  enLabel: string;
  jaLabel: string;
}> = [
  { id: 'pogo', label: 'Pokémon GO', enLabel: 'Pokémon GO', jaLabel: 'Pokémon GO' },
  { id: 'protagonist', label: 'Protagonistas', enLabel: 'Protagonists', jaLabel: '主人公' },
  { id: 'champion', label: 'Campeones y Rivales', enLabel: 'Champions & Rivals', jaLabel: 'チャンピオン・ライバル' },
  { id: 'npc', label: 'Profesores y NPCs', enLabel: 'Professors & NPCs', jaLabel: '博士・トレーナー' },
];

export const TRAINER_AVATARS: readonly TrainerAvatarOption[] = [
  // Pokémon GO
  { id: 'trainer:blanche', file: 'blanche.png', label: 'Blanche', jaLabel: 'ブランシェ', category: 'pogo' },
  { id: 'trainer:candela', file: 'candela.png', label: 'Candela', jaLabel: 'キャンデラ', category: 'pogo' },
  { id: 'trainer:spark', file: 'spark.png', label: 'Spark', jaLabel: 'スパーク', category: 'pogo' },
  { id: 'trainer:willow', file: 'willow.png', label: 'Prof. Willow', jaLabel: 'ウィロー博士', category: 'pogo' },
  { id: 'trainer:arlo', file: 'arlo.png', label: 'Arlo', jaLabel: 'アルロ', category: 'pogo' },
  { id: 'trainer:cliff', file: 'cliff.png', label: 'Cliff', jaLabel: 'クリフ', category: 'pogo' },
  { id: 'trainer:sierra', file: 'sierra.png', label: 'Sierra', jaLabel: 'シエラ', category: 'pogo' },
  // Protagonistas
  { id: 'trainer:red', file: 'red.png', label: 'Rojo', enLabel: 'Red', jaLabel: 'レッド', category: 'protagonist' },
  { id: 'trainer:blue', file: 'blue.png', label: 'Azul', enLabel: 'Blue', jaLabel: 'グリーン', category: 'protagonist' },
  { id: 'trainer:leaf', file: 'leaf.png', label: 'Hoja', enLabel: 'Leaf', jaLabel: 'リーフ', category: 'protagonist' },
  { id: 'trainer:ash', file: 'ash.png', label: 'Ash', jaLabel: 'サトシ', category: 'protagonist' },
  { id: 'trainer:ethan', file: 'ethan.png', label: 'Eco', enLabel: 'Ethan', jaLabel: 'ヒビキ', category: 'protagonist' },
  { id: 'trainer:lyra', file: 'lyra.png', label: 'Lira', enLabel: 'Lyra', jaLabel: 'コトネ', category: 'protagonist' },
  { id: 'trainer:silver', file: 'silver.png', label: 'Plata', enLabel: 'Silver', jaLabel: 'シルバー', category: 'protagonist' },
  { id: 'trainer:brendan', file: 'brendan.png', label: 'Bruno', enLabel: 'Brendan', jaLabel: 'ユウキ', category: 'protagonist' },
  { id: 'trainer:may', file: 'may.png', label: 'Aura', enLabel: 'May', jaLabel: 'ハルカ', category: 'protagonist' },
  { id: 'trainer:lucas', file: 'lucas.png', label: 'León (Sinnoh)', enLabel: 'Lucas', jaLabel: 'コウキ', category: 'protagonist' },
  { id: 'trainer:dawn', file: 'dawn.png', label: 'Maya', enLabel: 'Dawn', jaLabel: 'ヒカリ', category: 'protagonist' },
  { id: 'trainer:hilbert', file: 'hilbert.png', label: 'Lucho', enLabel: 'Hilbert', jaLabel: 'トウヤ', category: 'protagonist' },
  { id: 'trainer:hilda', file: 'hilda.png', label: 'Liza', enLabel: 'Hilda', jaLabel: 'トウコ', category: 'protagonist' },
  { id: 'trainer:rosa', file: 'rosa.png', label: 'Nanci', enLabel: 'Rosa', jaLabel: 'メイ', category: 'protagonist' },
  { id: 'trainer:nate', file: 'nate.png', label: 'Rizzo', enLabel: 'Nate', jaLabel: 'キョウヘイ', category: 'protagonist' },
  { id: 'trainer:calem', file: 'calem.png', label: 'Kalm', enLabel: 'Calem', jaLabel: 'カルム', category: 'protagonist' },
  { id: 'trainer:serena', file: 'serena.png', label: 'Serena', jaLabel: 'セレナ', category: 'protagonist' },
  { id: 'trainer:elio', file: 'elio.png', label: 'Elio', jaLabel: 'ヨウ', category: 'protagonist' },
  { id: 'trainer:selene', file: 'selene.png', label: 'Selene', jaLabel: 'ミヅキ', category: 'protagonist' },
  { id: 'trainer:victor', file: 'victor.png', label: 'Víctor', enLabel: 'Victor', jaLabel: 'マサル', category: 'protagonist' },
  { id: 'trainer:gloria', file: 'gloria.png', label: 'Gloria', jaLabel: 'ユウリ', category: 'protagonist' },
  { id: 'trainer:florian', file: 'florian.png', label: 'Florian', jaLabel: 'ハルト', category: 'protagonist' },
  { id: 'trainer:juliana', file: 'juliana.png', label: 'Juliana', jaLabel: 'アオイ', category: 'protagonist' },
  { id: 'trainer:akari', file: 'akari.png', label: 'Kira', enLabel: 'Akari', jaLabel: 'ショウ', category: 'protagonist' },
  { id: 'trainer:rei', file: 'rei.png', label: 'Luka', enLabel: 'Rei', jaLabel: 'テル', category: 'protagonist' },
  // Campeones, Líderes y Rivales
  { id: 'trainer:cynthia', file: 'cynthia.png', label: 'Cintia', enLabel: 'Cynthia', jaLabel: 'シロナ', category: 'champion' },
  { id: 'trainer:steven', file: 'steven.png', label: 'Máximo', enLabel: 'Steven', jaLabel: 'ダイゴ', category: 'champion' },
  { id: 'trainer:lance', file: 'lance.png', label: 'Lance', jaLabel: 'ワタル', category: 'champion' },
  { id: 'trainer:leon', file: 'leon.png', label: 'Lionel', enLabel: 'Leon', jaLabel: 'ダンデ', category: 'champion' },
  { id: 'trainer:n', file: 'n.png', label: 'N', jaLabel: 'N', category: 'champion' },
  { id: 'trainer:volo', file: 'volo.png', label: 'Volus', enLabel: 'Volo', jaLabel: 'ウォロ', category: 'champion' },
  { id: 'trainer:lillie', file: 'lillie.png', label: 'Lylia', enLabel: 'Lillie', jaLabel: 'リーリエ', category: 'champion' },
  { id: 'trainer:marnie', file: 'marnie.png', label: 'Roxy', enLabel: 'Marnie', jaLabel: 'マリィ', category: 'champion' },
  { id: 'trainer:nemona', file: 'nemona.png', label: 'Mencía', enLabel: 'Nemona', jaLabel: 'ネモ', category: 'champion' },
  { id: 'trainer:arven', file: 'arven.png', label: 'Damián', enLabel: 'Arven', jaLabel: 'ペパー', category: 'champion' },
  { id: 'trainer:penny', file: 'penny.png', label: 'Noa', enLabel: 'Penny', jaLabel: 'ボタン', category: 'champion' },
  { id: 'trainer:misty', file: 'misty.png', label: 'Misty', jaLabel: 'カスミ', category: 'champion' },
  { id: 'trainer:brock', file: 'brock.png', label: 'Brock', jaLabel: 'タケシ', category: 'champion' },
  { id: 'trainer:sabrina', file: 'sabrina.png', label: 'Sabrina', jaLabel: 'ナツメ', category: 'champion' },
  { id: 'trainer:giovanni', file: 'giovanni.png', label: 'Giovanni', jaLabel: 'サカキ', category: 'champion' },
  // Profesores y NPCs
  { id: 'trainer:oak', file: 'oak.png', label: 'Prof. Oak', jaLabel: 'オーキド博士', category: 'npc' },
  { id: 'trainer:kukui', file: 'kukui.png', label: 'Prof. Kukui', jaLabel: 'ククイ博士', category: 'npc' },
  { id: 'trainer:sada', file: 'sada.png', label: 'Prof. Albora', enLabel: 'Prof. Sada', jaLabel: 'オーリム博士', category: 'npc' },
  { id: 'trainer:turo', file: 'turo.png', label: 'Prof. Turo', jaLabel: 'フトゥー博士', category: 'npc' },
  { id: 'trainer:rocketgrunt', file: 'rocketgrunt.png', label: 'Recluta Rocket ♂', enLabel: 'Rocket Grunt ♂', jaLabel: 'ロケット団したっぱ ♂', category: 'npc' },
  { id: 'trainer:rocketgruntf', file: 'rocketgruntf.png', label: 'Recluta Rocket ♀', enLabel: 'Rocket Grunt ♀', jaLabel: 'ロケット団したっぱ ♀', category: 'npc' },
  { id: 'trainer:acetrainer', file: 'acetrainer.png', label: 'Entrenador Guay', enLabel: 'Ace Trainer ♂', jaLabel: 'エリートトレーナー ♂', category: 'npc' },
  { id: 'trainer:acetrainerf', file: 'acetrainerf.png', label: 'Entrenadora Guay', enLabel: 'Ace Trainer ♀', jaLabel: 'エリートトレーナー ♀', category: 'npc' },
  { id: 'trainer:hexmaniac', file: 'hexmaniac.png', label: 'Bruja', enLabel: 'Hex Maniac', jaLabel: 'オカルトマニア', category: 'npc' },
  { id: 'trainer:ballguy', file: 'ballguy.png', label: 'Bolifacio', enLabel: 'Ball Guy', jaLabel: 'ボールガイ', category: 'npc' },
];

export function getTrainerAvatarLabel(
  avatar: TrainerAvatarOption,
  lang: 'es' | 'en' | 'ja' = 'es'
): string {
  if (lang === 'ja') return avatar.jaLabel ?? avatar.enLabel ?? avatar.label;
  return lang === 'en' ? (avatar.enLabel ?? avatar.label) : avatar.label;
}

export const TRAINER_AVATAR_BY_ID = new Map<string, TrainerAvatarOption>(
  TRAINER_AVATARS.map((item) => [item.id, item])
);

function getAssetBasePrefix(): string {
  try {
    const base = (import.meta as unknown as { env?: { BASE_URL?: string } }).env?.BASE_URL;
    if (base && typeof base === 'string') {
      return base.endsWith('/') ? base : `${base}/`;
    }
  } catch {
    // fallback
  }
  return './';
}

/**
 * Returns the local bundled Unown sprite matching the first character of a username
 * (strips accents; supports a–z, '!' -> exclamation, '?' -> question).
 * Returns null for digits or any unsupported symbol so the UI shows a generic person icon.
 */
export function getUnownInitialKey(username?: string): string | null {
  const clean = (username || '')
    .trim()
    .replace(/^@+/, '')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '');
  const first = clean.charAt(0).toLowerCase();
  if (/^[a-z]$/.test(first)) return first;
  if (first === '!') return 'exclamation';
  if (first === '?') return 'question';
  return null;
}

import {
  getV4TrainerAvatarUrl,
  getV4UnownSpriteUrl,
  isV4SpritesEnabled,
} from '../services/v4SpritesFlagService';

export function getUnownAvatarUrl(username?: string): string | null {
  const key = getUnownInitialKey(username);
  if (!key) return null;
  if (isV4SpritesEnabled()) {
    return getV4UnownSpriteUrl(key, false);
  }
  return `${getAssetBasePrefix()}avatars/unown/${key}.png`;
}

export function getTrainerSpriteUrl(avatarId: string): string | null {
  const normalized = avatarId.startsWith('trainer:') ? avatarId : `trainer:${avatarId}`;
  const found = TRAINER_AVATAR_BY_ID.get(normalized);
  if (!found) return null;
  if (isV4SpritesEnabled()) {
    return getV4TrainerAvatarUrl(found.id);
  }
  return `${getAssetBasePrefix()}avatars/trainers/${found.file}`;
}

export function resolveTrainerAvatar(
  avatarId?: string,
  username?: string,
  lang: 'es' | 'en' | 'ja' = 'es'
): { url: string | null; isUnown: boolean; isGenericPerson: boolean; label: string } {
  const fallbackTrainer = lang === 'ja' ? 'トレーナー' : lang === 'en' ? 'Trainer' : 'Entrenador';
  if (avatarId && avatarId.trim()) {
    const spriteUrl = getTrainerSpriteUrl(avatarId.trim());
    if (spriteUrl) {
      const found = TRAINER_AVATAR_BY_ID.get(
        avatarId.startsWith('trainer:') ? avatarId : `trainer:${avatarId}`
      );
      return {
        url: spriteUrl,
        isUnown: false,
        isGenericPerson: false,
        label: found ? getTrainerAvatarLabel(found, lang) : username || fallbackTrainer,
      };
    }
  }
  const key = getUnownInitialKey(username);
  if (!key) {
    return {
      url: null,
      isUnown: false,
      isGenericPerson: true,
      label: username || fallbackTrainer,
    };
  }
  return {
    url: isV4SpritesEnabled()
      ? getV4UnownSpriteUrl(key, false)
      : `${getAssetBasePrefix()}avatars/unown/${key}.png`,
    isUnown: true,
    isGenericPerson: false,
    label: `Unown ${key === 'question' ? '?' : key === 'exclamation' ? '!' : key.toUpperCase()}`,
  };
}

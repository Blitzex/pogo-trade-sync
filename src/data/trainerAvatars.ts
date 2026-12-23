export type TrainerAvatarCategory = 'pogo' | 'protagonist' | 'champion' | 'npc';

export interface TrainerAvatarOption {
  id: string; // e.g. 'trainer:red'
  file: string; // e.g. 'red.png' inside public/avatars/trainers/
  label: string;
  category: TrainerAvatarCategory;
}

export const TRAINER_AVATAR_CATEGORIES: ReadonlyArray<{
  id: TrainerAvatarCategory;
  label: string;
}> = [
  { id: 'pogo', label: 'Pokémon GO' },
  { id: 'protagonist', label: 'Protagonistas' },
  { id: 'champion', label: 'Campeones y Rivales' },
  { id: 'npc', label: 'Profesores y NPCs' },
];

export const TRAINER_AVATARS: readonly TrainerAvatarOption[] = [
  // Pokémon GO
  { id: 'trainer:blanche', file: 'blanche.png', label: 'Blanche', category: 'pogo' },
  { id: 'trainer:candela', file: 'candela.png', label: 'Candela', category: 'pogo' },
  { id: 'trainer:spark', file: 'spark.png', label: 'Spark', category: 'pogo' },
  { id: 'trainer:willow', file: 'willow.png', label: 'Prof. Willow', category: 'pogo' },
  { id: 'trainer:arlo', file: 'arlo.png', label: 'Arlo', category: 'pogo' },
  { id: 'trainer:cliff', file: 'cliff.png', label: 'Cliff', category: 'pogo' },
  { id: 'trainer:sierra', file: 'sierra.png', label: 'Sierra', category: 'pogo' },
  // Protagonistas
  { id: 'trainer:red', file: 'red.png', label: 'Rojo', category: 'protagonist' },
  { id: 'trainer:blue', file: 'blue.png', label: 'Azul', category: 'protagonist' },
  { id: 'trainer:leaf', file: 'leaf.png', label: 'Hoja', category: 'protagonist' },
  { id: 'trainer:ash', file: 'ash.png', label: 'Ash', category: 'protagonist' },
  { id: 'trainer:ethan', file: 'ethan.png', label: 'Eco', category: 'protagonist' },
  { id: 'trainer:lyra', file: 'lyra.png', label: 'Lira', category: 'protagonist' },
  { id: 'trainer:silver', file: 'silver.png', label: 'Plata', category: 'protagonist' },
  { id: 'trainer:brendan', file: 'brendan.png', label: 'Bruno', category: 'protagonist' },
  { id: 'trainer:may', file: 'may.png', label: 'Aura', category: 'protagonist' },
  { id: 'trainer:lucas', file: 'lucas.png', label: 'León (Sinnoh)', category: 'protagonist' },
  { id: 'trainer:dawn', file: 'dawn.png', label: 'Maya', category: 'protagonist' },
  { id: 'trainer:hilbert', file: 'hilbert.png', label: 'Lucho', category: 'protagonist' },
  { id: 'trainer:hilda', file: 'hilda.png', label: 'Liza', category: 'protagonist' },
  { id: 'trainer:rosa', file: 'rosa.png', label: 'Nanci', category: 'protagonist' },
  { id: 'trainer:nate', file: 'nate.png', label: 'Rizzo', category: 'protagonist' },
  { id: 'trainer:calem', file: 'calem.png', label: 'Kalm', category: 'protagonist' },
  { id: 'trainer:serena', file: 'serena.png', label: 'Serena', category: 'protagonist' },
  { id: 'trainer:elio', file: 'elio.png', label: 'Elio', category: 'protagonist' },
  { id: 'trainer:selene', file: 'selene.png', label: 'Selene', category: 'protagonist' },
  { id: 'trainer:victor', file: 'victor.png', label: 'Víctor', category: 'protagonist' },
  { id: 'trainer:gloria', file: 'gloria.png', label: 'Gloria', category: 'protagonist' },
  { id: 'trainer:florian', file: 'florian.png', label: 'Florian', category: 'protagonist' },
  { id: 'trainer:juliana', file: 'juliana.png', label: 'Juliana', category: 'protagonist' },
  { id: 'trainer:akari', file: 'akari.png', label: 'Kira', category: 'protagonist' },
  { id: 'trainer:rei', file: 'rei.png', label: 'Luka', category: 'protagonist' },
  // Campeones, Líderes y Rivales
  { id: 'trainer:cynthia', file: 'cynthia.png', label: 'Cintia', category: 'champion' },
  { id: 'trainer:steven', file: 'steven.png', label: 'Máximo', category: 'champion' },
  { id: 'trainer:lance', file: 'lance.png', label: 'Lance', category: 'champion' },
  { id: 'trainer:leon', file: 'leon.png', label: 'Lionel', category: 'champion' },
  { id: 'trainer:n', file: 'n.png', label: 'N', category: 'champion' },
  { id: 'trainer:volo', file: 'volo.png', label: 'Volus', category: 'champion' },
  { id: 'trainer:lillie', file: 'lillie.png', label: 'Lylia', category: 'champion' },
  { id: 'trainer:marnie', file: 'marnie.png', label: 'Roxy', category: 'champion' },
  { id: 'trainer:nemona', file: 'nemona.png', label: 'Mencía', category: 'champion' },
  { id: 'trainer:arven', file: 'arven.png', label: 'Damián', category: 'champion' },
  { id: 'trainer:penny', file: 'penny.png', label: 'Noa', category: 'champion' },
  { id: 'trainer:misty', file: 'misty.png', label: 'Misty', category: 'champion' },
  { id: 'trainer:brock', file: 'brock.png', label: 'Brock', category: 'champion' },
  { id: 'trainer:sabrina', file: 'sabrina.png', label: 'Sabrina', category: 'champion' },
  { id: 'trainer:giovanni', file: 'giovanni.png', label: 'Giovanni', category: 'champion' },
  // Profesores y NPCs
  { id: 'trainer:oak', file: 'oak.png', label: 'Prof. Oak', category: 'npc' },
  { id: 'trainer:kukui', file: 'kukui.png', label: 'Prof. Kukui', category: 'npc' },
  { id: 'trainer:sada', file: 'sada.png', label: 'Prof. Albora', category: 'npc' },
  { id: 'trainer:turo', file: 'turo.png', label: 'Prof. Turo', category: 'npc' },
  { id: 'trainer:rocketgrunt', file: 'rocketgrunt.png', label: 'Recluta Rocket ♂', category: 'npc' },
  { id: 'trainer:rocketgruntf', file: 'rocketgruntf.png', label: 'Recluta Rocket ♀', category: 'npc' },
  { id: 'trainer:acetrainer', file: 'acetrainer.png', label: 'Entrenador Guay', category: 'npc' },
  { id: 'trainer:acetrainerf', file: 'acetrainerf.png', label: 'Entrenadora Guay', category: 'npc' },
  { id: 'trainer:hexmaniac', file: 'hexmaniac.png', label: 'Bruja', category: 'npc' },
  { id: 'trainer:ballguy', file: 'ballguy.png', label: 'Bolifacio', category: 'npc' },
];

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

export function getUnownAvatarUrl(username?: string): string | null {
  const key = getUnownInitialKey(username);
  if (!key) return null;
  return `${getAssetBasePrefix()}avatars/unown/${key}.png`;
}

export function getTrainerSpriteUrl(avatarId: string): string | null {
  const normalized = avatarId.startsWith('trainer:') ? avatarId : `trainer:${avatarId}`;
  const found = TRAINER_AVATAR_BY_ID.get(normalized);
  if (!found) return null;
  return `${getAssetBasePrefix()}avatars/trainers/${found.file}`;
}

export function resolveTrainerAvatar(
  avatarId?: string,
  username?: string
): { url: string | null; isUnown: boolean; isGenericPerson: boolean; label: string } {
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
        label: found?.label || username || 'Entrenador',
      };
    }
  }
  const key = getUnownInitialKey(username);
  if (!key) {
    return {
      url: null,
      isUnown: false,
      isGenericPerson: true,
      label: username || 'Entrenador',
    };
  }
  return {
    url: `${getAssetBasePrefix()}avatars/unown/${key}.png`,
    isUnown: true,
    isGenericPerson: false,
    label: `Unown ${key === 'question' ? '?' : key === 'exclamation' ? '!' : key.toUpperCase()}`,
  };
}

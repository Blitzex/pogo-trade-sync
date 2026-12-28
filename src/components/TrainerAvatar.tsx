import React from 'react';
import { User } from 'lucide-react';
import { resolveTrainerAvatar } from '../data/trainerAvatars';
import { isV4SpritesEnabled } from '../services/v4SpritesFlagService';
import { useI18n } from '../i18n/useI18n';
import type { TrainerTeam } from '../types/appTypes';

interface TrainerAvatarProps {
  username?: string;
  avatarId?: string;
  team?: TrainerTeam | string;
  size?: 'xs' | 'sm' | 'md' | 'lg' | 'xl';
  className?: string;
}

const SIZE_CLASSES: Record<NonNullable<TrainerAvatarProps['size']>, string> = {
  xs: 'w-7 h-7',
  sm: 'w-9 h-9',
  md: 'w-11 h-11',
  lg: 'w-12 h-12',
  xl: 'w-16 h-16',
};

const PERSON_ICON_CLASSES: Record<NonNullable<TrainerAvatarProps['size']>, string> = {
  xs: 'w-4 h-4',
  sm: 'w-5 h-5',
  md: 'w-6 h-6',
  lg: 'w-6 h-6',
  xl: 'w-8 h-8',
};

function getTeamBgClass(team?: string): string {
  switch (team) {
    case 'mystic':
      return 'bg-[#5865F2]/20 border-[#5865F2]/45 text-[#5865F2]';
    case 'valor':
      return 'bg-[#F23F43]/20 border-[#F23F43]/45 text-[#F23F43]';
    case 'instinct':
      return 'bg-[#F0B232]/22 border-[#F0B232]/50 text-[#D99B16]';
    default:
      return 'bg-zinc-200/80 border-zinc-300/80 text-zinc-600';
  }
}

/**
 * Renders the trainer's offline bundled profile icon:
 * - Default: the Unown sprite corresponding to the first letter of their username
 *   (or a clean generic person icon if the username starts with a digit or unsupported symbol).
 * - Custom: the selected Pokémon trainer / NPC pixel sprite bundled inside the APK.
 */
export const TrainerAvatar: React.FC<TrainerAvatarProps> = ({
  username,
  avatarId,
  team,
  size = 'md',
  className = '',
}) => {
  const { lang, t } = useI18n();
  const resolved = resolveTrainerAvatar(avatarId, username, lang);
  const bg = getTeamBgClass(team);
  const altText = username
    ? t(`Avatar de ${username}`, `${username}'s avatar`)
    : resolved.label;

  return (
    <div
      className={`${SIZE_CLASSES[size]} rounded-full border-2 overflow-hidden flex items-center justify-center shrink-0 ${bg} ${className}`}
      title={resolved.label}
    >
      {resolved.isGenericPerson || !resolved.url ? (
        <User
          className={`${PERSON_ICON_CLASSES[size]} select-none pointer-events-none`}
          aria-label={altText}
        />
      ) : (
        <img
          src={resolved.url}
          alt={altText}
          loading="lazy"
          style={resolved.isUnown || isV4SpritesEnabled() ? undefined : { imageRendering: 'pixelated' }}
          className={
            resolved.isUnown
              ? 'w-full h-full object-contain scale-[1.35] select-none pointer-events-none'
              : 'w-full h-full object-contain scale-[1.08] select-none pointer-events-none'
          }
        />
      )}
    </div>
  );
};

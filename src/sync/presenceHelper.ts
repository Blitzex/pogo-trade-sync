import type { AppLanguage, MemberSnapshot } from '../types/appTypes';
import { getAppLanguage } from '../i18n/es';

/** A trainer is considered genuinely online only if a live heartbeat arrived within the last 2 minutes. */
export const ONLINE_THRESHOLD_MS = 2 * 60 * 1000;

export interface FriendPresenceInfo {
  isOnline: boolean;
  label: string;
}

export function getFriendPresenceInfo(
  snap: Pick<MemberSnapshot, 'lastOnlineAt' | 'updatedAt'>,
  nowMs: number = Date.now(),
  lang?: AppLanguage
): FriendPresenceInfo {
  const effective = lang ?? getAppLanguage();
  const isJa = effective === 'ja';
  const isEn = effective === 'en';
  const lastLive = snap.lastOnlineAt ?? 0;
  if (lastLive > 0 && nowMs - lastLive <= ONLINE_THRESHOLD_MS) {
    return { isOnline: true, label: isJa ? 'オンライン' : isEn ? 'Online' : 'En línea' };
  }

  const refTs = Math.max(lastLive, snap.updatedAt || 0);
  if (!refTs) {
    return { isOnline: false, label: isJa ? '同期済み' : isEn ? 'Synced' : 'Sincronizado' };
  }

  const diffMs = Math.max(0, nowMs - refTs);
  const mins = Math.floor(diffMs / 60_000);
  if (mins < 60) {
    return {
      isOnline: false,
      label:
        mins <= 2
          ? isJa
            ? 'たった今同期'
            : isEn
              ? 'Synced just now'
              : 'Sincronizado ahora'
          : isJa
            ? `同期 · ${mins}分前`
            : isEn
              ? `Synced · ${mins}m ago`
              : `Sincronizado · hace ${mins} min`,
    };
  }
  const hours = Math.floor(mins / 60);
  if (hours < 24) {
    return {
      isOnline: false,
      label: isJa
        ? `同期 · ${hours}時間前`
        : isEn
          ? `Synced · ${hours}h ago`
          : `Sincronizado · hace ${hours} h`,
    };
  }
  const days = Math.floor(hours / 24);
  return {
    isOnline: false,
    label:
      days === 1
        ? isJa
          ? '同期 · 昨日'
          : isEn
            ? 'Synced · yesterday'
            : 'Sincronizado · ayer'
        : isJa
          ? `同期 · ${days}日前`
          : isEn
            ? `Synced · ${days}d ago`
            : `Sincronizado · hace ${days} d`,
  };
}

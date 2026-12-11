import type { MemberSnapshot } from '../types/appTypes';

/** A trainer is considered genuinely online only if a live heartbeat arrived within the last 2 minutes. */
export const ONLINE_THRESHOLD_MS = 2 * 60 * 1000;

export interface FriendPresenceInfo {
  isOnline: boolean;
  label: string;
}

export function getFriendPresenceInfo(
  snap: Pick<MemberSnapshot, 'lastOnlineAt' | 'updatedAt'>,
  nowMs: number = Date.now()
): FriendPresenceInfo {
  const lastLive = snap.lastOnlineAt ?? 0;
  if (lastLive > 0 && nowMs - lastLive <= ONLINE_THRESHOLD_MS) {
    return { isOnline: true, label: 'En línea' };
  }

  const refTs = Math.max(lastLive, snap.updatedAt || 0);
  if (!refTs) {
    return { isOnline: false, label: 'Sincronizado' };
  }

  const diffMs = Math.max(0, nowMs - refTs);
  const mins = Math.floor(diffMs / 60_000);
  if (mins < 60) {
    return {
      isOnline: false,
      label: mins <= 2 ? 'Sincronizado ahora' : `Sincronizado · hace ${mins} min`,
    };
  }
  const hours = Math.floor(mins / 60);
  if (hours < 24) {
    return { isOnline: false, label: `Sincronizado · hace ${hours} h` };
  }
  const days = Math.floor(hours / 24);
  return {
    isOnline: false,
    label: days === 1 ? 'Sincronizado · ayer' : `Sincronizado · hace ${days} d`,
  };
}

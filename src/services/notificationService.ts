import { Capacitor } from '@capacitor/core';
import { LocalNotifications } from '@capacitor/local-notifications';

const CHANNEL_ID = 'pogo-sync-updates';
let channelInitialized = false;

/** Deterministic positive 31-bit Android notification ID per friend/group to prevent alert flooding. */
function stableNotificationId(groupKey?: string): number {
  if (!groupKey) {
    return Math.max(1000, Math.floor(Date.now() % 2_000_000_000));
  }
  let hash = 2166136261;
  for (let i = 0; i < groupKey.length; i++) {
    hash ^= groupKey.charCodeAt(i);
    hash = Math.imul(hash, 16777619);
  }
  return 10_000 + (Math.abs(hash) % 1_900_000_000);
}

export async function initNotifications(): Promise<boolean> {
  try {
    if (Capacitor.isNativePlatform()) {
      const perm = await LocalNotifications.checkPermissions();
      if (perm.display !== 'granted') {
        const req = await LocalNotifications.requestPermissions();
        if (req.display !== 'granted') return false;
      }

      if (!channelInitialized) {
        await LocalNotifications.createChannel({
          id: CHANNEL_ID,
          name: 'Actualizaciones de amigos Pokémon GO',
          description: 'Avisos agrupados cuando un amigo actualiza sus listas o envía una solicitud',
          importance: 4,
          visibility: 1,
          vibration: true,
        });
        channelInitialized = true;
      }
      return true;
    }

    if (typeof window !== 'undefined' && 'Notification' in window) {
      if (Notification.permission === 'granted') return true;
      if (Notification.permission === 'default') {
        const res = await Notification.requestPermission();
        return res === 'granted';
      }
    }
  } catch {
    // Ignore permission errors in headless/test environments
  }
  return false;
}

export async function sendUpdateNotification(
  title: string,
  body: string,
  groupKey?: string
): Promise<boolean> {
  try {
    if (Capacitor.isNativePlatform()) {
      const granted = await initNotifications();
      if (!granted) return false;
      await LocalNotifications.schedule({
        notifications: [
          {
            id: stableNotificationId(groupKey),
            title,
            body,
            channelId: CHANNEL_ID,
            schedule: { at: new Date(Date.now() + 250) },
          },
        ],
      });
      return true;
    }

    if (typeof window !== 'undefined' && 'Notification' in window && Notification.permission === 'granted') {
      new Notification(title, { body, tag: groupKey || undefined });
      return true;
    }
  } catch {
    // Graceful fallback: in-app toast will still show
  }
  return false;
}

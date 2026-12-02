import { Capacitor } from '@capacitor/core';
import { LocalNotifications } from '@capacitor/local-notifications';

const CHANNEL_ID = 'pogo-sync-updates';
let channelInitialized = false;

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
          name: 'Actualizaciones de filtros Pokémon GO',
          description: 'Avisos en tiempo real cuando un amigo actualiza su lista de Cienes, Shinies o disfraces',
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

export async function sendUpdateNotification(title: string, body: string): Promise<boolean> {
  try {
    if (Capacitor.isNativePlatform()) {
      await initNotifications();
      await LocalNotifications.schedule({
        notifications: [
          {
            id: Math.floor(Date.now() % 2147483640),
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
      new Notification(title, { body });
      return true;
    }
  } catch {
    // Graceful fallback: in-app toast will still show
  }
  return false;
}

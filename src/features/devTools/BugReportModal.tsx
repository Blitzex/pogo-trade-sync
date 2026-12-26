import React, { useState } from 'react';
import { X, Bug, Send } from 'lucide-react';
import { Capacitor } from '@capacitor/core';
import { useI18n } from '../../i18n/useI18n';
import { getBackendProvider } from '../../services/backend/BackendRegistry';
import { getRecentDiagnosticLogs, recordDiagnosticLog } from '../../services/loggerService';
import type { AppVersionInfo } from '../../services/updaterService';
import type { BackendMode, BugReportItem } from '../../types/appTypes';

interface BugReportModalProps {
  open: boolean;
  reporterName: string;
  currentScreen: string;
  appVersion: AppVersionInfo;
  backendMode?: BackendMode;
  customBackendUrl?: string;
  onClose: () => void;
  onToast: (msg: string) => void;
}

const SCREEN_OPTIONS: ReadonlyArray<{ es: string; en: string }> = [
  { es: 'Inicio / Amigos', en: 'Home / Friends' },
  { es: 'Pokédex / Filtros', en: 'Pokédex / Filters' },
  { es: 'Escáner flotante IV / XXL / Captura β', en: 'Floating Scanner IV / XXL / Catch β' },
  { es: 'Evaluador PvP', en: 'PvP Evaluator' },
  { es: 'Intercambios / Tarjeta PNG', en: 'Trades / PNG Card' },
  { es: 'Competición 8h', en: '8h Competition' },
  { es: 'Calculadora de Cajas', en: 'Shop Box Calculator' },
  { es: 'Planificador de Eventos', en: 'Event Planner' },
  { es: 'Limpiar Inventario / Raids', en: 'Storage Cleaner / Raids' },
  { es: 'Perfil / Respaldo / Otro', en: 'Profile / Backup / Other' },
];

function resolveInitialScreen(currentScreen: string): string {
  if (!currentScreen) return SCREEN_OPTIONS[0].es;
  const match = SCREEN_OPTIONS.find(
    (opt) => opt.es === currentScreen || opt.en === currentScreen
  );
  return match ? match.es : currentScreen;
}

export const BugReportModal: React.FC<BugReportModalProps> = ({
  open,
  reporterName,
  currentScreen,
  appVersion,
  backendMode = 'custom_server',
  customBackendUrl = '',
  onClose,
  onToast,
}) => {
  const { isEn, t } = useI18n();
  const [screen, setScreen] = useState(() => resolveInitialScreen(currentScreen));
  const [description, setDescription] = useState('');
  const [sending, setSending] = useState(false);

  if (!open) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const text = description.trim();
    if (text.length < 8) {
      onToast(
        t(
          'Describe el fallo brevemente (mínimo 8 caracteres)',
          'Briefly describe the bug (at least 8 characters)'
        )
      );
      return;
    }

    setSending(true);
    recordDiagnosticLog('BugReport', `Submitting report for screen=${screen}`);
    const report: BugReportItem = {
      id: `bug-${Date.now()}-${Math.random().toString(36).slice(2, 6)}`,
      createdAt: Date.now(),
      reporterName: reporterName || t('Entrenador', 'Trainer'),
      screen,
      description: text,
      appVersion: `${appVersion.versionName} (${appVersion.versionCode})`,
      platform: Capacitor.isNativePlatform() ? `Android (${Capacitor.getPlatform()})` : 'Web',
      recentLogs: getRecentDiagnosticLogs(20),
    };

    try {
      const provider = getBackendProvider(backendMode, customBackendUrl);
      const res = await provider.bugReports.submitBugReport(report);
      onToast(res.message);
      if (res.ok) {
        setDescription('');
        onClose();
      }
    } catch {
      onToast(
        t(
          'No se pudo enviar el reporte; inténtalo con conexión.',
          'Could not send the report; please try again when online.'
        )
      );
    } finally {
      setSending(false);
    }
  };

  const logLinesCount = getRecentDiagnosticLogs(20).length;

  return (
    <div
      role="dialog"
      className="fixed inset-0 z-50 bg-black/65 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
      onClick={onClose}
    >
      <div
        className="w-full max-w-md soft-card rounded-3xl p-5 space-y-3.5 shadow-2xl"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-2">
            <div className="w-9 h-9 rounded-2xl bg-rose-500/20 text-rose-400 flex items-center justify-center">
              <Bug className="w-5 h-5" />
            </div>
            <div>
              <h3 className="text-sm font-black text-zinc-900">
                {t('Reportar un error', 'Report a bug')}
              </h3>
              <p className="text-[11px] text-zinc-500">
                {t(
                  'Se envía cifrado junto a la versión y registros técnicos',
                  'Sent encrypted along with app version and diagnostic logs'
                )}
              </p>
            </div>
          </div>
          <button
            type="button"
            aria-label={t('Cerrar reporte de error', 'Close bug report')}
            onClick={onClose}
            className="p-2 rounded-full bg-zinc-100 text-zinc-600"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        <form onSubmit={handleSubmit} className="space-y-3">
          <label className="block text-[11px] font-bold text-zinc-500 space-y-1">
            <span>{t('Sección afectada', 'Affected section')}</span>
            <select
              value={screen}
              onChange={(e) => setScreen(e.target.value)}
              className="w-full px-3 py-2 rounded-2xl bg-zinc-100 text-xs font-bold text-zinc-900"
            >
              {SCREEN_OPTIONS.map((opt) => (
                <option key={opt.es} value={opt.es}>
                  {isEn ? opt.en : opt.es}
                </option>
              ))}
            </select>
          </label>

          <label className="block text-[11px] font-bold text-zinc-500 space-y-1">
            <span>{t('¿Qué ha ocurrido?', 'What happened?')}</span>
            <textarea
              rows={4}
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              placeholder={t(
                'Ej: Al escanear un Pikachu con sombrero no detectó la altura...',
                'E.g.: When scanning a costumed Pikachu it failed to detect the height...'
              )}
              className="w-full p-3 rounded-2xl bg-zinc-100 text-xs text-zinc-900 placeholder:text-zinc-400 focus:outline-none"
            />
          </label>

          <div className="text-[10px] font-mono text-zinc-500 px-1">
            {t('Adjunto automático:', 'Auto-attached:')} v{appVersion.versionName} ·{' '}
            {Capacitor.isNativePlatform() ? 'Android' : 'Web'} ·{' '}
            {t(`${logLinesCount} líneas de diagnóstico`, `${logLinesCount} diagnostic lines`)}
          </div>

          <button
            type="submit"
            disabled={sending}
            className="w-full py-2.5 rounded-full team-btn text-xs font-extrabold flex items-center justify-center gap-1.5 disabled:opacity-50"
          >
            <Send className="w-3.5 h-3.5" />
            {sending
              ? t('Enviando cifrado...', 'Sending encrypted...')
              : t('Enviar reporte', 'Send report')}
          </button>
        </form>
      </div>
    </div>
  );
};

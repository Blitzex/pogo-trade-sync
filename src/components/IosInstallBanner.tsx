import React, { useState } from 'react';
import { Share, Smartphone, X } from 'lucide-react';
import { useI18n } from '../i18n/useI18n';
import { isIOSPlatform, isStandalonePwa } from '../services/updaterService';

const DISMISS_KEY = 'tradesync_ios_install_banner_dismissed_v1';

/**
 * Compact install hint shown strictly on iOS Safari before the user adds the PWA
 * to their iPhone Home Screen. Never renders on Android or inside standalone installs.
 */
export const IosInstallBanner: React.FC = () => {
  const { lang, isEn, t } = useI18n();
  const [dismissed, setDismissed] = useState<boolean>(() => {
    try {
      return typeof window !== 'undefined' && window.localStorage.getItem(DISMISS_KEY) === '1';
    } catch {
      return false;
    }
  });

  if (dismissed || !isIOSPlatform() || isStandalonePwa()) {
    return null;
  }

  const handleDismiss = () => {
    setDismissed(true);
    try {
      window.localStorage.setItem(DISMISS_KEY, '1');
    } catch {
      // ignore storage errors
    }
  };

  return (
    <div className="rounded-2xl bg-slate-900/90 border border-amber-500/40 p-3 flex items-start gap-2.5 text-xs shadow-sm">
      <div className="w-8 h-8 rounded-xl bg-amber-500/15 text-amber-300 flex items-center justify-center shrink-0 mt-0.5">
        <Smartphone className="w-4 h-4" />
      </div>
      <div className="min-w-0 flex-1 space-y-0.5">
        <div className="font-extrabold text-slate-100">
          {t('Instálala primero en tu iPhone', 'Install it on your iPhone first')}
        </div>
        <p className="text-[11px] text-slate-300 leading-snug">
          {lang === 'ja' ? (
            <>
              Safariの{' '}
              <span className="inline-flex items-center gap-0.5 font-extrabold text-amber-300">
                <Share className="w-3 h-3 inline" /> 共有
              </span>{' '}
              → <strong>「ホーム画面に追加」</strong>をタップしてアイコンから開くと、アカウント・リスト・フレンドが安全に保存されオフラインでも利用できます。
            </>
          ) : isEn ? (
            <>
              Tap{' '}
              <span className="inline-flex items-center gap-0.5 font-extrabold text-amber-300">
                <Share className="w-3 h-3 inline" /> Share
              </span>{' '}
              in Safari → <strong>&quot;Add to Home Screen&quot;</strong> and open it from that
              icon so your account, lists, and friends stay saved and it works offline.
            </>
          ) : (
            <>
              Pulsa{' '}
              <span className="inline-flex items-center gap-0.5 font-extrabold text-amber-300">
                <Share className="w-3 h-3 inline" /> Compartir
              </span>{' '}
              en Safari → <strong>«Añadir a pantalla de inicio»</strong> y ábrela desde ese icono
              para que tu cuenta, listas y amigos queden siempre guardados y funcione offline.
            </>
          )}
        </p>
      </div>
      <button
        type="button"
        onClick={handleDismiss}
        aria-label={t('Cerrar aviso de instalación en iPhone', 'Dismiss iPhone install notice')}
        className="p-1 rounded-lg text-slate-400 hover:text-slate-100 shrink-0"
      >
        <X className="w-4 h-4" />
      </button>
    </div>
  );
};

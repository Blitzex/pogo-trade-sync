import React from 'react';
import {
  X,
  Info,
  ShieldCheck,
  Scale,
  Bug,
  RefreshCw,
  ExternalLink,
  Code2,
} from 'lucide-react';
import { APP_INFO } from '../../config/appInfo';
import type { AppVersionInfo } from '../../services/updaterService';
import type { FeatureFlags } from '../../types/appTypes';

interface AppInfoModalProps {
  open: boolean;
  appVersion: AppVersionInfo;
  featureFlags?: FeatureFlags;
  checkingUpdate: boolean;
  onCheckUpdate: () => void;
  onOpenBugReport: () => void;
  onOpenDevMode?: () => void;
  isDeveloperProfile: boolean;
  onClose: () => void;
}

export const AppInfoModal: React.FC<AppInfoModalProps> = ({
  open,
  appVersion,
  featureFlags,
  checkingUpdate,
  onCheckUpdate,
  onOpenBugReport,
  onOpenDevMode,
  isDeveloperProfile,
  onClose,
}) => {
  if (!open) return null;

  const showCredits = featureFlags?.showDeveloperCredits ?? APP_INFO.showDeveloperCredits;

  return (
    <div
      role="dialog"
      className="fixed inset-0 z-50 bg-black/65 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
      onClick={onClose}
    >
      <div
        className="w-full max-w-lg max-h-[86vh] overflow-y-auto soft-card rounded-3xl p-5 space-y-4 shadow-2xl"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center justify-between gap-2">
          <div className="flex items-center gap-2.5">
            <div className="w-10 h-10 rounded-2xl team-btn flex items-center justify-center shrink-0">
              <Info className="w-5 h-5" />
            </div>
            <div>
              <h2 className="text-base font-black text-zinc-900">{APP_INFO.appName}</h2>
              <p className="text-xs font-mono text-zinc-500">
                v{appVersion.versionName} (build {appVersion.versionCode}) · {APP_INFO.releaseDate}
              </p>
            </div>
          </div>
          <button
            type="button"
            aria-label="Cerrar información"
            onClick={onClose}
            className="p-2 rounded-full bg-zinc-100 text-zinc-600"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Quick Actions: Update Check & Bug Report */}
        <div className="grid grid-cols-2 gap-2">
          <button
            type="button"
            disabled={checkingUpdate}
            onClick={onCheckUpdate}
            className="py-2.5 px-3 rounded-2xl bg-zinc-100 hover:bg-zinc-200 text-xs font-extrabold text-zinc-800 flex items-center justify-center gap-1.5"
          >
            <RefreshCw className={`w-3.5 h-3.5 ${checkingUpdate ? 'animate-spin' : ''}`} />
            {checkingUpdate ? 'Buscando...' : 'Buscar actualización'}
          </button>
          <button
            type="button"
            onClick={() => {
              onClose();
              onOpenBugReport();
            }}
            className="py-2.5 px-3 rounded-2xl team-btn text-xs font-extrabold flex items-center justify-center gap-1.5"
          >
            <Bug className="w-3.5 h-3.5" />
            Reportar un fallo
          </button>
        </div>

        {/* Developer Credits (HIDDEN by default unless featureFlags.showDeveloperCredits is enabled) */}
        {showCredits && (
          <div className="p-3.5 rounded-2xl bg-indigo-500/10 border border-indigo-500/30 space-y-2">
            <div className="text-xs font-black text-zinc-900">
              Desarrollado por {APP_INFO.developer.name}
            </div>
            <div className="text-[11px] text-zinc-500">{APP_INFO.developer.role}</div>
            <div className="flex flex-wrap gap-1.5">
              {APP_INFO.developer.socials.map((s) => (
                <a
                  key={s.id}
                  href={s.url}
                  target="_blank"
                  rel="noreferrer"
                  className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-zinc-100 text-[11px] font-bold text-zinc-800"
                >
                  {s.label}: {s.handle}
                  <ExternalLink className="w-3 h-3" />
                </a>
              ))}
            </div>
          </div>
        )}

        {/* Legal Notice */}
        <div className="p-3.5 rounded-2xl bg-zinc-50 border border-zinc-200/70 space-y-1.5">
          <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
            <Scale className="w-4 h-4 team-text" />
            Aviso Legal
          </div>
          <p className="text-[11px] text-zinc-600 leading-relaxed">{APP_INFO.legalNotice}</p>
        </div>

        {/* In-App Privacy Policy */}
        <div className="p-3.5 rounded-2xl bg-zinc-50 border border-zinc-200/70 space-y-2">
          <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
            <ShieldCheck className="w-4 h-4 text-emerald-500" />
            Política de Privacidad
          </div>
          <ul className="space-y-1.5 text-[11px] text-zinc-600 leading-relaxed list-disc pl-4">
            {APP_INFO.privacyPolicy.map((item, idx) => (
              <li key={idx}>{item}</li>
            ))}
          </ul>
        </div>

        {/* Developer Mode entry ONLY visible for normalized profile "blitzex" */}
        {isDeveloperProfile && onOpenDevMode && (
          <button
            type="button"
            onClick={() => {
              onClose();
              onOpenDevMode();
            }}
            className="w-full py-2.5 rounded-2xl bg-zinc-100 border border-zinc-300/60 text-xs font-extrabold text-zinc-700 flex items-center justify-center gap-1.5"
          >
            <Code2 className="w-4 h-4" />
            Abrir Modo Desarrollador
          </button>
        )}
      </div>
    </div>
  );
};

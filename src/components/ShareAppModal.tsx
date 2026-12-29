import React, { useState } from 'react';
import { Copy, Share2, Smartphone, X } from 'lucide-react';
import { APP_INFO } from '../config/appInfo';
import { isPlayStoreChannel } from '../services/distributionChannelService';
import { copyTextToClipboard, shareTextNative } from '../services/storageService';
import { useI18n } from '../i18n/useI18n';

type ShareTarget = 'android' | 'ios' | 'both';

interface ShareAppModalProps {
  open: boolean;
  myFriendCode?: string;
  myUsername?: string;
  onToast: (msg: string) => void;
  onClose: () => void;
}

export const ShareAppModal: React.FC<ShareAppModalProps> = ({
  open,
  myFriendCode,
  myUsername,
  onToast,
  onClose,
}) => {
  const { t } = useI18n();
  const [target, setTarget] = useState<ShareTarget>('both');
  const [includeFriendCode, setIncludeFriendCode] = useState(Boolean(myFriendCode));

  if (!open) return null;

  const cleanCode = myFriendCode?.trim() ?? '';
  const cleanUser = myUsername?.trim() ?? '';
  const inviteWebUrl = cleanUser
    ? `${APP_INFO.iosPwaUrl}?ref=${encodeURIComponent(cleanUser)}`
    : APP_INFO.iosPwaUrl;

  const onPlayStore = isPlayStoreChannel();
  const androidShareUrl = onPlayStore
    ? 'https://play.google.com/store/apps/details?id=com.tradesyncpg.app'
    : APP_INFO.directApkDownloadUrl;
  const androidShareLabel = onPlayStore
    ? t('Android (Google Play Store):', 'Android (Google Play Store):')
    : t('Android (descarga directa de APK):', 'Android (direct APK download):');

  const buildShareMessage = (): string => {
    const lines = [
      t(
        'TradeSync PG — Listas sincronizadas de Pokémon GO (100%, Shinies, Vivillon, Eventos e Intercambios):',
        'TradeSync PG — Synced Pokémon GO lists (100%, Shinies, Vivillon, Events & Trades):'
      ),
    ];
    if (target === 'android' || target === 'both') {
      lines.push(`${androidShareLabel} ${androidShareUrl}`);
    }
    if (target === 'ios' || target === 'both') {
      lines.push(
        `${t(
          'iPhone / iOS (abrir en Safari → Compartir → Añadir a pantalla de inicio):',
          'iPhone / iOS (open in Safari → Share → Add to Home Screen):'
        )} ${inviteWebUrl}`
      );
    } else if (cleanUser) {
      lines.push(
        t(
          `Enlace de invitación (nos añade automáticamente como amigos al registrarte): ${inviteWebUrl}`,
          `Invite link (automatically adds us as friends when you register): ${inviteWebUrl}`
        )
      );
    }
    if (includeFriendCode && cleanCode) {
      lines.push(
        cleanUser
          ? t(
              `Mi Código de Amigo (${cleanUser}): ${cleanCode}`,
              `My Friend Code (${cleanUser}): ${cleanCode}`
            )
          : t(`Mi Código de Amigo: ${cleanCode}`, `My Friend Code: ${cleanCode}`)
      );
    }
    return lines.join('\n');
  };

  const targetLabel =
    target === 'android'
      ? 'Android'
      : target === 'ios'
        ? 'iPhone'
        : t('Android e iPhone', 'Android & iPhone');

  const handleNativeShare = async () => {
    const ok = await shareTextNative(`TradeSync PG (${targetLabel})`, buildShareMessage());
    if (ok) {
      onToast(t(`Enlace para ${targetLabel} listo para compartir.`, `Link for ${targetLabel} ready to share.`));
    }
  };

  const handleCopyMessage = async () => {
    const ok = await copyTextToClipboard(buildShareMessage());
    if (ok) {
      onToast(t(`Mensaje para ${targetLabel} copiado al portapapeles.`, `Message for ${targetLabel} copied to clipboard.`));
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
      role="dialog"
      aria-modal="true"
      aria-label={t('Compartir TradeSync PG', 'Share TradeSync PG')}
      onClick={onClose}
    >
      <div
        className="w-full max-w-md rounded-3xl bg-slate-900 border border-slate-700/80 shadow-2xl overflow-hidden flex flex-col max-h-[88dvh]"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="px-5 py-4 bg-gradient-to-r from-rose-700/90 via-red-700/85 to-amber-600/85 text-white flex items-center justify-between gap-2">
          <div className="flex items-center gap-2 min-w-0">
            <Share2 className="w-5 h-5 shrink-0" />
            <div className="min-w-0">
              <h2 className="text-base font-black leading-tight truncate">
                {t('Compartir TradeSync PG', 'Share TradeSync PG')}
              </h2>
              <p className="text-[11px] opacity-90">
                {t('Elige si compartes para Android, iPhone o ambos', 'Choose whether to share for Android, iPhone, or both')}
              </p>
            </div>
          </div>
          <button
            type="button"
            onClick={onClose}
            aria-label={t('Cerrar compartir', 'Close share')}
            className="w-8 h-8 rounded-full bg-white/15 hover:bg-white/25 flex items-center justify-center shrink-0"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        <div className="p-4 overflow-y-auto space-y-3 text-slate-100">
          {/* Selector Android / iPhone / Ambos */}
          <div className="space-y-1.5">
            <div className="text-[11px] font-extrabold uppercase tracking-wider text-slate-400">
              {t('¿Para qué móvil lo compartes?', 'Which phone are you sharing for?')}
            </div>
            <div className="grid grid-cols-3 gap-2">
              {(
                [
                  { id: 'android', label: 'Android' },
                  { id: 'ios', label: 'iPhone' },
                  { id: 'both', label: t('Ambos', 'Both') },
                ] as const
              ).map((opt) => (
                <button
                  key={opt.id}
                  type="button"
                  onClick={() => setTarget(opt.id)}
                  className={`py-2.5 px-2 rounded-xl text-xs font-extrabold border inline-flex items-center justify-center gap-1 transition ${
                    target === opt.id
                      ? 'bg-amber-500 text-slate-950 border-amber-400 shadow-sm'
                      : 'bg-slate-800/80 text-slate-200 border-slate-700 hover:bg-slate-800'
                  }`}
                >
                  <Smartphone className="w-3.5 h-3.5" />
                  {opt.label}
                </button>
              ))}
            </div>
          </div>

          {/* Vista previa del enlace / instrucciones */}
          <div className="p-3 rounded-xl bg-slate-950/75 border border-slate-800 space-y-2 text-xs">
            {(target === 'android' || target === 'both') && (
              <div className="space-y-0.5">
                <div className="font-extrabold text-amber-300">
                  {onPlayStore
                    ? t('Android (Google Play Store)', 'Android (Google Play Store)')
                    : t('Android (descarga directa de APK)', 'Android (direct APK download)')}
                </div>
                <div className="text-[11px] font-mono text-slate-300 break-all">
                  {androidShareUrl}
                </div>
              </div>
            )}
            {(target === 'ios' || target === 'both') && (
              <div className="space-y-0.5">
                <div className="font-extrabold text-amber-300">iPhone / iOS (Safari)</div>
                <div className="text-[11px] font-mono text-slate-300 break-all">
                  {inviteWebUrl}
                </div>
                {cleanUser && (
                  <div className="text-[10.5px] text-emerald-400 font-semibold">
                    {t(
                      `Incluye tu invitación (@${cleanUser}): al registrarse seréis amigos automáticamente.`,
                      `Includes your invite (@${cleanUser}): automatically adds you as friends on signup.`
                    )}
                  </div>
                )}
                <div className="text-[10.5px] text-slate-400">
                  {t(
                    'Abrir en Safari → Compartir (↑) → Añadir a pantalla de inicio.',
                    'Open in Safari → Share (↑) → Add to Home Screen.'
                  )}
                </div>
              </div>
            )}
          </div>

          {cleanCode && (
            <label className="flex items-center gap-2.5 p-3 rounded-xl bg-slate-800/60 border border-slate-700/80 cursor-pointer text-xs">
              <input
                type="checkbox"
                checked={includeFriendCode}
                onChange={(e) => setIncludeFriendCode(e.target.checked)}
                className="w-4 h-4 accent-amber-400"
              />
              <div className="min-w-0">
                <div className="font-bold text-slate-100">
                  {t('Incluir mi Código de Amigo', 'Include my Friend Code')}
                </div>
                <div className="text-[11px] font-mono text-amber-300">{cleanCode}</div>
              </div>
            </label>
          )}

          <div className="grid grid-cols-2 gap-2 pt-1">
            <button
              type="button"
              onClick={handleNativeShare}
              className="py-2.5 px-3 rounded-xl bg-rose-600 hover:bg-rose-500 text-white text-xs font-extrabold flex items-center justify-center gap-1.5 shadow-sm"
            >
              <Share2 className="w-4 h-4" />
              {t('Compartir', 'Share')}
            </button>
            <button
              type="button"
              onClick={handleCopyMessage}
              className="py-2.5 px-3 rounded-xl bg-slate-800 hover:bg-slate-700 border border-slate-700 text-slate-100 text-xs font-extrabold flex items-center justify-center gap-1.5"
            >
              <Copy className="w-4 h-4" />
              {t('Copiar texto', 'Copy text')}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

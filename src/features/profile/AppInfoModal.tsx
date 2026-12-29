import React, { useEffect, useState } from 'react';
import {
  X,
  Info,
  ShieldCheck,
  Scale,
  Bug,
  Heart,
  ExternalLink,
} from 'lucide-react';
import { APP_INFO } from '../../config/appInfo';
import type { AppVersionInfo } from '../../services/updaterService';
import type { FeatureFlags } from '../../types/appTypes';
import {
  fetchPublicDeveloperCard,
  type PublicDeveloperCard,
} from '../../services/developerCardService';
import {
  PLAY_TIP_TIERS,
  getPlayBillingStatus,
  launchPlayTipPurchase,
  loadPlayTipProducts,
  type PlayBillingProduct,
} from '../../services/playBillingService';
import { DeveloperCardView } from '../devTools/DeveloperCardView';
import { useI18n } from '../../i18n/useI18n';

interface AppInfoModalProps {
  open: boolean;
  appVersion: AppVersionInfo;
  featureFlags?: FeatureFlags;
  customBackendUrl?: string;
  currentUsername?: string;
  alreadyFriendWithDev?: boolean;
  requestSentToDev?: boolean;
  onSendFriendRequest?: (query: string) => Promise<{ ok: boolean; message?: string }>;
  onToast?: (msg: string) => void;
  onOpenBugReport: () => void;
  onClose: () => void;
}

export const AppInfoModal: React.FC<AppInfoModalProps> = ({
  open,
  appVersion,
  featureFlags,
  customBackendUrl,
  currentUsername,
  alreadyFriendWithDev = false,
  requestSentToDev = false,
  onSendFriendRequest,
  onToast,
  onOpenBugReport,
  onClose,
}) => {
  const { lang, isEn, t, strings } = useI18n();
  const [remoteDevCard, setRemoteDevCard] = useState<PublicDeveloperCard | null>(null);
  const [remoteVisible, setRemoteVisible] = useState(false);
  const [playBillingReady, setPlayBillingReady] = useState(false);
  const [playProducts, setPlayProducts] = useState<Record<string, PlayBillingProduct>>({});
  const [buyingTipId, setBuyingTipId] = useState<string | null>(null);

  useEffect(() => {
    if (!open) return;
    let cancelled = false;
    void fetchPublicDeveloperCard(customBackendUrl).then((res) => {
      if (!cancelled) {
        setRemoteVisible(res.visible);
        setRemoteDevCard(res.card);
      }
    });
    void getPlayBillingStatus().then((st) => {
      if (cancelled || !st.available) return;
      setPlayBillingReady(true);
      void loadPlayTipProducts().then((list) => {
        if (cancelled) return;
        const byId: Record<string, PlayBillingProduct> = {};
        for (const item of list) byId[item.productId] = item;
        setPlayProducts(byId);
      });
    });
    return () => {
      cancelled = true;
    };
  }, [open, customBackendUrl]);

  if (!open) return null;

  const fallbackVisible = featureFlags?.showDeveloperCredits ?? APP_INFO.showDeveloperCredits;
  const shouldShowCredits = (remoteVisible && Boolean(remoteDevCard)) || fallbackVisible;

  const cardToDisplay: PublicDeveloperCard | null = remoteDevCard
    ? remoteDevCard
    : fallbackVisible
      ? {
          username: APP_INFO.developer.name,
          role:
            lang === 'ja'
              ? '制作者・メイン開発者'
              : isEn
                ? 'Creator & lead developer'
                : APP_INFO.developer.role,
          description: '',
          appFriendCode: '',
          team: 'harmony',
          socials: APP_INFO.developer.socials.map((s) => ({ ...s, enabled: true })),
          updatedAt: 0,
        }
      : null;

  const privacyBullets =
    lang === 'ja'
      ? [
          '100%ローカル画面スキャン＆OCR処理：フローティングスキャナー有効時、スクリーンショットは端末メモリ内（オフラインML Kit）でのみ解析され、数値読み取り直後に破棄されます。画像がサーバーへ送信・保存されることはありません。',
          'プライベートアカウント＆暗号化保管庫：プロフィールとクラウドバックアップはユーザー名・パスワードに紐づき、TradeSync PG専用サーバーへ保存される前に端末内でAES-256-GCMによるエンドツーエンド暗号化が行われます。',
          strings.legal.telemetryPrivacy,
          '位置情報不要のビビヨンフレンド検索：検索への掲載を許可した場合でも、表示されるのはユーザー名・ビビヨン模様・フレンドコード・交換概要のみです。位置情報や国名は一切要求・共有されません。',
          'トラッカー・広告ゼロ：商用解析SDKは一切含まず、データの販売も行いません。設定画面からいつでも全ローカルデータをエクスポートまたは削除できます。',
        ]
      : isEn
        ? [
            '100% local screen capture & OCR processing: when you enable the floating scanner, screenshots are analyzed strictly in your phone memory (offline ML Kit) and discarded immediately after reading the values. Images are never uploaded or stored on any server.',
            'Private account & encrypted vault: your profile and cloud backup are linked to your username and password and end-to-end encrypted with AES-256-GCM on your device before being saved to the private TradeSync PG server.',
            strings.legal.telemetryPrivacy,
            'Location-free Vivillon Friend Finder: if you opt in to appear in the finder, only your username, Vivillon pattern, friend code, and trade summary are shown. Location and country are never requested or shared.',
            'Zero trackers or ads: the app contains no commercial analytics SDKs and never sells data. You can export or delete all your local data anytime from Settings.',
          ]
        : APP_INFO.privacyPolicy;

  const isSelf =
    Boolean(currentUsername) &&
    currentUsername!.trim().toLowerCase() === (cardToDisplay?.username || 'blitzex').toLowerCase();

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
                v{appVersion.versionName} · {APP_INFO.releaseDate}
              </p>
            </div>
          </div>
          <button
            type="button"
            aria-label={t('Cerrar información', 'Close app info')}
            onClick={onClose}
            className="p-2 rounded-full bg-zinc-100 text-zinc-600"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Direct Bug Report Action (Updates live in Ajustes; Dev Panel lives on Home for Blitzex) */}
        <button
          type="button"
          onClick={() => {
            onClose();
            onOpenBugReport();
          }}
          className="w-full py-2.5 px-3 rounded-2xl team-btn text-xs font-extrabold flex items-center justify-center gap-1.5"
        >
          <Bug className="w-3.5 h-3.5" />
          {t('Reportar un fallo', 'Report a bug')}
        </button>

        {/* Developer Credits Card (controlled in real time from Blitzex's Developer Panel; hidden by default) */}
        {shouldShowCredits && cardToDisplay && (
          <div className="space-y-1.5">
            <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500 px-1">
              {t('Sobre el desarrollador', 'About the developer')}
            </div>
            <DeveloperCardView
              card={cardToDisplay}
              isSelf={isSelf}
              alreadyFriend={alreadyFriendWithDev}
              requestAlreadySent={requestSentToDev}
              appVersionName={appVersion.versionName}
              senderUsername={currentUsername}
              serverUrl={customBackendUrl}
              onSendFriendRequest={onSendFriendRequest}
              onToast={onToast}
            />
          </div>
        )}

        {/* Voluntary Google Play Billing Support (strictly playStore flavor only; zero digital perks) */}
        {playBillingReady && (
          <div className="p-3.5 rounded-2xl bg-zinc-50 border border-zinc-200/70 space-y-2.5">
            <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
              <Heart className="w-4 h-4 text-rose-500" />
              {t('Apoyar el desarrollo', 'Support development', '開発を応援する')}
            </div>
            <p className="text-[11px] text-zinc-600 leading-relaxed">
              {t(
                'TradeSync PG es gratis y sin anuncios. Si te resulta útil, puedes invitar a un refresco al desarrollador mediante Google Play (apoyo 100 % voluntario; todas las funciones son iguales para todos).',
                'TradeSync PG is free with zero ads. If you find it useful, you can send an optional tip via Google Play (100% voluntary; every feature stays free for everyone).',
                'TradeSync PGは完全無料・広告なしです。よろしければGoogle Play経由で開発者を任意で応援できます（機能差は一切ありません）。'
              )}
            </p>
            <div className="grid grid-cols-3 gap-2">
              {PLAY_TIP_TIERS.map((tier) => {
                const liveProd = playProducts[tier.productId];
                const priceLabel = liveProd?.formattedPrice || tier.fallbackPrice;
                const label =
                  lang === 'ja' ? tier.labelJa : isEn ? tier.labelEn : tier.labelEs;
                const busy = buyingTipId === tier.productId;
                return (
                  <button
                    key={tier.productId}
                    type="button"
                    disabled={Boolean(buyingTipId)}
                    onClick={async () => {
                      setBuyingTipId(tier.productId);
                      try {
                        const res = await launchPlayTipPurchase(tier.productId);
                        if (res.ok) {
                          onToast?.(
                            t(
                              '¡Muchísimas gracias por apoyar TradeSync PG!',
                              'Thank you so much for supporting TradeSync PG!',
                              'TradeSync PGへの応援ありがとうございます！'
                            )
                          );
                        } else if (res.status !== 'cancelled') {
                          onToast?.(
                            t(
                              'No se pudo completar el pago en Google Play ahora mismo.',
                              'Could not complete Google Play checkout right now.',
                              '現在Google Playの決済を開始できませんでした。'
                            )
                          );
                        }
                      } finally {
                        setBuyingTipId(null);
                      }
                    }}
                    className="p-2.5 rounded-xl bg-white border border-zinc-200 hover:border-rose-400/60 flex flex-col items-center justify-center gap-1 text-center disabled:opacity-50"
                  >
                    <span className="text-base leading-none">{tier.emoji}</span>
                    <span className="text-[10px] font-bold text-zinc-700 leading-tight">
                      {busy ? '...' : label}
                    </span>
                    <span className="text-[11px] font-black text-rose-500">{priceLabel}</span>
                  </button>
                );
              })}
            </div>
          </div>
        )}

        {/* Legal Notice */}
        <div className="p-3.5 rounded-2xl bg-zinc-50 border border-zinc-200/70 space-y-1.5">
          <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
            <Scale className="w-4 h-4 team-text" />
            {t('Aviso Legal', 'Legal Notice')}
          </div>
          <p className="text-[11px] text-zinc-600 leading-relaxed">{strings.legal.notice}</p>
        </div>

        {/* In-App Privacy Policy */}
        <div className="p-3.5 rounded-2xl bg-zinc-50 border border-zinc-200/70 space-y-2">
          <div className="text-xs font-extrabold text-zinc-900 flex items-center gap-1.5">
            <ShieldCheck className="w-4 h-4 text-emerald-500" />
            {t('Política de Privacidad', 'Privacy Policy')}
          </div>
          <ul className="space-y-1.5 text-[11px] text-zinc-600 leading-relaxed list-disc pl-4">
            {privacyBullets.map((item, idx) => (
              <li key={idx}>{item}</li>
            ))}
          </ul>
          <div className="pt-1 flex flex-wrap gap-2">
            <a
              href={APP_INFO.privacyPolicyUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-1 text-[11px] font-bold text-sky-500 underline"
            >
              {t('Ver política web', 'Web privacy policy', 'Webプライバシーポリシー')}
              <ExternalLink className="w-3 h-3" />
            </a>
            <a
              href={APP_INFO.deleteAccountUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-1 text-[11px] font-bold text-rose-500 underline"
            >
              {t('Eliminación de cuenta', 'Account deletion', 'アカウント削除ガイド')}
              <ExternalLink className="w-3 h-3" />
            </a>
          </div>
        </div>
      </div>
    </div>
  );
};

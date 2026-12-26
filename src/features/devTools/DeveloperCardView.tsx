import React, { useState } from 'react';
import {
  Copy,
  Check,
  UserPlus,
  ExternalLink,
  Bug,
  Sparkles,
  CheckCircle2,
  Clock,
  MessageSquarePlus,
  Send,
  Lightbulb,
  Heart,
  Lock,
} from 'lucide-react';
import { TrainerAvatar } from '../../components/TrainerAvatar';
import {
  VIVILLON_PATTERNS,
  getVivillonLocalizedName,
  getVivillonSpriteUrl,
} from '../../data/vivillon';
import { useI18n } from '../../i18n/useI18n';
import { copyTextToClipboard } from '../../services/storageService';
import { getTeamLabel } from '../../theme/teamTheme';
import type { TrainerTeam } from '../../types/appTypes';
import {
  submitDeveloperFeedback,
  type DeveloperFeedbackCategory,
  type PublicDeveloperCard,
} from '../../services/developerCardService';

interface DeveloperCardViewProps {
  card: PublicDeveloperCard;
  isPreview?: boolean;
  isSelf?: boolean;
  alreadyFriend?: boolean;
  requestAlreadySent?: boolean;
  appVersionName?: string;
  senderUsername?: string;
  serverUrl?: string;
  onSendFriendRequest?: (friendCodeOrUser: string) => Promise<{ ok: boolean; message?: string }>;
  onToast?: (msg: string) => void;
}

const TEAM_BADGES: Record<string, { team: TrainerTeam; badge: string }> = {
  mystic: { team: 'mystic', badge: 'bg-[#5865F2]/20 text-[#818cf8] border-[#5865F2]/40' },
  valor: { team: 'valor', badge: 'bg-[#F23F43]/20 text-[#fb7185] border-[#F23F43]/40' },
  instinct: { team: 'instinct', badge: 'bg-[#F0B232]/20 text-[#fbbf24] border-[#F0B232]/40' },
};

/**
 * Sanitized Developer Trainer Card shared between AppInfoModal (public view) and
 * DeveloperModePanel (live preview before publishing).
 * Privacy invariant: NEVER shows private location or Pokémon GO friend code — only the
 * TradeSync PG app friend code (XXXX-XXXX) so the user must be accepted as a friend first.
 */
export const DeveloperCardView: React.FC<DeveloperCardViewProps> = ({
  card,
  isPreview = false,
  isSelf = false,
  alreadyFriend = false,
  requestAlreadySent = false,
  appVersionName,
  senderUsername,
  serverUrl,
  onSendFriendRequest,
  onToast,
}) => {
  const { lang, t } = useI18n();
  const [copied, setCopied] = useState(false);
  const [sending, setSending] = useState(false);
  const [sentNow, setSentNow] = useState(false);
  const [feedbackOpen, setFeedbackOpen] = useState(false);
  const [feedbackCategory, setFeedbackCategory] = useState<DeveloperFeedbackCategory>('suggestion');
  const [feedbackText, setFeedbackText] = useState('');
  const [sendingFeedback, setSendingFeedback] = useState(false);
  const [feedbackSentOk, setFeedbackSentOk] = useState(false);

  const teamInfo = TEAM_BADGES[card.team] ?? null;
  const viv = card.vivillonPatternId
    ? VIVILLON_PATTERNS.find((v) => v.id === card.vivillonPatternId)
    : null;
  const vivName = viv ? getVivillonLocalizedName(viv, lang) : '';
  const isRequested = requestAlreadySent || sentNow;
  const displayRole =
    card.role === 'Creador y desarrollador de TradeSync PG'
      ? t(
          'Creador y desarrollador de TradeSync PG',
          'Creator and developer of TradeSync PG'
        )
      : card.role;

  const handleCopyAppCode = async () => {
    if (!card.appFriendCode) return;
    await copyTextToClipboard(card.appFriendCode);
    setCopied(true);
    onToast?.(
      t(
        `Código de amigo de la app (${card.appFriendCode}) copiado`,
        `App friend code (${card.appFriendCode}) copied`
      )
    );
    setTimeout(() => setCopied(false), 1600);
  };

  const handleRequestFriend = async () => {
    if (isPreview || isSelf || alreadyFriend || isRequested || !onSendFriendRequest) return;
    setSending(true);
    try {
      const target = card.appFriendCode || card.username;
      const res = await onSendFriendRequest(target);
      if (res.ok) {
        setSentNow(true);
      }
      if (res.message) onToast?.(res.message);
    } finally {
      setSending(false);
    }
  };

  const handleSubmitFeedback = async (e: React.FormEvent) => {
    e.preventDefault();
    if (isPreview) return;
    const clean = feedbackText.trim();
    if (clean.length < 3) {
      onToast?.(
        t(
          'Escribe al menos un breve comentario antes de enviarlo.',
          'Write at least a short comment before sending.'
        )
      );
      return;
    }
    setSendingFeedback(true);
    try {
      const res = await submitDeveloperFeedback({
        category: feedbackCategory,
        message: clean,
        appVersion: appVersionName,
        senderUsername,
        serverUrl,
      });
      if (!res.ok) {
        onToast?.(
          t(
            'No se pudo enviar el comentario ahora. Revisa tu conexión.',
            'Could not send the comment right now. Check your connection.'
          )
        );
        return;
      }
      setFeedbackText('');
      setFeedbackSentOk(true);
      onToast?.(
        t(
          '¡Comentario enviado al buzón interno del desarrollador!',
          'Comment sent to the developer inbox!'
        )
      );
      setTimeout(() => {
        setFeedbackSentOk(false);
        setFeedbackOpen(false);
      }, 1800);
    } finally {
      setSendingFeedback(false);
    }
  };

  return (
    <div className="p-4 rounded-2xl bg-indigo-500/10 border border-indigo-500/30 space-y-3">
      {/* Header: Trainer Summary (Avatar + Nick + Role + Team + Level + Vivillon — ZERO location) */}
      <div className="flex items-start gap-3">
        <TrainerAvatar
          username={card.username}
          avatarId={card.avatarId}
          team={card.team}
          size="lg"
        />
        <div className="min-w-0 flex-1 space-y-1">
          <div className="flex items-center gap-1.5 flex-wrap">
            <span className="text-sm font-black text-zinc-900">@{card.username}</span>
            {card.trainerLevel && (
              <span className="px-2 py-0.5 rounded-full bg-zinc-200/80 text-zinc-700 text-[10px] font-mono font-extrabold">
                {t(`Nv. ${card.trainerLevel}`, `Lv. ${card.trainerLevel}`)}
              </span>
            )}
            {teamInfo && (
              <span
                className={`px-2 py-0.5 rounded-full text-[10px] font-extrabold border ${teamInfo.badge}`}
              >
                {getTeamLabel(teamInfo.team, lang)}
              </span>
            )}
          </div>
          <div className="text-[11px] font-bold text-indigo-400">{displayRole}</div>
          {viv && (
            <div className="inline-flex items-center gap-1 text-[10.5px] font-bold text-emerald-500">
              <img
                src={getVivillonSpriteUrl(viv)}
                alt={vivName}
                className="w-4 h-4 object-contain"
              />
              <Bug className="w-3 h-3" />
              <span>Vivillon {vivName}</span>
            </div>
          )}
        </div>
      </div>

      {/* Editable Bio / Description */}
      {card.description.trim() && (
        <p className="text-xs text-zinc-700 leading-relaxed whitespace-pre-line bg-zinc-50/70 rounded-xl p-2.5 border border-zinc-200/60">
          {card.description}
        </p>
      )}

      {/* Optional Sanitized Collection Summary */}
      {card.stats && (
        <div className="grid grid-cols-4 gap-1.5 text-center">
          <div className="p-1.5 rounded-xl bg-zinc-50 border border-zinc-200/70">
            <div className="text-xs font-black text-zinc-900">{card.stats.hundoMissingCount}</div>
            <div className="text-[9.5px] font-bold text-zinc-500">
              {t('100% faltan', '100% needed')}
            </div>
          </div>
          <div className="p-1.5 rounded-xl bg-zinc-50 border border-zinc-200/70">
            <div className="text-xs font-black text-amber-500">{card.stats.shinyMissingCount}</div>
            <div className="text-[9.5px] font-bold text-zinc-500">
              {t('Shiny faltan', 'Shiny needed')}
            </div>
          </div>
          <div className="p-1.5 rounded-xl bg-zinc-50 border border-zinc-200/70">
            <div className="text-xs font-black text-rose-400">{card.stats.shundosCount}</div>
            <div className="text-[9.5px] font-bold text-zinc-500">Shundos ★</div>
          </div>
          <div className="p-1.5 rounded-xl bg-zinc-50 border border-zinc-200/70">
            <div className="text-xs font-black text-sky-400">{card.stats.nundosCount}</div>
            <div className="text-[9.5px] font-bold text-zinc-500">0% Nundos</div>
          </div>
        </div>
      )}

      {/* TradeSync PG App Friend Code (NEVER Pokémon GO code!) */}
      {card.appFriendCode && (
        <div className="p-2.5 rounded-xl bg-zinc-50 border border-zinc-200/70 space-y-2">
          <div className="flex items-center justify-between gap-2">
            <div>
              <div className="text-[10px] font-bold uppercase tracking-wider text-zinc-500">
                {t('Código de amigo en la app', 'App friend code')}
              </div>
              <div className="text-sm font-mono font-black team-text tracking-widest select-all">
                {card.appFriendCode}
              </div>
            </div>
            <button
              type="button"
              onClick={() => void handleCopyAppCode()}
              className="px-2.5 py-1.5 rounded-xl bg-zinc-200 text-zinc-900 text-[10.5px] font-extrabold flex items-center gap-1 shrink-0"
            >
              {copied ? <Check className="w-3.5 h-3.5 text-emerald-500" /> : <Copy className="w-3.5 h-3.5" />}
              {copied ? t('Copiado', 'Copied') : t('Copiar', 'Copy')}
            </button>
          </div>

          {!isSelf && (
            <button
              type="button"
              disabled={isPreview || alreadyFriend || isRequested || sending}
              onClick={() => void handleRequestFriend()}
              className={`w-full py-2 rounded-xl text-[11px] font-extrabold flex items-center justify-center gap-1.5 transition ${
                alreadyFriend
                  ? 'bg-emerald-500/20 text-emerald-500 border border-emerald-500/40'
                  : isRequested
                    ? 'bg-amber-500/20 text-amber-500 border border-amber-500/40'
                    : 'team-btn disabled:opacity-70'
              }`}
            >
              {alreadyFriend ? (
                <>
                  <CheckCircle2 className="w-3.5 h-3.5" />
                  {t('Ya sois amigos en TradeSync PG', 'Already friends on TradeSync PG')}
                </>
              ) : isRequested ? (
                <>
                  <Clock className="w-3.5 h-3.5" />
                  {t('Solicitud pendiente de aceptación', 'Friend request pending approval')}
                </>
              ) : (
                <>
                  <UserPlus className="w-3.5 h-3.5" />
                  {sending
                    ? t('Enviando solicitud...', 'Sending request...')
                    : isPreview
                      ? t(
                          'Enviar solicitud de amistad (vista previa)',
                          'Send friend request (preview)'
                        )
                      : t('Enviar solicitud de amistad', 'Send friend request')}
                </>
              )}
            </button>
          )}
          <div className="text-[10px] text-zinc-500 flex items-center gap-1">
            <Sparkles className="w-3 h-3 text-indigo-400 shrink-0" />
            <span>
              {t(
                'El código de Pokémon GO y las listas solo son visibles tras aceptar la amistad.',
                'Your Pokémon GO code and lists are only visible after accepting the friend request.'
              )}
            </span>
          </div>
        </div>
      )}

      {/* Optional Enabled Social Links */}
      {card.socials.length > 0 && (
        <div className="flex flex-wrap gap-1.5">
          {card.socials.map((s) => (
            <a
              key={s.id}
              href={s.url}
              target="_blank"
              rel="noreferrer"
              className="inline-flex items-center gap-1 px-2.5 py-1 rounded-full bg-zinc-100 border border-zinc-200/70 text-[11px] font-bold text-zinc-800 hover:opacity-90"
            >
              {s.label}
              {s.handle ? `: ${s.handle}` : ''}
              <ExternalLink className="w-3 h-3" />
            </a>
          ))}
        </div>
      )}

      {/* Internal 1-way Developer Comment Box (NOT a chat — private for developer + AI) */}
      <div className="space-y-2">
        <button
          type="button"
          onClick={() => setFeedbackOpen((v) => !v)}
          className="w-full py-2 px-3 rounded-xl bg-zinc-50 border border-indigo-500/30 text-[11px] font-extrabold text-zinc-800 flex items-center justify-center gap-1.5 hover:border-indigo-400/60 transition"
        >
          <MessageSquarePlus className="w-3.5 h-3.5 text-indigo-400" />
          {feedbackOpen
            ? t('Ocultar formulario de comentario', 'Hide comment form')
            : isPreview
              ? t(
                  'Enviar comentario al desarrollador (vista previa)',
                  'Send comment to the developer (preview)'
                )
              : t('Enviar comentario al desarrollador', 'Send comment to the developer')}
        </button>

        {feedbackOpen && (
          <form
            onSubmit={(e) => void handleSubmitFeedback(e)}
            className="p-3 rounded-xl bg-zinc-50 border border-zinc-200/80 space-y-2.5"
          >
            <div className="grid grid-cols-3 gap-1.5">
              {(
                [
                  ['bug', t('Error', 'Bug'), Bug],
                  ['suggestion', t('Idea / Mejora', 'Idea / Feature'), Lightbulb],
                  ['thanks', t('Gracias', 'Thanks'), Heart],
                ] as const
              ).map(([catId, catLabel, CatIcon]) => (
                <button
                  key={catId}
                  type="button"
                  onClick={() => setFeedbackCategory(catId)}
                  className={`py-1.5 px-2 rounded-xl text-[10.5px] font-extrabold border flex items-center justify-center gap-1 transition ${
                    feedbackCategory === catId
                      ? 'team-pill-active'
                      : 'bg-white border-zinc-200 text-zinc-600'
                  }`}
                >
                  <CatIcon className="w-3 h-3 shrink-0" />
                  <span>{catLabel}</span>
                </button>
              ))}
            </div>

            <textarea
              rows={3}
              maxLength={1000}
              value={feedbackText}
              disabled={isPreview || sendingFeedback}
              onChange={(e) => setFeedbackText(e.target.value)}
              placeholder={
                feedbackCategory === 'bug'
                  ? t(
                      'Cuéntame qué error concreto has visto y en qué apartado...',
                      'Tell me which bug you ran into and in which section...'
                    )
                  : feedbackCategory === 'thanks'
                    ? t('Escribe tu mensaje de agradecimiento...', 'Write your thank-you message...')
                    : t(
                        'Propón cambios, funciones o mejoras que te gustaría ver en la app...',
                        'Suggest changes, features, or improvements you would like to see in the app...'
                      )
              }
              className="w-full px-3 py-2 rounded-xl bg-white border border-zinc-200 text-xs text-zinc-900 resize-none disabled:opacity-60"
            />

            <div className="flex items-center justify-between gap-2">
              <span className="text-[10px] text-zinc-500 flex items-center gap-1 leading-tight">
                <Lock className="w-3 h-3 shrink-0 text-emerald-500" />
                {t(
                  'Mensaje interno privado (no es chat): solo para mejorar la app.',
                  'Private internal message (not a chat): used only to improve the app.'
                )}
              </span>
              <span className="text-[10px] font-mono text-zinc-400 shrink-0">
                {feedbackText.length}/1000
              </span>
            </div>

            <button
              type="submit"
              disabled={isPreview || sendingFeedback || feedbackText.trim().length < 3}
              className="w-full py-2 rounded-xl team-btn text-xs font-extrabold flex items-center justify-center gap-1.5 disabled:opacity-55"
            >
              {feedbackSentOk ? (
                <>
                  <CheckCircle2 className="w-3.5 h-3.5" />
                  {t('¡Enviado! Gracias por tu comentario', 'Sent! Thanks for your feedback')}
                </>
              ) : (
                <>
                  <Send className="w-3.5 h-3.5" />
                  {sendingFeedback
                    ? t('Enviando...', 'Sending...')
                    : isPreview
                      ? t(
                          'Enviar comentario (desactivado en vista previa)',
                          'Send comment (disabled in preview)'
                        )
                      : t('Enviar comentario', 'Send comment')}
                </>
              )}
            </button>
          </form>
        )}
      </div>

      {/* AI Co-development Attribution */}
      <div className="pt-1 border-t border-indigo-500/20 text-[10px] text-zinc-500 flex items-center justify-between gap-2">
        <span>
          {t(
            'Realizada con la ayuda de Antigravity (IA · Google DeepMind)',
            'Built with the help of Antigravity (AI · Google DeepMind)'
          )}
        </span>
      </div>
    </div>
  );
};

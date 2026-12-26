import React, { useState } from 'react';
import { Lock, ShieldCheck, Eye, EyeOff, KeyRound } from 'lucide-react';
import type { AccountBackupPayload, TrainerProfile } from '../types/appTypes';
import {
  loginAccountWithPassword,
  registerAccountWithPassword,
  type AccountSession,
} from '../services/accountAuthService';
import { useI18n } from '../i18n/useI18n';

interface AccountPasswordSetupModalProps {
  open: boolean;
  profile: TrainerProfile;
  currentBackup: AccountBackupPayload;
  serverUrl?: string;
  onSuccess: (session: AccountSession, restoredBackup?: AccountBackupPayload) => void;
  onDismissForNow: () => void;
}

/**
 * Shown to existing trainers updating onto the dedicated TradeSync PG server
 * so they bind their existing profile (`@username`) to a private password and
 * end-to-end encrypted cloud vault with zero data loss.
 */
export const AccountPasswordSetupModal: React.FC<AccountPasswordSetupModalProps> = ({
  open,
  profile,
  currentBackup,
  serverUrl,
  onSuccess,
  onDismissForNow,
}) => {
  const { t } = useI18n();
  const [mode, setMode] = useState<'create' | 'link_existing'>('create');
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [showPass, setShowPass] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);

  if (!open) return null;

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);

    if (password.length < 6) {
      setError(t('La contraseña debe tener al menos 6 caracteres.', 'Password must be at least 6 characters long.'));
      return;
    }

    if (mode === 'create' && password !== confirmPassword) {
      setError(t('Las contraseñas no coinciden.', 'Passwords do not match.'));
      return;
    }

    setBusy(true);
    try {
      if (mode === 'create') {
        const res = await registerAccountWithPassword({
          username: profile.username,
          password,
          profileId: profile.id,
          initialBackup: currentBackup,
          serverUrl,
        });
        if (!res.ok || !res.session) {
          if (res.code === 'username_taken') {
            setMode('link_existing');
            setError(
              t(
                `@${profile.username} ya tiene contraseña registrada en el servidor. Introdúcela para vincular este móvil.`,
                `@${profile.username} already has a password registered on the server. Enter it to link this phone.`
              )
            );
            return;
          }
          setError(res.error || t('No se pudo vincular tu cuenta.', 'Could not link your account.'));
          return;
        }
        onSuccess(res.session);
      } else {
        const res = await loginAccountWithPassword({
          username: profile.username,
          password,
          serverUrl,
        });
        if (!res.ok || !res.session) {
          setError(res.error || t('Contraseña incorrecta.', 'Incorrect password.'));
          return;
        }
        onSuccess(res.session, res.restoredBackup);
      }
    } finally {
      setBusy(false);
    }
  };

  return (
    <div
      className="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
      role="dialog"
      aria-modal="true"
      aria-label={t('Protege tu cuenta con contraseña', 'Protect your account with a password')}
    >
      <div className="w-full max-w-md rounded-3xl overflow-hidden soft-card border luxury-accent-border shadow-2xl">
        <div className="px-5 pt-5 pb-3.5 border-b border-zinc-200/80 bg-amber-500/10 flex items-start gap-3">
          <div className="w-10 h-10 rounded-2xl bg-amber-500/20 text-amber-500 flex items-center justify-center shrink-0 mt-0.5">
            {mode === 'create' ? <ShieldCheck className="w-5 h-5" /> : <KeyRound className="w-5 h-5" />}
          </div>
          <div className="min-w-0">
            <div className="text-[11px] font-extrabold uppercase tracking-wider text-amber-500">
              {t('Seguridad de cuenta', 'Account security')}
            </div>
            <h2 className="text-base font-black text-zinc-900 leading-tight mt-0.5">
              {mode === 'create'
                ? t(`Pon una contraseña a @${profile.username}`, `Set a password for @${profile.username}`)
                : t(`Vincula tu cuenta @${profile.username}`, `Link your account @${profile.username}`)}
            </h2>
            <p className="text-[11.5px] text-zinc-500 mt-1 leading-snug">
              {mode === 'create'
                ? t(
                    'Tu perfil actual y todas tus listas se vincularán a este usuario de forma privada y cifrada. Así podrás iniciar sesión en cualquier móvil sin depender de archivos .json.',
                    'Your current profile and all your lists will be linked privately and encrypted to this account, so you can sign in on any phone without relying on .json files.'
                  )
                : t(
                    'Este usuario ya está protegido en el servidor. Introduce su contraseña para vincular este dispositivo.',
                    'This username is already protected on the server. Enter its password to link this device.'
                  )}
            </p>
          </div>
        </div>

        <form onSubmit={handleSubmit} className="p-5 space-y-3.5">
          <div className="px-3 py-2 rounded-2xl bg-zinc-100 border border-zinc-200/80 flex items-center justify-between">
            <span className="text-[11px] font-bold text-zinc-500">{t('Usuario', 'Username')}</span>
            <span className="text-xs font-black text-zinc-900">@{profile.username}</span>
          </div>

          <div className="space-y-1">
            <label
              htmlFor="claim-account-password"
              className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-700"
            >
              {t('Contraseña', 'Password')}
            </label>
            <div className="relative">
              <input
                id="claim-account-password"
                type={showPass ? 'text' : 'password'}
                autoComplete={mode === 'create' ? 'new-password' : 'current-password'}
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder={t('Mínimo 6 caracteres', 'At least 6 characters')}
                className="w-full pl-3.5 pr-10 py-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-sm text-zinc-900 placeholder:text-zinc-500 focus:outline-none focus:border-[var(--team-accent)]"
                required
              />
              <button
                type="button"
                onClick={() => setShowPass((v) => !v)}
                aria-label={t('Mostrar u ocultar contraseña', 'Show or hide password')}
                className="absolute right-2.5 top-1/2 -translate-y-1/2 p-1 text-zinc-500"
              >
                {showPass ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
              </button>
            </div>
          </div>

          {mode === 'create' && (
            <div className="space-y-1">
              <label
                htmlFor="claim-account-password-confirm"
                className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-700"
              >
                {t('Confirmar contraseña', 'Confirm password')}
              </label>
              <input
                id="claim-account-password-confirm"
                type={showPass ? 'text' : 'password'}
                autoComplete="new-password"
                value={confirmPassword}
                onChange={(e) => setConfirmPassword(e.target.value)}
                placeholder={t('Repite la contraseña', 'Repeat password')}
                className="w-full px-3.5 py-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 text-sm text-zinc-900 placeholder:text-zinc-500 focus:outline-none focus:border-[var(--team-accent)]"
                required
              />
            </div>
          )}

          {error && (
            <div className="p-2.5 rounded-2xl bg-rose-500/15 border border-rose-500/40 text-xs text-rose-500 font-semibold">
              {error}
            </div>
          )}

          <button
            type="submit"
            disabled={busy}
            className="w-full py-3 rounded-2xl team-btn font-extrabold text-sm flex items-center justify-center gap-2 disabled:opacity-60"
          >
            <Lock className="w-4 h-4" />
            {busy
              ? t('Cifrando y vinculando...', 'Encrypting and linking...')
              : mode === 'create'
                ? t('Proteger y vincular mi cuenta', 'Protect & link my account')
                : t('Iniciar sesión y vincular móvil', 'Sign in & link phone')}
          </button>

          <div className="flex items-center justify-between pt-1">
            <button
              type="button"
              onClick={() => {
                setMode((m) => (m === 'create' ? 'link_existing' : 'create'));
                setError(null);
              }}
              className="text-[11px] font-bold team-text"
            >
              {mode === 'create'
                ? t('Ya puse contraseña en otro móvil', 'I already set a password on another phone')
                : t('Crear contraseña nueva', 'Create a new password')}
            </button>
            <button
              type="button"
              onClick={onDismissForNow}
              className="text-[11px] font-semibold text-zinc-500"
            >
              {t('Ahora no', 'Not now')}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

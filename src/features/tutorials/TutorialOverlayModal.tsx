import React, { useState } from 'react';
import {
  X,
  Home,
  LayoutGrid,
  Layers,
  Sparkles,
  ArrowLeftRight,
  Bug,
  Calendar,
  Trophy,
  Gauge,
  User,
  Plus,
  ChevronRight,
  ChevronLeft,
} from 'lucide-react';
import { useI18n, type I18nHookValue } from '../../i18n/useI18n';
import { getSpeciesFormTagSpriteUrl } from '../../data/pokemonForms';
import type { ActiveTutorialResolution } from './tutorialEngine';
import {
  getLocalizedSectionTutorial,
  getLocalizedTutorialStep,
  type TutorialDemoKind,
  type TutorialIconId,
} from './tutorialCatalog';

interface TutorialOverlayModalProps {
  active: ActiveTutorialResolution | null;
  onComplete: () => void;
  onOpenProfile?: () => void;
}

function renderTutorialIcon(icon: TutorialIconId): React.ReactNode {
  const cls = 'w-5 h-5';
  switch (icon) {
    case 'home': return <Home className={cls} />;
    case 'pokedex': return <LayoutGrid className={cls} />;
    case 'forms': return <Layers className={cls} />;
    case 'shundos': return <Sparkles className={cls} />;
    case 'trades': return <ArrowLeftRight className={cls} />;
    case 'vivillon': return <Bug className={cls} />;
    case 'events': return <Calendar className={cls} />;
    case 'xxl': return <Trophy className={cls} />;
    case 'scanner': return <Gauge className={cls} />;
    case 'competition': return <Trophy className={cls} />;
    case 'profile': return <User className={cls} />;
  }
}

function renderGenericDemo(
  demoKind: TutorialDemoKind | undefined,
  i18n: Pick<I18nHookValue, 'lang' | 'isEn' | 't' | 'strings'>
): React.ReactNode {
  if (!demoKind) return null;
  const { lang, isEn, t, strings } = i18n;

  if (demoKind === 'pokedex-raichu-alola') {
    return (
      <div className="p-3 rounded-2xl bg-zinc-100 border border-zinc-200/80 flex items-center gap-3">
        <div className="w-24 rounded-xl overflow-hidden border border-sky-400/50 bg-white shrink-0">
          <div className="px-1.5 py-0.5 text-[9px] font-mono font-bold bg-sky-500/20 text-zinc-900">
            {t('N.° 0026', '#0026')}
          </div>
          <div className="p-1.5 flex flex-col items-center">
            <img
              src={getSpeciesFormTagSpriteUrl(26, 'alola', false)}
              alt={t('Raichu de Alola', 'Alolan Raichu')}
              className="w-14 h-14 object-contain"
            />
            <span className="text-[10px] font-bold text-zinc-900">
              {lang === 'ja' ? 'ライチュウ' : 'Raichu'}
            </span>
            <span className="mt-1 px-2 py-0.5 rounded-full team-pill-active text-[8.5px] font-mono font-bold flex items-center gap-0.5">
              <Plus className="w-2.5 h-2.5" />
              {lang === 'ja' ? '//アローラ' : '//alola'}
            </span>
          </div>
        </div>
        <div className="text-[11px] text-zinc-600 leading-snug">
          {lang === 'ja' ? (
            <>
              表示例：スプライトをタップして所持済みにするか、<strong className="text-zinc-900">+ すがた / //アローラ</strong>のタグからリージョンフォームや性別を設定できます。
            </>
          ) : isEn ? (
            <>
              Visual example: tap the sprite to mark it caught or tap the{' '}
              <strong className="text-zinc-900">+ Form / //alola</strong> pill to adjust regional
              forms and gender.
            </>
          ) : (
            <>
              Ejemplo visual: toca el sprite para marcarlo obtenido o pulsa la pastilla{' '}
              <strong className="text-zinc-900">+ Forma / //alola</strong> para ajustar formas
              regionales y género.
            </>
          )}
        </div>
      </div>
    );
  }

  if (demoKind === 'profile-vivillon-tip') {
    return (
      <div className="p-3 rounded-2xl bg-emerald-500/12 border border-emerald-500/30 text-[11px] text-zinc-700 leading-snug">
        {strings.tutorials.openProfileTip}
      </div>
    );
  }

  if (demoKind === 'xxl-top5-demo') {
    return (
      <div className="p-2.5 rounded-2xl bg-amber-500/15 border border-amber-500/35 flex items-center justify-between text-[11px] font-bold text-amber-500">
        <span>
          {t('1092 pts · ★ ¡Entra en tu Top 5! (#2)', '1092 pts · ★ Enters your Top 5! (#2)')}
        </span>
        <span className="font-mono text-[10px] px-2 py-0.5 rounded-full bg-amber-500/20">
          XXL 1092
        </span>
      </div>
    );
  }

  if (demoKind === 'events-ticket-demo') {
    return (
      <div className="p-2.5 rounded-2xl bg-violet-500/12 border border-violet-500/30 flex items-center justify-between text-[11px]">
        <span className="font-bold text-violet-400">
          {t('Gratis vs. Con entrada', 'Free vs. Ticketed')}
        </span>
        <span className="px-2 py-0.5 rounded-full bg-amber-500/20 text-amber-400 text-[10px] font-extrabold">
          ★ {strings.events.tagShundoTarget}
        </span>
      </div>
    );
  }

  if (demoKind === 'friends-rooms-demo') {
    return (
      <div className="p-2.5 rounded-2xl bg-zinc-100 border border-zinc-200/80 flex items-center gap-1.5 text-[10.5px] font-bold">
        <span className="px-2.5 py-1 rounded-full team-btn">{t('Mi lista', 'My list')}</span>
        <span className="px-2.5 py-1 rounded-full bg-emerald-500/15 text-emerald-500">
          {t('● Amigo directo', '● Direct friend')}
        </span>
        <span className="px-2.5 py-1 rounded-full bg-zinc-200 text-zinc-700 ml-auto">
          {t('Amigos ▾', 'Friends ▾')}
        </span>
      </div>
    );
  }

  return null;
}

export const TutorialOverlayModal: React.FC<TutorialOverlayModalProps> = ({
  active,
  onComplete,
  onOpenProfile,
}) => {
  const i18n = useI18n();
  const { lang, t, strings } = i18n;
  const [stepIdx, setStepIdx] = useState(0);
  const [confirmingClose, setConfirmingClose] = useState(false);

  if (!active) return null;

  const localizedTutorial = getLocalizedSectionTutorial(active.tutorial, lang);
  const safeIdx = Math.min(stepIdx, active.steps.length - 1);
  const step = getLocalizedTutorialStep(active.steps[safeIdx], lang);
  const isLast = safeIdx >= active.steps.length - 1;

  const handleFinish = () => {
    setStepIdx(0);
    setConfirmingClose(false);
    onComplete();
  };

  return (
    <div
      className="fixed inset-0 z-50 bg-black/75 flex items-end sm:items-center justify-center p-3"
      role="dialog"
      aria-modal="true"
      aria-label={localizedTutorial.title}
    >
      <div className="w-full max-w-md rounded-3xl soft-card overflow-hidden p-4 space-y-3.5 border border-zinc-200/80">
        {confirmingClose ? (
          <div className="space-y-3 py-1">
            <h3 className="text-sm font-black text-zinc-900">
              {strings.tutorials.confirmCloseTitle}
            </h3>
            <p className="text-xs text-zinc-500 leading-relaxed">
              {strings.tutorials.confirmCloseBody}
            </p>
            <div className="flex items-center gap-2">
              <button
                type="button"
                onClick={() => setConfirmingClose(false)}
                className="flex-1 py-2.5 rounded-full bg-zinc-100 text-xs font-bold text-zinc-800"
              >
                {strings.tutorials.confirmCloseContinue}
              </button>
              <button
                type="button"
                onClick={handleFinish}
                className="flex-1 py-2.5 rounded-full team-btn text-xs font-extrabold"
              >
                {strings.tutorials.confirmCloseYes}
              </button>
            </div>
          </div>
        ) : (
          <>
            {/* Top Bar */}
            <div className="flex items-start justify-between gap-2">
              <div className="flex items-center gap-2.5 min-w-0">
                <div className="w-10 h-10 rounded-2xl team-btn flex items-center justify-center shrink-0">
                  {renderTutorialIcon(step.icon)}
                </div>
                <div className="min-w-0">
                  <div className="text-[10px] font-extrabold uppercase tracking-wider team-text">
                    {active.mode === 'delta'
                      ? `${strings.tutorials.deltaBadge} · v${localizedTutorial.version}`
                      : `${localizedTutorial.title} · ${t('Paso', 'Step')} ${safeIdx + 1}/${active.steps.length}`}
                  </div>
                  <h3 className="text-sm font-black text-zinc-900 leading-tight mt-0.5">
                    {step.title}
                  </h3>
                </div>
              </div>

              <button
                type="button"
                onClick={() => setConfirmingClose(true)}
                aria-label={t('Cerrar tutorial', 'Close tutorial')}
                className="w-8 h-8 rounded-full bg-zinc-200/80 text-zinc-700 flex items-center justify-center shrink-0"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            {/* Body */}
            <p className="text-xs text-zinc-600 leading-relaxed">{step.body}</p>

            {/* Generic Visual Demo */}
            {renderGenericDemo(step.demoKind, i18n)}

            {step.demoKind === 'profile-vivillon-tip' && onOpenProfile && (
              <button
                type="button"
                onClick={() => {
                  handleFinish();
                  onOpenProfile();
                }}
                className="w-full py-2 rounded-2xl bg-emerald-500/15 text-emerald-500 text-xs font-extrabold"
              >
                {t('Abrir mi Perfil ahora', 'Open my Profile now')}
              </button>
            )}

            {/* Footer Navigation */}
            <div className="flex items-center justify-between gap-2 pt-1">
              <div className="flex items-center gap-1">
                {active.steps.map((s, idx) => (
                  <span
                    key={s.id}
                    className={`h-1.5 rounded-full transition-all ${
                      idx === safeIdx ? 'w-5 team-btn' : 'w-1.5 bg-zinc-300'
                    }`}
                  />
                ))}
              </div>

              <div className="flex items-center gap-1.5">
                {safeIdx > 0 && (
                  <button
                    type="button"
                    onClick={() => setStepIdx((i) => Math.max(0, i - 1))}
                    className="px-3 py-2 rounded-full bg-zinc-100 text-xs font-bold text-zinc-700 flex items-center gap-0.5"
                  >
                    <ChevronLeft className="w-3.5 h-3.5" />
                    {strings.tutorials.prevStep}
                  </button>
                )}
                <button
                  type="button"
                  onClick={() => (isLast ? handleFinish() : setStepIdx((i) => i + 1))}
                  className="px-4 py-2 rounded-full team-btn text-xs font-extrabold flex items-center gap-1"
                >
                  {isLast ? strings.tutorials.finish : strings.tutorials.nextStep}
                  {!isLast && <ChevronRight className="w-3.5 h-3.5" />}
                </button>
              </div>
            </div>
          </>
        )}
      </div>
    </div>
  );
};

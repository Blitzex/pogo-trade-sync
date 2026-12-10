import React, { useState } from 'react';
import { BookOpen, ChevronDown, ChevronUp, RotateCcw } from 'lucide-react';
import { ES_STRINGS } from '../../i18n/es';
import { SECTION_TUTORIALS } from './tutorialCatalog';

interface TutorialsSettingsSectionProps {
  onResetTutorials: () => void;
}

export const TutorialsSettingsSection: React.FC<TutorialsSettingsSectionProps> = ({
  onResetTutorials,
}) => {
  const [openId, setOpenId] = useState<string | null>(null);

  return (
    <div className="p-3.5 rounded-2xl bg-zinc-100/80 border border-zinc-200/70 space-y-2.5">
      <div className="flex items-center justify-between gap-2">
        <div className="flex items-center gap-2 min-w-0">
          <BookOpen className="w-4 h-4 team-text shrink-0" />
          <div className="min-w-0">
            <div className="text-xs font-extrabold text-zinc-900">
              {ES_STRINGS.tutorials.sectionTitle}
            </div>
            <div className="text-[10.5px] text-zinc-500">
              {ES_STRINGS.tutorials.settingsSubtitle}
            </div>
          </div>
        </div>
        <button
          type="button"
          onClick={onResetTutorials}
          className="px-2.5 py-1.5 rounded-full bg-white border border-zinc-200 text-[10.5px] font-bold text-zinc-700 flex items-center gap-1 shrink-0"
        >
          <RotateCcw className="w-3 h-3 shrink-0" />
          Reiniciar
        </button>
      </div>

      <div className="space-y-1.5">
        {SECTION_TUTORIALS.map((tut) => {
          const isOpen = openId === tut.sectionId;
          return (
            <div
              key={tut.sectionId}
              className="rounded-xl bg-white/75 border border-zinc-200/70 overflow-hidden"
            >
              <button
                type="button"
                onClick={() => setOpenId(isOpen ? null : tut.sectionId)}
                className="w-full px-3 py-2 flex items-center justify-between gap-2 text-left"
              >
                <span className="text-xs font-bold text-zinc-900 truncate">{tut.title}</span>
                <div className="flex items-center gap-1.5 shrink-0">
                  <span className="text-[10px] font-mono text-zinc-400">v{tut.version}</span>
                  {isOpen ? (
                    <ChevronUp className="w-3.5 h-3.5 text-zinc-500" />
                  ) : (
                    <ChevronDown className="w-3.5 h-3.5 text-zinc-500" />
                  )}
                </div>
              </button>
              {isOpen && (
                <div className="px-3 pb-2.5 pt-1 space-y-2 border-t border-zinc-200/60">
                  {tut.steps.map((s) => (
                    <div key={s.id} className="space-y-0.5">
                      <div className="text-[11px] font-extrabold text-zinc-900">{s.title}</div>
                      <p className="text-[11px] text-zinc-600 leading-snug">{s.body}</p>
                    </div>
                  ))}
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
};

import React, { useState } from 'react';
import { BookOpen, ChevronDown, ChevronUp, RotateCcw } from 'lucide-react';
import { useI18n } from '../../i18n/useI18n';
import {
  SECTION_TUTORIALS,
  getLocalizedSectionTutorial,
  getLocalizedTutorialGroups,
  type TutorialMenuGroupId,
} from './tutorialCatalog';
import { filterTutorialStepsForPlatform } from './tutorialEngine';

interface TutorialsSettingsSectionProps {
  onResetTutorials: () => void;
}

export const TutorialsSettingsSection: React.FC<TutorialsSettingsSectionProps> = ({
  onResetTutorials,
}) => {
  const { lang, t, strings } = useI18n();
  const [openGroupId, setOpenGroupId] = useState<TutorialMenuGroupId | null>(null);
  const [openSectionId, setOpenSectionId] = useState<string | null>(null);
  const groups = getLocalizedTutorialGroups(lang);

  return (
    <div className="p-3.5 rounded-2xl bg-slate-950/70 border border-slate-800 space-y-2.5">
      <div className="flex items-center justify-between gap-2">
        <div className="flex items-center gap-2 min-w-0">
          <BookOpen className="w-4 h-4 team-text shrink-0" />
          <div className="min-w-0">
            <div className="text-xs font-extrabold text-zinc-900">
              {strings.tutorials.sectionTitle}
            </div>
            <div className="text-[10.5px] text-zinc-500">
              {strings.tutorials.settingsSubtitle}
            </div>
          </div>
        </div>
        <button
          type="button"
          onClick={onResetTutorials}
          className="px-2.5 py-1.5 rounded-full bg-zinc-200 border border-zinc-300 text-[10.5px] font-bold text-zinc-900 flex items-center gap-1 shrink-0"
        >
          <RotateCcw className="w-3 h-3 shrink-0" />
          {t('Reiniciar', 'Reset')}
        </button>
      </div>

      {/* Grouped by Parent Menu so the view never gets cluttered */}
      <div className="space-y-1.5">
        {groups.map((group) => {
          const items = SECTION_TUTORIALS.filter((tut) => tut.menuGroup === group.id).map((tut) =>
            getLocalizedSectionTutorial(tut, lang)
          );
          if (items.length === 0) return null;
          const isGroupOpen = openGroupId === group.id;

          return (
            <div
              key={group.id}
              className="rounded-xl bg-white border border-zinc-200 overflow-hidden"
            >
              <button
                type="button"
                onClick={() => {
                  setOpenGroupId(isGroupOpen ? null : group.id);
                  setOpenSectionId(null);
                }}
                className="w-full px-3 py-2.5 flex items-center justify-between gap-2 text-left"
              >
                <div className="min-w-0">
                  <div className="text-xs font-extrabold text-zinc-900 truncate">
                    {group.title}
                  </div>
                  <div className="text-[10px] text-zinc-500 truncate">{group.subtitle}</div>
                </div>
                <div className="flex items-center gap-1.5 shrink-0">
                  <span className="px-2 py-0.5 rounded-full bg-zinc-200 text-zinc-900 text-[10px] font-bold">
                    {items.length}
                  </span>
                  {isGroupOpen ? (
                    <ChevronUp className="w-4 h-4 text-zinc-500" />
                  ) : (
                    <ChevronDown className="w-4 h-4 text-zinc-500" />
                  )}
                </div>
              </button>

              {isGroupOpen && (
                <div className="px-2.5 pb-2.5 pt-1 space-y-1.5 border-t border-zinc-200 bg-zinc-50">
                  {items.map((tut) => {
                    const isOpen = openSectionId === tut.sectionId;
                    return (
                      <div
                        key={tut.sectionId}
                        className="rounded-xl bg-white border border-zinc-200 overflow-hidden"
                      >
                        <button
                          type="button"
                          onClick={() => setOpenSectionId(isOpen ? null : tut.sectionId)}
                          className="w-full px-2.5 py-2 flex items-center justify-between gap-2 text-left"
                        >
                          <span className="text-[11.5px] font-bold text-zinc-900 truncate">
                            {tut.title}
                          </span>
                          <div className="flex items-center gap-1.5 shrink-0">
                            <span className="text-[10px] font-mono text-zinc-500">
                              v{tut.version}
                            </span>
                            {isOpen ? (
                              <ChevronUp className="w-3.5 h-3.5 text-zinc-500" />
                            ) : (
                              <ChevronDown className="w-3.5 h-3.5 text-zinc-500" />
                            )}
                          </div>
                        </button>
                        {isOpen && (
                          <div className="px-2.5 pb-2.5 pt-1.5 space-y-2 border-t border-zinc-200">
                            {filterTutorialStepsForPlatform(tut.steps).map((s) => (
                              <div key={s.id} className="space-y-0.5">
                                <div className="text-[11px] font-extrabold text-zinc-900">
                                  {s.title}
                                </div>
                                <p className="text-[11px] text-zinc-600 leading-snug">{s.body}</p>
                              </div>
                            ))}
                          </div>
                        )}
                      </div>
                    );
                  })}
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
};

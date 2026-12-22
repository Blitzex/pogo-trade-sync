import { compareVersionNames, isIOSPlatform } from '../../services/updaterService';
import type { TutorialCompletionRecord } from '../../types/appTypes';
import {
  TUTORIAL_BY_SECTION,
  type SectionTutorialDef,
  type TutorialStepDef,
} from './tutorialCatalog';

export interface ActiveTutorialResolution {
  mode: 'full' | 'delta';
  tutorial: SectionTutorialDef;
  steps: TutorialStepDef[];
}

export function getActiveTutorialPlatform(): 'android' | 'ios' {
  return isIOSPlatform() ? 'ios' : 'android';
}

export function filterTutorialStepsForPlatform(
  steps: readonly TutorialStepDef[],
  platform: 'android' | 'ios' = getActiveTutorialPlatform()
): TutorialStepDef[] {
  return steps.filter((step) => !step.platform || step.platform === 'all' || step.platform === platform);
}

/**
 * Resolves what (if anything) should be shown when entering `sectionId`:
 * - Filters steps strictly for the active platform ('ios' vs 'android') so iPhone receives
 *   iOS-specific tutorials without touching Android.
 * - First visit (no completion record): full contextual tutorial for that section.
 * - Already completed an older version and new/moved steps exist (`sinceVersion` newer or unseen `id`):
 *   mini delta notice showing ONLY the new/changed steps.
 * - Already up-to-date: returns null.
 */
export function resolveTutorialForSection(
  sectionId: string,
  progressMap: Record<string, TutorialCompletionRecord> | undefined,
  platform: 'android' | 'ios' = getActiveTutorialPlatform()
): ActiveTutorialResolution | null {
  const tutorial = TUTORIAL_BY_SECTION.get(sectionId);
  if (!tutorial) return null;

  const platformSteps = filterTutorialStepsForPlatform(tutorial.steps, platform);
  if (platformSteps.length === 0) return null;

  const record = progressMap?.[sectionId];
  if (!record) {
    return {
      mode: 'full',
      tutorial,
      steps: platformSteps,
    };
  }

  if (compareVersionNames(tutorial.version, record.completedVersion) <= 0) {
    return null;
  }

  const seenSet = new Set(record.seenStepIds ?? []);
  const deltaSteps = platformSteps.filter(
    (step) =>
      !seenSet.has(step.id) || compareVersionNames(step.sinceVersion, record.completedVersion) > 0
  );

  if (deltaSteps.length === 0) return null;

  return {
    mode: 'delta',
    tutorial,
    steps: deltaSteps,
  };
}

export function markTutorialCompleted(
  progressMap: Record<string, TutorialCompletionRecord> | undefined,
  tutorial: SectionTutorialDef,
  platform: 'android' | 'ios' = getActiveTutorialPlatform()
): Record<string, TutorialCompletionRecord> {
  const platformSteps = filterTutorialStepsForPlatform(tutorial.steps, platform);
  return {
    ...(progressMap ?? {}),
    [tutorial.sectionId]: {
      completedVersion: tutorial.version,
      seenStepIds: platformSteps.map((s) => s.id),
      updatedAt: Date.now(),
    },
  };
}

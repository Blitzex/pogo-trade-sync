import React from 'react';
import { X } from 'lucide-react';
import { useI18n } from '../i18n/useI18n';

export interface ModalSheetProps {
  title: React.ReactNode;
  subtitle?: React.ReactNode;
  leadingVisual?: React.ReactNode;
  onClose: () => void;
  maxWidthClass?: string;
  children: React.ReactNode;
}

/**
 * Shared responsive modal sheet (mobile bottom-sheet / desktop centered dialog)
 * with backdrop dismissal, safe vertical scrolling, and unified header chrome.
 */
export const ModalSheet: React.FC<ModalSheetProps> = ({
  title,
  subtitle,
  leadingVisual,
  onClose,
  maxWidthClass = 'max-w-lg',
  children,
}) => {
  const { t } = useI18n();

  return (
    <div
      className="fixed inset-0 z-50 bg-black/65 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
      onClick={onClose}
    >
      <div
        onClick={(e) => e.stopPropagation()}
        className={`w-full ${maxWidthClass} max-h-[82vh] overflow-y-auto bg-white border luxury-accent-border rounded-3xl p-4 sm:p-5 space-y-3 shadow-2xl`}
      >
        <div className="flex items-center justify-between gap-2">
          <div className="flex items-center gap-2.5 min-w-0">
            {leadingVisual}
            <div className="min-w-0">
              <div className="text-sm font-extrabold text-zinc-900 truncate">{title}</div>
              {subtitle && <div className="text-[11px] text-zinc-500 truncate">{subtitle}</div>}
            </div>
          </div>
          <button
            type="button"
            aria-label={t('Cerrar', 'Close', '閉じる')}
            onClick={onClose}
            className="p-2 rounded-full bg-zinc-100 text-zinc-600 hover:bg-zinc-200 transition shrink-0"
          >
            <X className="w-4 h-4" />
          </button>
        </div>
        {children}
      </div>
    </div>
  );
};

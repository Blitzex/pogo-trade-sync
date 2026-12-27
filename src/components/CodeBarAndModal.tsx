import React, { useEffect, useMemo, useState } from 'react';
import { Copy, Check, Share2, ClipboardPaste, Code2, X, ArrowLeftRight, AlertTriangle } from 'lucide-react';
import { copyTextToClipboard, shareTextNative } from '../services/storageService';
import { invertPogoSearch, parsePogoFilter, type FilterConfig } from '../engine/pogoFilterEngine';
import { detectUnknownTokensFromParsed, type UnknownCodeItem } from '../engine/unknownTokenEngine';
import { useI18n } from '../i18n/useI18n';

interface CodeBarAndModalProps {
  code: string;
  pokemonCount: number;
  readOnly: boolean;
  ownerName: string;
  categoryLabel: string;
  openImportTrigger?: number;
  onImportCode: (
    nextConfig: FilterConfig,
    warnings: string[],
    unknownItems: UnknownCodeItem[]
  ) => void;
  onToast: (msg: string) => void;
}

export const CodeBarAndModal: React.FC<CodeBarAndModalProps> = ({
  code,
  pokemonCount,
  readOnly,
  ownerName,
  categoryLabel,
  openImportTrigger,
  onImportCode,
  onToast,
}) => {
  const { lang, isEn, t } = useI18n();
  const [copied, setCopied] = useState(false);
  const [invertedView, setInvertedView] = useState(false);
  const [showCodeModal, setShowCodeModal] = useState(false);
  const [showImportModal, setShowImportModal] = useState(false);
  const [importDraft, setImportDraft] = useState('');

  const effectiveCode = useMemo(
    () => (invertedView ? invertPogoSearch(code) : code),
    [code, invertedView]
  );

  useEffect(() => {
    if (openImportTrigger && openImportTrigger > 0 && !readOnly) {
      setShowImportModal(true);
    }
  }, [openImportTrigger, readOnly]);

  const draftPreview = useMemo(() => {
    if (!importDraft.trim()) return null;
    const parsed = parsePogoFilter(importDraft);
    const unknownItems = detectUnknownTokensFromParsed(parsed);
    return {
      dexCount: parsed.config.dexEntries.length,
      vivillonCount: Object.keys(parsed.config.excludedVivillon).length,
      tagsCount: parsed.config.customTags.length,
      unknownCount: unknownItems.length,
    };
  }, [importDraft]);

  const handleCopy = async () => {
    const ok = await copyTextToClipboard(effectiveCode);
    if (ok) {
      setCopied(true);
      onToast(
        invertedView
          ? t(
              `Cadena invertida de ${ownerName} copiada`,
              `${ownerName}'s inverted search string copied`
            )
          : t(`Código de ${ownerName} copiado`, `${ownerName}'s code copied`)
      );
      setTimeout(() => setCopied(false), 1600);
    } else {
      onToast(
        t(
          'No se pudo copiar; ábrelo tocando el código',
          'Could not copy; tap the code bar to open it'
        )
      );
    }
  };

  const handleShare = async () => {
    await shareTextNative(
      t(
        `Filtro Pokémon GO - ${ownerName} (${categoryLabel}${invertedView ? ' · Invertido' : ''})`,
        `Pokémon GO Filter - ${ownerName} (${categoryLabel}${invertedView ? ' · Inverted' : ''})`
      ),
      effectiveCode
    );
    onToast(t('Código listo para compartir', 'Code ready to share'));
  };

  const handleImportSubmit = () => {
    if (!importDraft.trim()) return;
    const parsed = parsePogoFilter(importDraft);
    const unknownItems = detectUnknownTokensFromParsed(parsed);
    onImportCode(
      parsed.config,
      parsed.warnings.map((w) => w.message),
      unknownItems
    );
    setImportDraft('');
    setShowImportModal(false);
  };

  return (
    <>
      {/* Stacked cleanly inside the single unified bottom container -> ZERO overlap on any phone */}
      <div className="w-full max-w-2xl mx-auto px-3 space-y-1.5">
        <div className="flex items-center gap-1.5 p-1.5 rounded-full bg-white/95 backdrop-blur-md border border-zinc-200/90 shadow-md">
          <button
            type="button"
            onClick={() => setShowCodeModal(true)}
            className="flex-1 min-w-0 text-left px-3 py-1 rounded-full hover:bg-zinc-100 transition"
          >
            <div className="text-[11px] font-bold text-zinc-800 flex items-center gap-1.5 truncate">
              <Code2 className="w-3.5 h-3.5 team-text shrink-0" />
              <span className="truncate">
                {t(
                  `Código Pokémon GO (${pokemonCount} Pokémon)`,
                  `Pokémon GO Code (${pokemonCount} Pokémon)`
                )}
              </span>
            </div>
            <div className="text-[10px] font-mono text-zinc-500 truncate">
              {code || t('Vacío', 'Empty')}
            </div>
          </button>

          {!readOnly && (
            <button
              type="button"
              onClick={() => setShowImportModal(true)}
              title={t(
                'Pegar tu código personalizado de Pokémon GO',
                'Paste your custom Pokémon GO search string'
              )}
              className="px-3 py-2 rounded-full bg-zinc-100 hover:bg-zinc-200 text-zinc-800 font-semibold text-xs flex items-center gap-1 shrink-0 transition"
            >
              <ClipboardPaste className="w-3.5 h-3.5" />
              {t('Pegar', 'Paste')}
            </button>
          )}

          <button
            type="button"
            onClick={handleCopy}
            className="px-3.5 py-2 rounded-full team-btn font-bold text-xs flex items-center gap-1 shrink-0 transition"
          >
            {copied ? <Check className="w-3.5 h-3.5" /> : <Copy className="w-3.5 h-3.5" />}
            {copied ? t('Copiado', 'Copied') : t('Copiar', 'Copy')}
          </button>
        </div>
      </div>

      {/* Full Code Viewer Modal */}
      {showCodeModal && (
        <div
          className="fixed inset-0 z-50 bg-zinc-950/45 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
          onClick={() => setShowCodeModal(false)}
        >
          <div
            className="w-full max-w-lg bg-white border border-zinc-200 rounded-3xl p-5 space-y-3 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between">
              <div>
                <h3 className="text-sm font-bold text-zinc-900">
                  {ownerName} · {categoryLabel}
                </h3>
                <p className="text-xs text-zinc-500">
                  {pokemonCount} Pokémon · {code.length} {t('caracteres', 'characters')}
                </p>
              </div>
              <button
                type="button"
                aria-label={t('Cerrar', 'Close')}
                onClick={() => setShowCodeModal(false)}
                className="p-2 rounded-full bg-zinc-100 text-zinc-600"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <textarea
              readOnly
              rows={7}
              value={effectiveCode}
              className="w-full p-3 rounded-2xl bg-zinc-50 border border-zinc-200 text-xs font-mono text-zinc-800 select-all"
            />

            <div className="flex flex-wrap gap-2">
              <button
                type="button"
                onClick={handleCopy}
                className="flex-1 py-2.5 rounded-full team-btn font-bold text-xs flex items-center justify-center gap-1.5"
              >
                <Copy className="w-4 h-4" />
                {invertedView
                  ? t('Copiar invertido', 'Copy inverted')
                  : t('Copiar código', 'Copy code')}
              </button>
              <button
                type="button"
                onClick={() => setInvertedView((v) => !v)}
                className={`px-3.5 py-2.5 rounded-full font-semibold text-xs flex items-center gap-1.5 border transition ${
                  invertedView
                    ? 'team-pill-active'
                    : 'bg-zinc-100 border-transparent text-zinc-800'
                }`}
              >
                <ArrowLeftRight className="w-4 h-4" />
                {invertedView ? t('Normal', 'Normal') : t('Invertir', 'Invert')}
              </button>
              <button
                type="button"
                onClick={handleShare}
                className="px-3.5 py-2.5 rounded-full bg-zinc-100 text-zinc-800 font-semibold text-xs flex items-center gap-1.5"
              >
                <Share2 className="w-4 h-4" />
                {t('Compartir', 'Share')}
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Import Modal */}
      {showImportModal && !readOnly && (
        <div
          className="fixed inset-0 z-50 bg-zinc-950/45 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
          onClick={() => setShowImportModal(false)}
        >
          <div
            className="w-full max-w-lg bg-white border border-zinc-200 rounded-3xl p-5 space-y-3 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between">
              <div>
                <h3 className="text-sm font-bold text-zinc-900">
                  {t('Pegar código de Pokémon GO', 'Paste Pokémon GO code')}
                </h3>
                <p className="text-xs text-zinc-500">
                  {t(
                    'Conserva notas //región, etiquetas y Vivillon.',
                    'Preserves //region notes, tags, and Vivillon.'
                  )}
                </p>
              </div>
              <button
                type="button"
                aria-label={t('Cerrar', 'Close')}
                onClick={() => setShowImportModal(false)}
                className="p-2 rounded-full bg-zinc-100 text-zinc-600"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <textarea
              rows={6}
              value={importDraft}
              onChange={(e) => setImportDraft(e.target.value)}
              placeholder={t(
                '026,060,083,//kanto,...&!legendario&!variocolor...',
                '026,060,083,//kanto,...&!legendary&!shiny...'
              )}
              className="w-full p-3 rounded-2xl bg-zinc-50 border border-zinc-200 text-xs font-mono text-zinc-900 focus:outline-none focus:border-zinc-400"
            />

            {draftPreview && (
              <div className="space-y-1.5">
                <div className="px-3 py-2 rounded-2xl bg-zinc-100 text-[11px] text-zinc-700">
                  {lang === 'ja' ? (
                    <>
                      <strong>{draftPreview.dexCount}匹のポケモン</strong>を検出 · ビビヨン{' '}
                      {draftPreview.vivillonCount} · タグ {draftPreview.tagsCount}
                    </>
                  ) : isEn ? (
                    <>
                      Detected <strong>{draftPreview.dexCount} Pokémon</strong> ·{' '}
                      {draftPreview.vivillonCount} Vivillon · {draftPreview.tagsCount} tags
                    </>
                  ) : (
                    <>
                      Detectados <strong>{draftPreview.dexCount} Pokémon</strong> ·{' '}
                      {draftPreview.vivillonCount} Vivillon · {draftPreview.tagsCount} etiquetas
                    </>
                  )}
                </div>
                {draftPreview.unknownCount > 0 && (
                  <div className="px-3 py-2 rounded-2xl bg-amber-500/15 border border-amber-500/35 text-[11px] text-amber-700 flex items-center gap-2">
                    <AlertTriangle className="w-3.5 h-3.5 text-amber-500 shrink-0" />
                    <span>
                      {lang === 'ja' ? (
                        <>
                          <strong>未認識の項目が{draftPreview.unknownCount}件あります。</strong>{' '}
                          保存時にそれぞれの処理方法を選択できます。
                        </>
                      ) : isEn ? (
                        <>
                          <strong>
                            {draftPreview.unknownCount} unrecognized item
                            {draftPreview.unknownCount === 1 ? '' : 's'}.
                          </strong>{' '}
                          You can choose what to do with each one when you tap save.
                        </>
                      ) : (
                        <>
                          <strong>
                            {draftPreview.unknownCount} elemento
                            {draftPreview.unknownCount === 1 ? '' : 's'} sin reconocer.
                          </strong>{' '}
                          Podrás elegir qué hacer con cada uno al pulsar guardar.
                        </>
                      )}
                    </span>
                  </div>
                )}
              </div>
            )}

            <button
              type="button"
              onClick={handleImportSubmit}
              className="w-full py-2.5 rounded-full team-btn font-bold text-xs"
            >
              {draftPreview && draftPreview.unknownCount > 0
                ? t(
                    `Revisar ${draftPreview.unknownCount} elemento${draftPreview.unknownCount === 1 ? '' : 's'} e importar`,
                    `Review ${draftPreview.unknownCount} item${draftPreview.unknownCount === 1 ? '' : 's'} & import`
                  )
                : t(`Guardar código en ${categoryLabel}`, `Save code to ${categoryLabel}`)}
            </button>
          </div>
        </div>
      )}
    </>
  );
};

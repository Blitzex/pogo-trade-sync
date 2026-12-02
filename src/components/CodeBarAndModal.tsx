import React, { useEffect, useMemo, useState } from 'react';
import { Copy, Check, Share2, ClipboardPaste, Code2, X, ShieldCheck, ArrowLeftRight, AlertTriangle } from 'lucide-react';
import { copyTextToClipboard, shareTextNative } from '../services/storageService';
import { invertPogoSearch, parsePogoFilter, type FilterConfig } from '../engine/pogoFilterEngine';
import { detectUnknownTokensFromParsed, type UnknownCodeItem } from '../engine/unknownTokenEngine';

interface CodeBarAndModalProps {
  code: string;
  pokemonCount: number;
  readOnly: boolean;
  ownerName: string;
  categoryLabel: string;
  protectedTagsCount: number;
  autoAppendProtected: boolean;
  openImportTrigger?: number;
  onToggleAutoAppendProtected: () => void;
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
  protectedTagsCount,
  autoAppendProtected,
  openImportTrigger,
  onToggleAutoAppendProtected,
  onImportCode,
  onToast,
}) => {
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
          ? `Cadena invertida de ${ownerName} copiada`
          : `Código de ${ownerName} copiado`
      );
      setTimeout(() => setCopied(false), 1600);
    } else {
      onToast('No se pudo copiar; ábrelo tocando el código');
    }
  };

  const handleShare = async () => {
    await shareTextNative(
      `Filtro Pokémon GO - ${ownerName} (${categoryLabel}${invertedView ? ' · Invertido' : ''})`,
      effectiveCode
    );
    onToast('Código listo para compartir');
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
        {readOnly && protectedTagsCount > 0 && (
          <label className="flex items-center justify-between gap-2 px-3 py-1.5 rounded-2xl bg-white/95 border border-zinc-200/80 text-[11px] text-zinc-700 cursor-pointer shadow-xs">
            <span className="flex items-center gap-1.5 truncate">
              <ShieldCheck className="w-3.5 h-3.5 team-text shrink-0" />
              Añadir mis {protectedTagsCount} etiquetas protegidas
            </span>
            <input
              type="checkbox"
              checked={autoAppendProtected}
              onChange={onToggleAutoAppendProtected}
              className="accent-zinc-900"
            />
          </label>
        )}

        <div className="flex items-center gap-1.5 p-1.5 rounded-full bg-white/95 backdrop-blur-md border border-zinc-200/90 shadow-md">
          <button
            type="button"
            onClick={() => setShowCodeModal(true)}
            className="flex-1 min-w-0 text-left px-3 py-1 rounded-full hover:bg-zinc-100 transition"
          >
            <div className="text-[11px] font-bold text-zinc-800 flex items-center gap-1.5 truncate">
              <Code2 className="w-3.5 h-3.5 team-text shrink-0" />
              <span className="truncate">Código Pokémon GO ({pokemonCount} Pokémon)</span>
            </div>
            <div className="text-[10px] font-mono text-zinc-500 truncate">
              {code || 'Vacío'}
            </div>
          </button>

          {!readOnly && (
            <button
              type="button"
              onClick={() => setShowImportModal(true)}
              title="Pegar tu código personalizado de Pokémon GO"
              className="px-3 py-2 rounded-full bg-zinc-100 hover:bg-zinc-200 text-zinc-800 font-semibold text-xs flex items-center gap-1 shrink-0 transition"
            >
              <ClipboardPaste className="w-3.5 h-3.5" />
              Pegar
            </button>
          )}

          <button
            type="button"
            onClick={handleCopy}
            className="px-3.5 py-2 rounded-full team-btn font-bold text-xs flex items-center gap-1 shrink-0 transition"
          >
            {copied ? <Check className="w-3.5 h-3.5" /> : <Copy className="w-3.5 h-3.5" />}
            {copied ? 'Copiado' : 'Copiar'}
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
                  {pokemonCount} Pokémon · {code.length} caracteres
                </p>
              </div>
              <button
                type="button"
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
                {invertedView ? 'Copiar invertido' : 'Copiar código'}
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
                {invertedView ? 'Normal' : 'Invertir'}
              </button>
              <button
                type="button"
                onClick={handleShare}
                className="px-3.5 py-2.5 rounded-full bg-zinc-100 text-zinc-800 font-semibold text-xs flex items-center gap-1.5"
              >
                <Share2 className="w-4 h-4" />
                Compartir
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
                <h3 className="text-sm font-bold text-zinc-900">Pegar código de Pokémon GO</h3>
                <p className="text-xs text-zinc-500">
                  Conserva notas //región, etiquetas y Vivillon.
                </p>
              </div>
              <button
                type="button"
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
              placeholder="026,060,083,//kanto,...&!legendario&!variocolor..."
              className="w-full p-3 rounded-2xl bg-zinc-50 border border-zinc-200 text-xs font-mono text-zinc-900 focus:outline-none focus:border-zinc-400"
            />

            {draftPreview && (
              <div className="space-y-1.5">
                <div className="px-3 py-2 rounded-2xl bg-zinc-100 text-[11px] text-zinc-700">
                  Detectados <strong>{draftPreview.dexCount} Pokémon</strong> ·{' '}
                  {draftPreview.vivillonCount} Vivillon · {draftPreview.tagsCount} etiquetas
                </div>
                {draftPreview.unknownCount > 0 && (
                  <div className="px-3 py-2 rounded-2xl bg-amber-500/15 border border-amber-500/35 text-[11px] text-amber-700 flex items-center gap-2">
                    <AlertTriangle className="w-3.5 h-3.5 text-amber-500 shrink-0" />
                    <span>
                      <strong>
                        {draftPreview.unknownCount} elemento{draftPreview.unknownCount === 1 ? '' : 's'} sin reconocer.
                      </strong>{' '}
                      Podrás elegir qué hacer con cada uno al pulsar guardar.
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
                ? `Revisar ${draftPreview.unknownCount} elemento${draftPreview.unknownCount === 1 ? '' : 's'} e importar`
                : `Guardar código en ${categoryLabel}`}
            </button>
          </div>
        </div>
      )}
    </>
  );
};

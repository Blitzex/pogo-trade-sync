import React, { useEffect, useMemo, useState } from 'react';
import { Copy, Check, Share2, ClipboardPaste, Code2, X, ShieldCheck } from 'lucide-react';
import { copyTextToClipboard, shareTextNative } from '../services/storageService';
import { parsePogoFilter, type FilterConfig } from '../engine/pogoFilterEngine';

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
  onImportCode: (nextConfig: FilterConfig, warnings: string[]) => void;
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
  const [showCodeModal, setShowCodeModal] = useState(false);
  const [showImportModal, setShowImportModal] = useState(false);
  const [importDraft, setImportDraft] = useState('');

  useEffect(() => {
    if (openImportTrigger && openImportTrigger > 0 && !readOnly) {
      setShowImportModal(true);
    }
  }, [openImportTrigger, readOnly]);

  const draftPreview = useMemo(() => {
    if (!importDraft.trim()) return null;
    const parsed = parsePogoFilter(importDraft);
    return {
      dexCount: parsed.config.dexEntries.length,
      vivillonCount: Object.keys(parsed.config.excludedVivillon).length,
      tagsCount: parsed.config.customTags.length,
    };
  }, [importDraft]);

  const handleCopy = async () => {
    const ok = await copyTextToClipboard(code);
    if (ok) {
      setCopied(true);
      onToast(`Código de ${ownerName} copiado`);
      setTimeout(() => setCopied(false), 1600);
    } else {
      onToast('No se pudo copiar; ábrelo tocando el código');
    }
  };

  const handleShare = async () => {
    await shareTextNative(`Filtro Pokémon GO - ${ownerName} (${categoryLabel})`, code);
    onToast('Código listo para compartir');
  };

  const handleImportSubmit = () => {
    if (!importDraft.trim()) return;
    const parsed = parsePogoFilter(importDraft);
    onImportCode(
      parsed.config,
      parsed.warnings.map((w) => w.message)
    );
    setImportDraft('');
    setShowImportModal(false);
  };

  return (
    <>
      {/* Minimal 1-row floating code bar above the bottom tab nav */}
      <div className="fixed bottom-[60px] inset-x-0 z-20 px-3 pb-1.5 pointer-events-none">
        <div className="max-w-3xl mx-auto space-y-1.5 pointer-events-auto">
          {readOnly && protectedTagsCount > 0 && (
            <label className="flex items-center justify-between gap-2 px-3 py-1.5 rounded-xl bg-slate-900/95 border border-slate-800 text-[11px] text-slate-300 cursor-pointer shadow-lg">
              <span className="flex items-center gap-1.5 truncate">
                <ShieldCheck className="w-3.5 h-3.5 text-cyan-400 shrink-0" />
                Incluir mis {protectedTagsCount} etiquetas protegidas
              </span>
              <input
                type="checkbox"
                checked={autoAppendProtected}
                onChange={onToggleAutoAppendProtected}
                className="accent-cyan-400"
              />
            </label>
          )}

          <div className="flex items-center gap-1.5 p-1.5 rounded-2xl bg-[#0d1428]/95 backdrop-blur-md border border-slate-800 shadow-xl">
            <button
              type="button"
              onClick={() => setShowCodeModal(true)}
              className="flex-1 min-w-0 text-left px-2.5 py-1.5 rounded-xl hover:bg-slate-800/50 transition"
            >
              <div className="text-[11px] font-semibold text-slate-200 flex items-center gap-1.5 truncate">
                <Code2 className="w-3.5 h-3.5 text-cyan-400 shrink-0" />
                <span className="truncate">Código Pokémon GO ({pokemonCount} Pokémon)</span>
              </div>
              <div className="text-[10px] font-mono text-slate-400 truncate">
                {code || 'Vacío'}
              </div>
            </button>

            {!readOnly && (
              <button
                type="button"
                onClick={() => setShowImportModal(true)}
                title="Pegar tu código personalizado de Pokémon GO"
                className="px-3 py-2 rounded-xl bg-slate-800/90 hover:bg-slate-700 text-slate-100 font-semibold text-xs flex items-center gap-1 shrink-0 transition"
              >
                <ClipboardPaste className="w-3.5 h-3.5" />
                Pegar
              </button>
            )}

            <button
              type="button"
              onClick={handleCopy}
              className="px-3.5 py-2 rounded-xl bg-cyan-500 hover:bg-cyan-400 text-slate-950 font-bold text-xs flex items-center gap-1 shrink-0 transition"
            >
              {copied ? <Check className="w-3.5 h-3.5" /> : <Copy className="w-3.5 h-3.5" />}
              {copied ? 'Copiado' : 'Copiar'}
            </button>
          </div>
        </div>
      </div>

      {/* Full Code Viewer Modal */}
      {showCodeModal && (
        <div
          className="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
          onClick={() => setShowCodeModal(false)}
        >
          <div
            className="w-full max-w-lg bg-slate-900 border border-slate-800 rounded-2xl p-4 space-y-3"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between">
              <div>
                <h3 className="text-sm font-bold">
                  {ownerName} · {categoryLabel}
                </h3>
                <p className="text-xs text-slate-400">
                  {pokemonCount} Pokémon · {code.length} caracteres
                </p>
              </div>
              <button
                type="button"
                onClick={() => setShowCodeModal(false)}
                className="p-1.5 rounded-lg bg-slate-800 text-slate-300"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <textarea
              readOnly
              rows={7}
              value={code}
              className="w-full p-3 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono text-slate-200 select-all"
            />

            <div className="flex gap-2">
              <button
                type="button"
                onClick={handleCopy}
                className="flex-1 py-2.5 rounded-xl bg-cyan-500 text-slate-950 font-bold text-xs flex items-center justify-center gap-1.5"
              >
                <Copy className="w-4 h-4" />
                Copiar código
              </button>
              <button
                type="button"
                onClick={handleShare}
                className="px-4 py-2.5 rounded-xl bg-slate-800 text-slate-100 font-semibold text-xs flex items-center gap-1.5"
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
          className="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
          onClick={() => setShowImportModal(false)}
        >
          <div
            className="w-full max-w-lg bg-slate-900 border border-slate-800 rounded-2xl p-4 space-y-3"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between">
              <div>
                <h3 className="text-sm font-bold">Pegar código de Pokémon GO</h3>
                <p className="text-xs text-slate-400">
                  Mantiene notas //región, etiquetas y Vivillon.
                </p>
              </div>
              <button
                type="button"
                onClick={() => setShowImportModal(false)}
                className="p-1.5 rounded-lg bg-slate-800 text-slate-300"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <textarea
              rows={6}
              value={importDraft}
              onChange={(e) => setImportDraft(e.target.value)}
              placeholder="026,060,083,//kanto,...&!legendario&!variocolor..."
              className="w-full p-3 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono focus:outline-none focus:border-cyan-400"
            />

            {draftPreview && (
              <div className="px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 text-[11px] text-slate-300">
                Detectados <strong>{draftPreview.dexCount} Pokémon</strong> ·{' '}
                {draftPreview.vivillonCount} Vivillon · {draftPreview.tagsCount} etiquetas
              </div>
            )}

            <button
              type="button"
              onClick={handleImportSubmit}
              className="w-full py-2.5 rounded-xl bg-cyan-500 text-slate-950 font-bold text-xs"
            >
              Guardar código en {categoryLabel}
            </button>
          </div>
        </div>
      )}
    </>
  );
};

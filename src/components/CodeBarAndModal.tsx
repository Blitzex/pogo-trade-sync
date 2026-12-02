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
      onToast(`Código de ${ownerName} (${categoryLabel}) copiado para Pokémon GO`);
      setTimeout(() => setCopied(false), 1800);
    } else {
      onToast('No se pudo copiar automáticamente; ábrelo en "Ver código"');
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
      <div className="fixed bottom-0 inset-x-0 z-30 bg-[#0d1428]/95 backdrop-blur-md border-t border-slate-800 px-3 pt-2.5 safe-bottom shadow-2xl">
        <div className="max-w-3xl mx-auto space-y-2">
          {readOnly && protectedTagsCount > 0 && (
            <label className="flex items-center justify-between gap-2 px-2.5 py-1.5 rounded-xl bg-indigo-500/10 border border-indigo-500/30 text-[11px] text-indigo-200 cursor-pointer">
              <span className="flex items-center gap-1.5">
                <ShieldCheck className="w-3.5 h-3.5 text-indigo-400" />
                Añadir mis {protectedTagsCount} etiquetas protegidas al copiar (!pvp, !alfredo...)
              </span>
              <input
                type="checkbox"
                checked={autoAppendProtected}
                onChange={onToggleAutoAppendProtected}
                className="accent-indigo-500"
              />
            </label>
          )}

          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={() => setShowCodeModal(true)}
              className="flex-1 min-w-0 text-left px-3 py-2 rounded-xl bg-slate-950 border border-slate-800 hover:border-slate-700 transition"
            >
              <div className="flex items-center justify-between text-[10px] text-slate-400">
                <span className="font-semibold text-cyan-300 flex items-center gap-1">
                  <Code2 className="w-3 h-3" />
                  Código Pokémon GO ({pokemonCount} Pokémon)
                </span>
                <span>{code.length} chars</span>
              </div>
              <div className="text-[11px] font-mono text-slate-300 truncate mt-0.5">
                {code || '(Filtro vacío)'}
              </div>
            </button>

            {!readOnly && (
              <button
                type="button"
                onClick={() => setShowImportModal(true)}
                title="Pegar tu código personalizado de Pokémon GO"
                className="px-3 py-3 rounded-xl bg-purple-600/90 hover:bg-purple-500 text-white font-bold text-xs flex items-center gap-1.5 border border-purple-400/40 shrink-0 active:scale-95 transition"
              >
                <ClipboardPaste className="w-4 h-4" />
                Pegar
              </button>
            )}

            <button
              type="button"
              onClick={handleCopy}
              className="px-4 py-3 rounded-xl bg-gradient-to-r from-cyan-500 to-blue-600 hover:from-cyan-400 hover:to-blue-500 text-white font-bold text-xs flex items-center gap-1.5 shadow-lg shadow-cyan-500/20 active:scale-95 transition"
            >
              {copied ? <Check className="w-4 h-4" /> : <Copy className="w-4 h-4" />}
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
            className="w-full max-w-lg bg-slate-900 border border-slate-700 rounded-2xl p-4 space-y-3"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between">
              <div>
                <h3 className="text-sm font-bold">
                  Código completo — {ownerName} ({categoryLabel})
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
              rows={8}
              value={code}
              className="w-full p-3 rounded-xl bg-slate-950 border border-slate-800 text-xs font-mono text-cyan-200 select-all"
            />

            <div className="flex gap-2">
              <button
                type="button"
                onClick={handleCopy}
                className="flex-1 py-2.5 rounded-xl bg-cyan-500 hover:bg-cyan-400 text-slate-950 font-bold text-xs flex items-center justify-center gap-1.5"
              >
                <Copy className="w-4 h-4" />
                Copiar para Pokémon GO
              </button>
              <button
                type="button"
                onClick={handleShare}
                className="px-4 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-100 font-semibold text-xs flex items-center gap-1.5"
              >
                <Share2 className="w-4 h-4" />
                Compartir
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Import Existing Pokémon GO Code Modal */}
      {showImportModal && !readOnly && (
        <div
          className="fixed inset-0 z-50 bg-black/75 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
          onClick={() => setShowImportModal(false)}
        >
          <div
            className="w-full max-w-lg bg-slate-900 border border-slate-700 rounded-2xl p-4 space-y-3"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between">
              <div>
                <h3 className="text-sm font-bold">Importar código de Pokémon GO</h3>
                <p className="text-xs text-slate-400">
                  Pega tu filtro actual (con notas //galar, //hembra, etiquetas !pvp y Vivillon !Estepa...)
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
              rows={7}
              value={importDraft}
              onChange={(e) => setImportDraft(e.target.value)}
              placeholder="026,060,083,//kanto,...&!legendario&!variocolor..."
              className="w-full p-3 rounded-xl bg-slate-950 border border-slate-700 text-xs font-mono focus:outline-none focus:border-cyan-400"
            />

            {draftPreview && (
              <div className="px-3 py-2 rounded-xl bg-purple-500/10 border border-purple-500/30 text-[11px] text-purple-200 flex items-center justify-between">
                <span>
                  Detectados <strong>{draftPreview.dexCount} Pokémon</strong> ·{' '}
                  {draftPreview.vivillonCount} Vivillon · {draftPreview.tagsCount} etiquetas
                </span>
              </div>
            )}

            <button
              type="button"
              onClick={handleImportSubmit}
              className="w-full py-2.5 rounded-xl bg-cyan-500 hover:bg-cyan-400 text-slate-950 font-bold text-xs"
            >
              Guardar código en {categoryLabel}
            </button>
          </div>
        </div>
      )}
    </>
  );
};

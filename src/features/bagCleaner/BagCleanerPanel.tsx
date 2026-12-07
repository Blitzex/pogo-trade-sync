import React, { useMemo, useState } from 'react';
import { Trash2, Copy, Check, Save, Sparkles, ShieldCheck } from 'lucide-react';
import { copyTextToClipboard } from '../../services/storageService';
import type { BagCleanerPreset } from '../../types/appTypes';
import {
  DEFAULT_BAG_CLEANER_OPTIONS,
  buildBagCleanerQuery,
  type BagCleanerOptions,
} from './bagCleanerEngine';

interface BagCleanerPanelProps {
  protectedTags: string[];
  presets: BagCleanerPreset[];
  onChangePresets: (next: BagCleanerPreset[]) => void;
  onToast: (msg: string) => void;
}

export const BagCleanerPanel: React.FC<BagCleanerPanelProps> = ({
  protectedTags,
  presets,
  onChangePresets,
  onToast,
}) => {
  const [opts, setOpts] = useState<BagCleanerOptions>(() => ({
    ...DEFAULT_BAG_CLEANER_OPTIONS,
    customProtectedTags: protectedTags,
  }));
  const [presetName, setPresetName] = useState('');
  const [copied, setCopied] = useState(false);

  const query = useMemo(() => buildBagCleanerQuery(opts), [opts]);

  const toggle = (key: keyof BagCleanerOptions) => {
    setOpts((prev) => ({ ...prev, [key]: !prev[key] }));
  };

  const handleCopy = async (str = query) => {
    if (!str) return;
    await copyTextToClipboard(str);
    setCopied(true);
    onToast('Cadena de limpieza de inventario copiada para Pokémon GO');
    setTimeout(() => setCopied(false), 1600);
  };

  const handleSavePreset = (e: React.FormEvent) => {
    e.preventDefault();
    const name = presetName.trim();
    if (!name || !query) return;
    const item: BagCleanerPreset = {
      id: `bag-${Date.now()}`,
      name,
      query,
      createdAt: Date.now(),
    };
    onChangePresets([item, ...presets].slice(0, 12));
    setPresetName('');
    onToast(`Preset "${name}" guardado`);
  };

  const protectionToggles: [keyof BagCleanerOptions, string][] = [
    ['exclude4Star', 'Proteger 100% (!4*)'],
    ['excludeShiny', 'Proteger Shinies'],
    ['excludeCostume', 'Proteger Disfraces'],
    ['excludeLegendary', 'Proteger Legendarios'],
    ['excludeMythical', 'Proteger Singulares'],
    ['excludeUltraBeast', 'Proteger Ultraentes'],
    ['excludeShadow', 'Proteger Oscuros'],
    ['excludeLucky', 'Proteger Con suerte'],
    ['excludeXxl', 'Proteger XXL'],
    ['excludeXxs', 'Proteger XXS'],
    ['excludeFavorite', 'Proteger Favoritos'],
    ['excludeBackground', 'Proteger Fondos'],
    ['excludeDynamax', 'Proteger Dinamax/Gigamax'],
  ];

  return (
    <div className="space-y-3.5">
      {/* Live Generated String Card */}
      <div className="soft-card rounded-3xl p-4 space-y-3">
        <div className="flex items-center gap-2">
          <div className="w-9 h-9 rounded-2xl bg-emerald-500/20 text-emerald-400 flex items-center justify-center shrink-0">
            <Sparkles className="w-5 h-5" />
          </div>
          <div>
            <div className="text-sm font-black text-zinc-900">Limpiar Inventario Pokémon</div>
            <div className="text-[11px] text-zinc-500">
              Genera cadenas seguras para transferir Pokémon sin borrar nada valioso
            </div>
          </div>
        </div>

        <div className="p-3 rounded-2xl bg-zinc-100/80 border border-zinc-200/70 font-mono text-xs text-zinc-900 break-all">
          {query || 'Activa al menos una opción'}
        </div>

        <button
          type="button"
          onClick={() => void handleCopy()}
          className="w-full py-2.5 rounded-full team-btn text-xs font-extrabold flex items-center justify-center gap-1.5"
        >
          {copied ? <Check className="w-4 h-4" /> : <Copy className="w-4 h-4" />}
          {copied ? 'Copiado al portapapeles' : 'Copiar cadena de limpieza'}
        </button>
      </div>

      {/* Star Selection */}
      <div className="soft-card rounded-3xl p-4 space-y-2.5">
        <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500">
          Valoración a mostrar para transferir
        </div>
        <div className="grid grid-cols-4 gap-1.5">
          {(
            [
              ['include0Star', '0*'],
              ['include1Star', '1*'],
              ['include2Star', '2*'],
              ['include3Star', '3*'],
            ] as [keyof BagCleanerOptions, string][]
          ).map(([k, label]) => (
            <button
              key={k}
              type="button"
              onClick={() => toggle(k)}
              className={`py-2 rounded-2xl border text-xs font-black transition ${
                opts[k] ? 'team-pill-active' : 'bg-zinc-50 border-zinc-200/70 text-zinc-500'
              }`}
            >
              {label}
            </button>
          ))}
        </div>

        <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500 pt-2 flex items-center gap-1.5">
          <ShieldCheck className="w-3.5 h-3.5 team-text" />
          Protecciones activas
        </div>
        <div className="grid grid-cols-2 gap-1.5">
          {protectionToggles.map(([k, label]) => (
            <button
              key={k}
              type="button"
              onClick={() => toggle(k)}
              className={`px-3 py-2 rounded-2xl border text-left text-[11px] font-bold transition ${
                opts[k] ? 'team-pill-active' : 'bg-zinc-50 border-zinc-200/70 text-zinc-500'
              }`}
            >
              {label}
            </button>
          ))}
        </div>
      </div>

      {/* Save & Reuse Presets */}
      <div className="soft-card rounded-3xl p-4 space-y-2.5">
        <form onSubmit={handleSavePreset} className="flex gap-2">
          <input
            type="text"
            value={presetName}
            onChange={(e) => setPresetName(e.target.value)}
            placeholder="Guardar preset (ej: Limpieza Día Comunidad)"
            className="flex-1 px-3.5 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900"
          />
          <button
            type="submit"
            className="px-3.5 py-2 rounded-full team-btn text-xs font-bold flex items-center gap-1 shrink-0"
          >
            <Save className="w-3.5 h-3.5" />
            Guardar
          </button>
        </form>

        {presets.length > 0 && (
          <div className="space-y-1.5">
            {presets.map((p) => (
              <div
                key={p.id}
                className="p-2.5 rounded-2xl bg-zinc-50 border border-zinc-200/70 flex items-center justify-between gap-2"
              >
                <button
                  type="button"
                  onClick={() => void handleCopy(p.query)}
                  className="min-w-0 flex-1 text-left"
                >
                  <div className="text-xs font-extrabold text-zinc-900 truncate">{p.name}</div>
                  <div className="text-[10px] font-mono text-zinc-500 truncate">{p.query}</div>
                </button>
                <button
                  type="button"
                  aria-label={`Eliminar preset ${p.name}`}
                  onClick={() => onChangePresets(presets.filter((x) => x.id !== p.id))}
                  className="p-1.5 text-zinc-400 hover:text-rose-500"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                </button>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

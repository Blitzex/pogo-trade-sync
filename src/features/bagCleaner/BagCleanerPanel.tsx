import React, { useMemo, useState } from 'react';
import {
  Trash2,
  Copy,
  Check,
  Save,
  Sparkles,
  ShieldCheck,
  Clock,
  Tag,
  Plus,
  X,
} from 'lucide-react';
import { copyTextToClipboard } from '../../services/storageService';
import { getAppLanguage } from '../../i18n/es';
import type { BagCleanerPreset } from '../../types/appTypes';
import {
  DEFAULT_BAG_CLEANER_OPTIONS,
  buildBagCleanerQuery,
  type BagCleanerOptions,
} from './bagCleanerEngine';

interface BagCleanerPanelProps {
  protectedTags: string[];
  presets: BagCleanerPreset[];
  onChangeProtectedTags?: (next: string[]) => void;
  onChangePresets: (next: BagCleanerPreset[]) => void;
  onToast: (msg: string) => void;
}

const AGE_PRESETS: readonly [string, string][] = [
  ['', 'Sin límite'],
  ['edad0', 'Hoy (edad0)'],
  ['edad0-1', '0–1 días'],
  ['edad0-7', '0–7 días'],
  ['edad0-30', '0–30 días'],
];

export const BagCleanerPanel: React.FC<BagCleanerPanelProps> = ({
  protectedTags,
  presets,
  onChangeProtectedTags,
  onChangePresets,
  onToast,
}) => {
  const [opts, setOpts] = useState<BagCleanerOptions>(() => ({
    ...DEFAULT_BAG_CLEANER_OPTIONS,
    customProtectedTags: protectedTags,
  }));
  const [disabledTags, setDisabledTags] = useState<Record<string, boolean>>({});
  const [newTagInput, setNewTagInput] = useState('');
  const [customAgeInput, setCustomAgeInput] = useState('');
  const [presetName, setPresetName] = useState('');
  const [copied, setCopied] = useState(false);

  const activeCustomTags = useMemo(
    () => protectedTags.filter((t) => !disabledTags[t.toLowerCase()]),
    [protectedTags, disabledTags]
  );

  const effectiveOpts = useMemo<BagCleanerOptions>(
    () => ({ ...opts, customProtectedTags: activeCustomTags }),
    [opts, activeCustomTags]
  );

  const query = useMemo(
    () => buildBagCleanerQuery(effectiveOpts, getAppLanguage()),
    [effectiveOpts]
  );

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

  const handleAddCustomTag = (e: React.FormEvent) => {
    e.preventDefault();
    const clean = newTagInput.trim().replace(/^!+/, '');
    if (!clean) return;
    const exists = protectedTags.some((t) => t.toLowerCase() === clean.toLowerCase());
    if (exists) {
      setDisabledTags((prev) => ({ ...prev, [clean.toLowerCase()]: false }));
      setNewTagInput('');
      return;
    }
    const next = [...protectedTags, clean];
    onChangeProtectedTags?.(next);
    setNewTagInput('');
    onToast(`Etiqueta protegida añadida: !${clean}`);
  };

  const handleRemoveCustomTag = (tag: string) => {
    onChangeProtectedTags?.(protectedTags.filter((t) => t !== tag));
    setDisabledTags((prev) => {
      const next = { ...prev };
      delete next[tag.toLowerCase()];
      return next;
    });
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
    ['excludeTagged', 'Proteger etiquetados (!#)'],
    ['exclude4Star', 'Proteger 100% (!4*)'],
    ['excludeShiny', 'Proteger Shinies'],
    ['excludeCostume', 'Proteger Disfraces'],
    ['excludeLegendary', 'Proteger Legendarios'],
    ['excludeMythical', 'Proteger Singulares'],
    ['excludeUltraBeast', 'Proteger Ultraentes'],
    ['excludeShadow', 'Proteger Oscuros'],
    ['excludePurified', 'Proteger Purificados'],
    ['excludeLucky', 'Proteger Con suerte'],
    ['excludeXxl', 'Proteger XXL'],
    ['excludeXxs', 'Proteger XXS'],
    ['excludeFavorite', 'Proteger Favoritos'],
    ['excludeBackground', 'Proteger Fondos'],
    ['excludeDynamax', 'Proteger Dinamax/Gigamax'],
    ['excludeTraded', 'Proteger Intercambiados'],
    ['excludeBuddy', 'Proteger Compañeros'],
    ['excludeMega', 'Proteger Megas subidas'],
    ['excludeFarDistance', 'Proteger +100 km'],
  ];

  const isPresetAge = AGE_PRESETS.some(([val]) => val === opts.ageFilter);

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

      {/* Age Filter (edad0, edad0-1, edad0-7, custom) */}
      <div className="soft-card rounded-3xl p-4 space-y-2.5">
        <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500 flex items-center gap-1.5">
          <Clock className="w-3.5 h-3.5 team-text" />
          Antigüedad de captura (edad)
        </div>
        <div className="flex flex-wrap gap-1.5">
          {AGE_PRESETS.map(([val, label]) => (
            <button
              key={label}
              type="button"
              onClick={() => {
                setOpts((prev) => ({ ...prev, ageFilter: val }));
                setCustomAgeInput('');
              }}
              className={`px-3 py-1.5 rounded-full border text-[11px] font-bold transition ${
                opts.ageFilter === val
                  ? 'team-pill-active'
                  : 'bg-zinc-50 border-zinc-200/70 text-zinc-500'
              }`}
            >
              {label}
            </button>
          ))}
        </div>
        <div className="flex gap-1.5">
          <input
            type="text"
            value={customAgeInput}
            onChange={(e) => {
              const v = e.target.value;
              setCustomAgeInput(v);
              setOpts((prev) => ({ ...prev, ageFilter: v.trim() }));
            }}
            placeholder="Rango propio (ej: 0-3 o edad0-14)"
            className={`flex-1 px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900 ${
              !isPresetAge && opts.ageFilter ? 'ring-1 ring-emerald-500/60' : ''
            }`}
          />
          {opts.ageFilter && (
            <button
              type="button"
              aria-label="Quitar filtro de edad"
              onClick={() => {
                setOpts((prev) => ({ ...prev, ageFilter: '' }));
                setCustomAgeInput('');
              }}
              className="px-2.5 py-1.5 rounded-full bg-zinc-100 text-zinc-500"
            >
              <X className="w-3.5 h-3.5" />
            </button>
          )}
        </div>
      </div>

      {/* Optional Stars + Protections */}
      <div className="soft-card rounded-3xl p-4 space-y-2.5">
        <div className="flex items-center justify-between gap-2">
          <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500">
            Valoración (opcional)
          </div>
          {(opts.include0Star || opts.include1Star || opts.include2Star || opts.include3Star) && (
            <button
              type="button"
              onClick={() =>
                setOpts((prev) => ({
                  ...prev,
                  include0Star: false,
                  include1Star: false,
                  include2Star: false,
                  include3Star: false,
                }))
              }
              className="text-[10px] font-bold team-text"
            >
              Omitir estrellas (solo !4*)
            </button>
          )}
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

      {/* Custom Protected !Tags Manager (supports multi-word tags with spaces!) */}
      <div className="soft-card rounded-3xl p-4 space-y-2.5">
        <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500 flex items-center gap-1.5">
          <Tag className="w-3.5 h-3.5 team-text" />
          Tus etiquetas protegidas (!etiqueta)
        </div>
        <form onSubmit={handleAddCustomTag} className="flex gap-2">
          <input
            type="text"
            value={newTagInput}
            onChange={(e) => setNewTagInput(e.target.value)}
            placeholder="Añadir etiqueta (admite espacios)..."
            className="flex-1 px-3.5 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900"
          />
          <button
            type="submit"
            className="px-3.5 py-2 rounded-full team-btn text-xs font-bold flex items-center gap-1 shrink-0"
          >
            <Plus className="w-3.5 h-3.5" />
            Añadir
          </button>
        </form>

        {protectedTags.length > 0 ? (
          <div className="flex flex-wrap gap-1.5">
            {protectedTags.map((tag) => {
              const isActive = !disabledTags[tag.toLowerCase()];
              return (
                <div
                  key={tag}
                  className={`inline-flex items-center gap-1 pl-2.5 pr-1.5 py-1 rounded-full border text-[11px] font-mono font-bold transition ${
                    isActive
                      ? 'team-pill-active'
                      : 'bg-zinc-100 border-transparent text-zinc-500 line-through opacity-65'
                  }`}
                >
                  <button
                    type="button"
                    onClick={() =>
                      setDisabledTags((prev) => ({
                        ...prev,
                        [tag.toLowerCase()]: !prev[tag.toLowerCase()],
                      }))
                    }
                  >
                    !{tag}
                  </button>
                  <button
                    type="button"
                    aria-label={`Quitar etiqueta ${tag}`}
                    onClick={() => handleRemoveCustomTag(tag)}
                    className="p-0.5 rounded-full hover:bg-black/15"
                  >
                    <X className="w-3 h-3" />
                  </button>
                </div>
              );
            })}
          </div>
        ) : (
          <div className="text-[11px] text-zinc-500">
            Sin etiquetas personalizadas todavía. También puedes activar <strong>!#</strong> arriba para proteger cualquier Pokémon con etiqueta.
          </div>
        )}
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

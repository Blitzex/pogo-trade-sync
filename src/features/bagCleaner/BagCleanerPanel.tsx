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
  SlidersHorizontal,
  X,
} from 'lucide-react';
import { copyTextToClipboard } from '../../services/storageService';
import { useI18n } from '../../i18n/useI18n';
import type { BagCleanerPreset } from '../../types/appTypes';
import {
  DEFAULT_BAG_CLEANER_OPTIONS,
  buildBagCleanerQuery,
  type BagCleanerOptions,
} from './bagCleanerEngine';

interface BagCleanerPanelProps {
  protectedTags: string[];
  presets: BagCleanerPreset[];
  onOpenFilters?: () => void;
  onChangePresets: (next: BagCleanerPreset[]) => void;
  onToast: (msg: string) => void;
}

export const BagCleanerPanel: React.FC<BagCleanerPanelProps> = ({
  protectedTags,
  presets,
  onOpenFilters,
  onChangePresets,
  onToast,
}) => {
  const { lang, isEn, t } = useI18n();
  const [opts, setOpts] = useState<BagCleanerOptions>(() => ({
    ...DEFAULT_BAG_CLEANER_OPTIONS,
    customProtectedTags: protectedTags,
  }));
  const [disabledTags, setDisabledTags] = useState<Record<string, boolean>>({});
  const [customAgeInput, setCustomAgeInput] = useState('');
  const [presetName, setPresetName] = useState('');
  const [copied, setCopied] = useState(false);

  const agePresets: readonly [string, string][] = [
    ['', t('Sin límite', 'No limit')],
    ['edad0', t('Hoy (edad0)', 'Today (age0)')],
    ['edad0-1', t('0–1 días', '0–1 days')],
    ['edad0-7', t('0–7 días', '0–7 days')],
    ['edad0-30', t('0–30 días', '0–30 days')],
  ];

  const activeCustomTags = useMemo(
    () => protectedTags.filter((tag) => !disabledTags[tag.toLowerCase()]),
    [protectedTags, disabledTags]
  );

  const effectiveOpts = useMemo<BagCleanerOptions>(
    () => ({ ...opts, customProtectedTags: activeCustomTags }),
    [opts, activeCustomTags]
  );

  const query = useMemo(
    () => buildBagCleanerQuery(effectiveOpts, lang),
    [effectiveOpts, lang]
  );

  const toggle = (key: keyof BagCleanerOptions) => {
    setOpts((prev) => ({ ...prev, [key]: !prev[key] }));
  };

  const handleCopy = async (str = query) => {
    if (!str) return;
    await copyTextToClipboard(str);
    setCopied(true);
    onToast(
      t(
        'Cadena de limpieza de inventario copiada para Pokémon GO',
        'Storage cleaner string copied for Pokémon GO'
      )
    );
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
    onToast(t(`Preset "${name}" guardado`, `Preset "${name}" saved`));
  };

  const protectionToggles: [keyof BagCleanerOptions, string][] = [
    ['excludeTagged', t('Proteger etiquetados (!#)', 'Protect Tagged (!#)')],
    ['exclude4Star', t('Proteger 100% (!4*)', 'Protect 100% (!4*)')],
    ['excludeShiny', t('Proteger Shinies', 'Protect Shinies')],
    ['excludeCostume', t('Proteger Disfraces', 'Protect Costumes')],
    ['excludeLegendary', t('Proteger Legendarios', 'Protect Legendaries')],
    ['excludeMythical', t('Proteger Singulares', 'Protect Mythicals')],
    ['excludeUltraBeast', t('Proteger Ultraentes', 'Protect Ultra Beasts')],
    ['excludeShadow', t('Proteger Oscuros', 'Protect Shadows')],
    ['excludePurified', t('Proteger Purificados', 'Protect Purified')],
    ['excludeLucky', t('Proteger Con suerte', 'Protect Lucky')],
    ['excludeXxl', t('Proteger XXL', 'Protect XXL')],
    ['excludeXxs', t('Proteger XXS', 'Protect XXS')],
    ['excludeFavorite', t('Proteger Favoritos', 'Protect Favorites')],
    ['excludeBackground', t('Proteger Fondos', 'Protect Backgrounds')],
    ['excludeDynamax', t('Proteger Dinamax/Gigamax', 'Protect Dynamax/Gigantamax')],
    ['excludeTraded', t('Proteger Intercambiados', 'Protect Traded')],
    ['excludeBuddy', t('Proteger Compañeros', 'Protect Buddies')],
    ['excludeMega', t('Proteger Megas subidas', 'Protect Mega Levels')],
    ['excludeFarDistance', t('Proteger +100 km', 'Protect +100 km')],
  ];

  const isPresetAge = agePresets.some(([val]) => val === opts.ageFilter);

  return (
    <div className="space-y-3.5">
      {/* Live Generated String Card */}
      <div className="soft-card rounded-3xl p-4 space-y-3">
        <div className="flex items-center gap-2">
          <div className="w-9 h-9 rounded-2xl bg-emerald-500/20 text-emerald-400 flex items-center justify-center shrink-0">
            <Sparkles className="w-5 h-5" />
          </div>
          <div>
            <div className="text-sm font-black text-zinc-900">
              {t('Limpiar Inventario Pokémon', 'Clean Pokémon Storage')}
            </div>
            <div className="text-[11px] text-zinc-500">
              {t(
                'Genera cadenas seguras para transferir Pokémon sin borrar nada valioso',
                'Build safe search strings to transfer Pokémon without losing anything valuable'
              )}
            </div>
          </div>
        </div>

        <div className="p-3 rounded-2xl bg-zinc-100/80 border border-zinc-200/70 font-mono text-xs text-zinc-900 break-all">
          {query || t('Activa al menos una opción', 'Enable at least one option')}
        </div>

        <button
          type="button"
          onClick={() => void handleCopy()}
          className="w-full py-2.5 rounded-full team-btn text-xs font-extrabold flex items-center justify-center gap-1.5"
        >
          {copied ? <Check className="w-4 h-4" /> : <Copy className="w-4 h-4" />}
          {copied
            ? t('Copiado al portapapeles', 'Copied to clipboard')
            : t('Copiar cadena de limpieza', 'Copy cleanup string')}
        </button>
      </div>

      {/* Age Filter (edad0, edad0-1, edad0-7, custom) */}
      <div className="soft-card rounded-3xl p-4 space-y-2.5">
        <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500 flex items-center gap-1.5">
          <Clock className="w-3.5 h-3.5 team-text" />
          {t('Antigüedad de captura (edad)', 'Catch age (age)')}
        </div>
        <div className="flex flex-wrap gap-1.5">
          {agePresets.map(([val, label]) => (
            <button
              key={val || 'none'}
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
            placeholder={t(
              'Rango propio (ej: 0-3 o edad0-14)',
              'Custom range (e.g. 0-3 or age0-14)'
            )}
            className={`flex-1 px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900 ${
              !isPresetAge && opts.ageFilter ? 'ring-1 ring-emerald-500/60' : ''
            }`}
          />
          {opts.ageFilter && (
            <button
              type="button"
              aria-label={t('Quitar filtro de edad', 'Clear age filter')}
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
            {t('Valoración (opcional)', 'Appraisal (optional)')}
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
              {t('Omitir estrellas (solo !4*)', 'Skip stars (!4* only)')}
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
          {t('Protecciones activas', 'Active protections')}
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

      {/* Reuse unified personal !Tags from Filtros (single source of truth — zero duplicated editors) */}
      <div className="soft-card rounded-3xl p-4 space-y-2.5">
        <div className="flex items-center justify-between gap-2">
          <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500 flex items-center gap-1.5">
            <Tag className="w-3.5 h-3.5 team-text" />
            {t(
              `Etiquetas de Filtros (${activeCustomTags.length}/${protectedTags.length})`,
              `Filter Tags (${activeCustomTags.length}/${protectedTags.length})`
            )}
          </div>
          {onOpenFilters && (
            <button
              type="button"
              onClick={onOpenFilters}
              className="px-2.5 py-1 rounded-full bg-zinc-100 hover:bg-zinc-200 text-[10.5px] font-bold text-zinc-700 inline-flex items-center gap-1 shrink-0"
            >
              <SlidersHorizontal className="w-3 h-3" />
              {t('Gestionar en Filtros', 'Manage in Filters')}
            </button>
          )}
        </div>

        {protectedTags.length > 0 ? (
          <>
            <p className="text-[10.5px] text-zinc-500 leading-snug">
              {lang === 'ja' ? (
                <>
                  <strong>フィルター</strong>から自動で読み込まれます。今回の整理だけ無効にしたいタグはタップしてください。
                </>
              ) : isEn ? (
                <>
                  Loaded automatically from <strong>Filters</strong>. Tap any tag to disable it for
                  this cleanup only.
                </>
              ) : (
                <>
                  Se cargan automáticamente desde <strong>Filtros</strong>. Toca cualquiera si
                  quieres desactivarla solo en esta limpieza.
                </>
              )}
            </p>
            <div className="flex flex-wrap gap-1.5">
              {protectedTags.map((tag) => {
                const isActive = !disabledTags[tag.toLowerCase()];
                return (
                  <button
                    key={tag}
                    type="button"
                    onClick={() =>
                      setDisabledTags((prev) => ({
                        ...prev,
                        [tag.toLowerCase()]: !prev[tag.toLowerCase()],
                      }))
                    }
                    className={`px-2.5 py-1 rounded-full border text-[11px] font-mono font-bold transition ${
                      isActive
                        ? 'team-pill-active'
                        : 'bg-zinc-100 border-transparent text-zinc-500 line-through opacity-65'
                    }`}
                  >
                    !{tag}
                  </button>
                );
              })}
            </div>
          </>
        ) : (
          <div className="text-[11px] text-zinc-500 leading-snug">
            {lang === 'ja' ? (
              <>
                <strong>フィルター</strong>にまだカスタムタグがありません。そこで追加するか、上の<strong>!#</strong>を有効にしてタグ付きポケモンを保護してください。
              </>
            ) : isEn ? (
              <>
                You don’t have any personal tags in <strong>Filters</strong> yet. Add them there or
                enable <strong>!#</strong> above to protect any tagged Pokémon.
              </>
            ) : (
              <>
                Aún no tienes etiquetas personales en <strong>Filtros</strong>. Añádelas allí o
                activa <strong>!#</strong> arriba para proteger cualquier Pokémon etiquetado.
              </>
            )}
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
            placeholder={t(
              'Guardar preset (ej: Limpieza Día Comunidad)',
              'Save preset (e.g. Community Day cleanup)'
            )}
            className="flex-1 px-3.5 py-2 rounded-full bg-zinc-100 text-xs text-zinc-900"
          />
          <button
            type="submit"
            className="px-3.5 py-2 rounded-full team-btn text-xs font-bold flex items-center gap-1 shrink-0"
          >
            <Save className="w-3.5 h-3.5" />
            {t('Guardar', 'Save')}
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
                  aria-label={t(`Eliminar preset ${p.name}`, `Delete preset ${p.name}`)}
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

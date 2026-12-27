import React, { useEffect, useMemo, useState } from 'react';
import { Search, X, CheckCircle2, Circle, Globe } from 'lucide-react';
import {
  POKEMON_FORM_GROUPS,
  getFormVariantFallbackUrl,
  getFormVariantSpriteUrl,
  type FormGroupKind,
  type PokemonFormGroup,
} from '../data/pokemonForms';
import { getFormLocationHint, getSpeciesLocationHint } from '../data/regionalLocations';
import {
  formatDexNumber,
  getLocalizedSpeciesNameById,
  getPokemonSpriteUrl,
} from '../data/pokedex';
import { normalizeToken } from '../data/vivillon';
import type { FilterCategory, FilterConfig } from '../engine/pogoFilterEngine';
import { subscribeDataCatalogUpdates } from '../services/dataCatalogService';
import {
  getSpeciesUnavailableReason,
  getUnavailableBadgeLabel,
} from '../data/availabilityCatalog';
import type { AppLanguage } from '../types/appTypes';
import { useI18n } from '../i18n/useI18n';
import {
  translateFormVariantLabel as translateFormVariantLabelShared,
  translateRegionalLocationText,
} from '../i18n/dynamicTranslator';

interface FormsPanelProps {
  category: FilterCategory;
  config: FilterConfig;
  formsObtained: Record<string, boolean>;
  readOnly: boolean;
  onToggleFormObtained: (formId: string, label: string, nextObtained: boolean) => void;
  onChangeFilter: (next: FilterConfig, changeSummary: string) => void;
}

const GLOBAL_REGIONAL_EXCEPTIONS = ['!alola', '!galar', '!hisui', '!paldea'];

function formatHomeNumber(id: number): string {
  return String(id).padStart(4, '0');
}

function localizeRegionTagLabel(tag: string, lang: AppLanguage): string {
  const norm = normalizeToken(tag);
  if (lang === 'ja') {
    const jaMap: Record<string, string> = {
      kanto: 'カントー',
      johto: 'ジョウト',
      hoenn: 'ホウエン',
      sinnoh: 'シンオウ',
      teselia: 'イッシュ',
      unova: 'イッシュ',
      kalos: 'カロス',
      alola: 'アローラ',
      galar: 'ガラル',
      hisui: 'ヒスイ',
      paldea: 'パルデア',
    };
    return jaMap[norm] ?? tag;
  }
  if (lang === 'en' && norm === 'teselia') return 'Unova';
  return tag.charAt(0).toUpperCase() + tag.slice(1);
}

const FORM_LABEL_ES_TO_EN: Readonly<Record<string, string>> = {
  Teselia: 'Unova',
  'Paldea (Combate)': 'Paldea (Combat Breed)',
  'Paldea (Ardiente)': 'Paldea (Blaze Breed)',
  'Paldea (Acuática)': 'Paldea (Aqua Breed)',
  Sol: 'Sunny',
  Lluvia: 'Rainy',
  Hielo: 'Snowy',
  Ataque: 'Attack',
  Defensa: 'Defense',
  Velocidad: 'Speed',
  'Tronco Planta': 'Plant Cloak',
  'Tronco Arena': 'Sandy Cloak',
  'Tronco Basura': 'Trash Cloak',
  Encapuchado: 'Overcast',
  Soleado: 'Sunshine',
  'Mar Oeste (Rosa)': 'West Sea (Pink)',
  'Mar Este (Azul)': 'East Sea (Blue)',
  Macho: 'Male',
  Hembra: 'Female',
  'Macho (Azul)': 'Male (Blue)',
  'Hembra (Rosa)': 'Female (Pink)',
  'Macho (Rojo)': 'Male (Red)',
  'Hembra (Blanco)': 'Female (White)',
  Calor: 'Heat',
  Lavado: 'Wash',
  Frío: 'Frost',
  Ventilador: 'Fan',
  Corte: 'Mow',
  'Forma Normal': 'Standard Form',
  'Forma Origen': 'Origin Forme',
  'Forma Modificada': 'Altered Forme',
  'Forma Tierra': 'Land Forme',
  'Forma Cielo': 'Sky Forme',
  'Raya Roja': 'Red-Striped',
  'Raya Azul': 'Blue-Striped',
  'Raya Blanca': 'White-Striped',
  Primavera: 'Spring',
  Verano: 'Summer',
  Otoño: 'Autumn',
  Invierno: 'Winter',
  'Forma Avatar': 'Incarnate Forme',
  'Forma Tótem': 'Therian Forme',
  'Kyurem Negro': 'Black Kyurem',
  'Kyurem Blanco': 'White Kyurem',
  PiroROM: 'Burn Drive',
  HidroROM: 'Douse Drive',
  FulgoROM: 'Shock Drive',
  CrioROM: 'Chill Drive',
  'Flor Roja': 'Red Flower',
  'Flor Amarilla': 'Yellow Flower',
  'Flor Naranja': 'Orange Flower',
  'Flor Azul': 'Blue Flower',
  'Flor Blanca': 'White Flower',
  'Forma Salvaje': 'Natural Form',
  'Corte Corazón': 'Heart Trim',
  'Corte Estrella': 'Star Trim',
  'Corte Rombo': 'Diamond Trim',
  'Corte Señorita': 'Debutante Trim',
  'Corte Dama': 'Matron Trim',
  'Corte Caballero': 'Dandy Trim',
  'Corte Aristócrata': 'La Reine Trim',
  'Corte Kabuki': 'Kabuki Trim',
  'Corte Faraón': 'Pharaoh Trim',
  Pequeño: 'Small',
  Grande: 'Large',
  Extragrande: 'Super',
  'Hoopa Contenido': 'Hoopa Confined',
  'Hoopa Desatado': 'Hoopa Unbound',
  'Estilo Apasionado': 'Baile Style',
  'Estilo Animado': 'Pom-Pom Style',
  'Estilo Plácido': "Pa'u Style",
  'Estilo Refinado': 'Sensu Style',
  'Crepuscular (Dusk)': 'Dusk Form',
  'Forma Diurna': 'Midday Form',
  'Forma Nocturna': 'Midnight Form',
  'Forma Crepuscular': 'Dusk Form',
  'Núcleo Rojo': 'Red Core',
  'Núcleo Naranja': 'Orange Core',
  'Núcleo Amarillo': 'Yellow Core',
  'Núcleo Verde': 'Green Core',
  'Núcleo Azul': 'Blue Core',
  'Núcleo Añil': 'Indigo Core',
  'Núcleo Violeta': 'Violet Core',
  'Melena Crepuscular': 'Dusk Mane',
  'Alas del Alba': 'Dawn Wings',
  'Forma Aguda': 'Amped Form',
  'Forma Grave': 'Low Key Form',
  'Forma Falsificada': 'Phony Form',
  'Forma Genuina': 'Antique Form',
  'Guerrero Avezado': 'Hero of Many Battles',
  'Espada Suprema': 'Crowned Sword',
  'Escudo Supremo': 'Crowned Shield',
  'Estilo Brusco': 'Single Strike Style',
  'Estilo Fluido': 'Rapid Strike Style',
  'Familia de Cuatro': 'Family of Four',
  'Familia de Tres': 'Family of Three',
  'Plumaje Verde': 'Green Plumage',
  'Plumaje Azul': 'Blue Plumage',
  'Plumaje Amarillo': 'Yellow Plumage',
  'Plumaje Blanco': 'White Plumage',
  'Forma Curvada': 'Curly Form',
  'Forma Lánguida': 'Droopy Form',
  'Forma Recta': 'Stretchy Form',
  'Forma Binodular': 'Two-Segment Form',
  'Forma Trinodular': 'Three-Segment Form',
  'Forma Andante': 'Roaming Form',
  'Forma Cofre': 'Chest Form',
};

function translateFormVariantLabel(
  label: string,
  lang: AppLanguage,
  variantId?: string
): string {
  if (lang === 'es' || !label) return label;
  if (lang === 'ja') {
    if (
      label === 'Normal' &&
      (variantId === 'f-710-normal' || variantId === 'f-711-normal')
    ) {
      return 'ふつうのサイズ';
    }
    return translateFormVariantLabelShared(label, 'ja');
  }
  if (
    label === 'Normal' &&
    (variantId === 'f-710-normal' || variantId === 'f-711-normal')
  ) {
    return 'Average';
  }
  const exact = FORM_LABEL_ES_TO_EN[label];
  if (exact) return exact;
  if (/^Motivo #(\d+)$/i.test(label)) {
    return label.replace(/^Motivo #(\d+)$/i, 'Pattern #$1');
  }
  // Alcremie cream + sweet labels, e.g. "Crema Vainilla (Fresa)"
  if (variantId?.startsWith('f-869-')) {
    return label
      .replace(/^Crema Vainilla\b/, 'Vanilla Cream')
      .replace(/^Crema Rosa\b/, 'Ruby Cream')
      .replace(/^Crema Té(?=\s|$|\()/, 'Matcha Cream')
      .replace(/^Crema Menta\b/, 'Mint Cream')
      .replace(/^Crema Limón\b/, 'Lemon Cream')
      .replace(/^Crema Salada\b/, 'Salted Cream')
      .replace(/^Mezcla Rosa\b/, 'Ruby Swirl')
      .replace(/^Mezcla Caramelo\b/, 'Caramel Swirl')
      .replace(/^Mezcla Tres Sabores\b/, 'Rainbow Swirl')
      .replace(/\(Fresa\)$/, '(Strawberry)')
      .replace(/\(Baya\)$/, '(Berry)')
      .replace(/\(Corazón\)$/, '(Love)')
      .replace(/\(Estrella\)$/, '(Star)')
      .replace(/\(Trébol\)$/, '(Clover)')
      .replace(/\(Flor\)$/, '(Flower)')
      .replace(/\(Lazo\)$/, '(Ribbon)');
  }
  return label;
}

function translateRegionalDisplay(raw: string, lang: AppLanguage): string {
  if (lang === 'es' || !raw) return raw;
  if (lang === 'ja') return translateRegionalLocationText(raw, 'ja');
  const pre = raw
    .replace(/\bEste \(Azul\)/gi, 'East Sea (Blue)')
    .replace(/\bOeste \(Rosa\)/gi, 'West Sea (Pink)')
    .replace(/\bPaldea Combate\b/gi, 'Paldean Combat')
    .replace(/\bPaldea Ardiente\b/gi, 'Paldean Blaze')
    .replace(/\bPaldea Acuática\b/gi, 'Paldean Aqua')
    .replace(/\bRaya Blanca\b/gi, 'White-Striped')
    .replace(/\bNúcleo Rojo\b/gi, 'Red Core')
    .replace(/\bNúcleo Azul\b/gi, 'Blue Core')
    .replace(/\bPlumaje Verde\b/gi, 'Green Plumage')
    .replace(/\bPlumaje Azul\b/gi, 'Blue Plumage')
    .replace(/\bHuevos (\d+\s*km) de Mateo \(Rutas\)/gi, 'Mateo $1 Eggs (Routes)')
    .replace(/\bHuevos (\d+\s*km)\b/gi, '$1 Eggs')
    .replace(/\bsolo evento San Valentín\b/gi, "Valentine's Day event only")
    .replace(/\bSan Valentín\b/gi, "Valentine's Day")
    .replace(/\bOeste meridiano Greenwich\b/gi, 'west of Prime Meridian')
    .replace(/\bEste meridiano Greenwich\b/gi, 'east of Prime Meridian')
    .replace(/\bEste meridiano\b/gi, 'east of Prime Meridian')
    .replace(/\btras rotación\b/gi, 'after rotation')
    .replace(
      /\bIslas de África, Asia, Pacífico, Caribe y Canarias\b/gi,
      'Islands of Africa, Asia, Pacific, Caribbean & Canary Islands'
    );

  return translateRegionalLocationText(pre, lang)
    .replace(/\bEventos\s*\/\s*Investigación\b/gi, 'Events / Research')
    .replace(/\bEventos\s*\/\s*Rutas\b/gi, 'Events / Routes')
    .replace(/\bEventos\b/gi, 'Events')
    .replace(/\bInvestigación\b/gi, 'Research')
    .replace(/\bRutas\b/gi, 'Routes')
    .replace(/\bAsia Oriental\b/gi, 'East Asia')
    .replace(/\bZonas tropicales\b/gi, 'Tropical regions')
    .replace(/\bOceanía\b/gi, 'Oceania')
    .replace(/\bCorea\b/gi, 'Korea')
    .replace(/\(raras?\)/gi, '(rare)')
    .replace(/\bCurvada\b/gi, 'Curly')
    .replace(/\bLánguida\b/gi, 'Droopy')
    .replace(/\bRecta\b/gi, 'Stretchy')
    .replace(/\bApasionado\b/gi, 'Baile')
    .replace(/\bAnimado\b/gi, 'Pom-Pom')
    .replace(/\bPlácido\b/gi, "Pa'u")
    .replace(/\bRefinado\b/gi, 'Sensu')
    .replace(/\bCorazón\b/gi, 'Heart')
    .replace(/\bGlobales\b/gi, 'Global')
    .replace(/\bAmarillo\b/gi, 'Yellow')
    .replace(/\bBlanco\b/gi, 'White')
    .replace(/\bVerde\b/gi, 'Green')
    .replace(/\bAñil\b/gi, 'Indigo')
    .replace(/\bVioleta\b/gi, 'Violet')
    .replace(/\bSalvaje\b/gi, 'Natural')
    .replace(/\bDama\b/gi, 'Matron')
    .replace(/\bCaballero\b/gi, 'Dandy');
}

export const FormsPanel: React.FC<FormsPanelProps> = ({
  category,
  config,
  formsObtained,
  readOnly,
  onToggleFormObtained,
  onChangeFilter,
}) => {
  const { lang, t } = useI18n();
  const [search, setSearch] = useState('');
  const [kindFilter, setKindFilter] = useState<'all' | FormGroupKind>('all');
  const [statusFilter, setStatusFilter] = useState<'missing' | 'all' | 'obtained'>(() => {
    const hasMissing = POKEMON_FORM_GROUPS.some((g) =>
      g.variants.some((v) => !formsObtained[v.id])
    );
    return hasMissing ? 'missing' : 'all';
  });
  const [selectedDex, setSelectedDex] = useState<number | null>(null);
  const [catalogTick, setCatalogTick] = useState(0);

  useEffect(() => subscribeDataCatalogUpdates(() => setCatalogTick((t) => t + 1)), []);

  const formTotals = useMemo(() => {
    void catalogTick;
    let total = 0;
    let obtained = 0;
    for (const g of POKEMON_FORM_GROUPS) {
      for (const v of g.variants) {
        total++;
        if (formsObtained[v.id]) obtained++;
      }
    }
    return { total, obtained, missing: total - obtained };
  }, [formsObtained, catalogTick]);

  const activeBuiltIns = useMemo(
    () => new Set(config.builtInFilters.map(normalizeToken)),
    [config.builtInFilters]
  );

  const dexEntryById = useMemo(() => {
    const map = new Map<number, string[]>();
    for (const e of config.dexEntries) {
      map.set(e.dexId, e.notes);
    }
    return map;
  }, [config.dexEntries]);

  const filteredGroups = useMemo<PokemonFormGroup[]>(() => {
    const q = normalizeToken(search);
    const groups = POKEMON_FORM_GROUPS.map((g) => {
      if (kindFilter !== 'all' && g.kind !== kindFilter) return null;
      const variants = g.variants
        .filter((v) => {
          const has = Boolean(formsObtained[v.id]);
          if (statusFilter === 'missing' && has) return false;
          if (statusFilter === 'obtained' && !has) return false;
          if (!q) return true;
          const formLocRaw = getFormLocationHint(v.id);
          const jaSpecies = getLocalizedSpeciesNameById(g.dexId, 'ja', g.pokemonName);
          return (
            normalizeToken(g.pokemonName).includes(q) ||
            jaSpecies.includes(search.trim()) ||
            normalizeToken(v.label).includes(q) ||
            normalizeToken(translateFormVariantLabel(v.label, 'en', v.id)).includes(q) ||
            (v.regionTag &&
              (normalizeToken(v.regionTag).includes(q) ||
                normalizeToken(localizeRegionTagLabel(v.regionTag, 'en')).includes(q) ||
                localizeRegionTagLabel(v.regionTag, 'ja').includes(search.trim()))) ||
            (formLocRaw &&
              (normalizeToken(formLocRaw).includes(q) ||
                normalizeToken(translateRegionalDisplay(formLocRaw, 'en')).includes(q))) ||
            String(g.dexId) === q ||
            formatDexNumber(g.dexId).includes(q)
          );
        })
        .sort((a, b) => {
          // Missing forms always appear first (unified with Pokédex)
          const aHas = formsObtained[a.id] ? 1 : 0;
          const bHas = formsObtained[b.id] ? 1 : 0;
          return aHas - bHas;
        });
      if (variants.length === 0) return null;
      return { ...g, variants };
    }).filter((g): g is PokemonFormGroup => g !== null);

    // Groups with missing variants appear first, completed groups after
    return groups.sort((a, b) => {
      const aDone = a.variants.every((v) => formsObtained[v.id]) ? 1 : 0;
      const bDone = b.variants.every((v) => formsObtained[v.id]) ? 1 : 0;
      if (aDone !== bDone) return aDone - bDone;
      return a.dexId - b.dexId;
    });
  }, [search, kindFilter, statusFilter, formsObtained]);

  const activeGroup = useMemo(
    () =>
      selectedDex !== null
        ? filteredGroups.find((g) => g.dexId === selectedDex) ??
          POKEMON_FORM_GROUPS.find((g) => g.dexId === selectedDex) ??
          null
        : null,
    [selectedDex, filteredGroups]
  );

  const toggleGlobalRegionExclusion = (token: string) => {
    if (readOnly) return;
    const norm = normalizeToken(token);
    const has = activeBuiltIns.has(norm);
    const nextBuiltIns = has
      ? config.builtInFilters.filter((f) => normalizeToken(f) !== norm)
      : [...config.builtInFilters, token];
    onChangeFilter(
      { ...config, builtInFilters: nextBuiltIns },
      has
        ? t(
            `Quitada excepción regional ${token} al código`,
            `Removed regional exclusion ${token} from code`
          )
        : t(
            `Añadida excepción regional ${token} al código`,
            `Added regional exclusion ${token} to code`
          )
    );
  };

  const togglePerPokemonRegionNote = (dexId: number, pokemonName: string, regionTag: string) => {
    if (readOnly) return;
    const clean = regionTag.trim().toLowerCase();
    const existing = config.dexEntries.find((e) => e.dexId === dexId);
    if (existing) {
      const hasNote = existing.notes.some((n) => normalizeToken(n) === normalizeToken(clean));
      const nextNotes = hasNote
        ? existing.notes.filter((n) => normalizeToken(n) !== normalizeToken(clean))
        : [...existing.notes, clean];
      const nextEntries = config.dexEntries.map((e) =>
        e.dexId === dexId ? { ...e, notes: nextNotes } : e
      );
      onChangeFilter(
        { ...config, dexEntries: nextEntries },
        hasNote
          ? t(
              `Quitada nota regional //${clean} en ${pokemonName}`,
              `Removed regional note //${clean} on ${pokemonName}`
            )
          : t(
              `Añadida nota regional //${clean} en ${pokemonName}`,
              `Added regional note //${clean} on ${pokemonName}`
            )
      );
    } else {
      const nextEntries = [...config.dexEntries, { dexId, notes: [clean] }].sort(
        (a, b) => a.dexId - b.dexId
      );
      onChangeFilter(
        { ...config, dexEntries: nextEntries },
        t(
          `Añadido ${pokemonName} con nota regional //${clean}`,
          `Added ${pokemonName} with regional note //${clean}`
        )
      );
    }
  };

  return (
    <div className="space-y-2.5">
      {/* Exact Pokémon HOME Search + Filter Bar */}
      <div className="rounded-2xl overflow-hidden border border-zinc-200/80 shadow-sm">
        <div className="team-btn px-3 py-2 flex items-center gap-2">
          <Search className="w-4 h-4 shrink-0 opacity-90" />
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder={t(
              'Buscar forma, Pokémon o lugar...',
              'Search form, Pokémon or location...'
            )}
            className="flex-1 bg-transparent text-xs font-semibold placeholder:opacity-75 focus:outline-none min-w-0"
          />
          {search && (
            <button type="button" onClick={() => setSearch('')} className="p-0.5">
              <X className="w-3.5 h-3.5" />
            </button>
          )}
        </div>

        <div className="bg-white px-2.5 py-2 flex items-center gap-1.5 overflow-x-auto no-scrollbar">
          {(
            [
              ['missing', t(`Faltan (${formTotals.missing})`, `Missing (${formTotals.missing})`)],
              ['all', t(`Todas (${formTotals.total})`, `All (${formTotals.total})`)],
              ['obtained', t(`Tengo (${formTotals.obtained})`, `Have (${formTotals.obtained})`)],
            ] as const
          ).map(([st, label]) => (
            <button
              key={st}
              type="button"
              onClick={() => setStatusFilter(st)}
              className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-bold border transition ${
                statusFilter === st
                  ? 'team-pill-active'
                  : 'bg-zinc-100 border-transparent text-zinc-500'
              }`}
            >
              {label}
            </button>
          ))}
          {(
            [
              ['regional', t('Regionales', 'Regionals')],
              ['form', t('Multiforma', 'Multi-form')],
            ] as const
          ).map(([k, label]) => (
            <button
              key={k}
              type="button"
              onClick={() => setKindFilter((cur) => (cur === k ? 'all' : k))}
              className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-bold border transition ${
                kindFilter === k
                  ? 'team-pill-active'
                  : 'bg-zinc-100 border-transparent text-zinc-500'
              }`}
            >
              {label}
            </button>
          ))}
          {GLOBAL_REGIONAL_EXCEPTIONS.map((token) => {
            const active = activeBuiltIns.has(normalizeToken(token));
            return (
              <button
                key={token}
                type="button"
                disabled={readOnly}
                onClick={() => toggleGlobalRegionExclusion(token)}
                className={`shrink-0 px-2 py-1 rounded-full text-[10px] font-mono font-bold border transition ${
                  active ? 'team-btn border-transparent' : 'bg-zinc-100 border-transparent text-zinc-500'
                }`}
              >
                {token}
              </button>
            );
          })}
        </div>
      </div>

      {/* Exact Pokémon HOME 3-Column Square Cards */}
      {filteredGroups.length === 0 ? (
        <div className="soft-card rounded-3xl p-6 text-center text-xs text-zinc-500">
          {t(
            'No hay formas que coincidan con el filtro actual.',
            'No forms match the current filter.'
          )}
        </div>
      ) : (
        <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
          {filteredGroups.map((group) => {
            const fullGroup =
              POKEMON_FORM_GROUPS.find((g) => g.dexId === group.dexId) ?? group;
            const obtainedInGroup = fullGroup.variants.filter((v) => formsObtained[v.id]).length;
            const allDone = obtainedInGroup === fullGroup.variants.length;
            const locHint = getSpeciesLocationHint(group.dexId);
            const localizedLocHint = locHint ? translateRegionalDisplay(locHint, lang) : undefined;
            const isShiny = category === 'shiny';
            // For regional groups, display the regional form sprite (Alola/Galar/Hisui/Paldea) on the card!
            const regionalVariants =
              fullGroup.kind === 'regional' ? fullGroup.variants.slice(1) : [];
            const previewVariant =
              regionalVariants.find((v) => !formsObtained[v.id]) ??
              regionalVariants[0] ??
              group.variants[0];
            const cardSprite = previewVariant
              ? getFormVariantSpriteUrl(previewVariant, group.dexId, isShiny)
              : getPokemonSpriteUrl(group.dexId, isShiny);
            const cardFallback = previewVariant
              ? getFormVariantFallbackUrl(previewVariant, group.dexId, isShiny)
              : getPokemonSpriteUrl(group.dexId, isShiny);
            const regionLabels = Array.from(
              new Set(
                regionalVariants
                  .map((v) => v.regionTag)
                  .filter((r): r is string => Boolean(r))
                  .map((r) => localizeRegionTagLabel(r, lang))
              )
            );
            const displaySpeciesName = getLocalizedSpeciesNameById(
              group.dexId,
              lang,
              group.pokemonName
            );
            return (
              <button
                key={group.dexId}
                type="button"
                aria-label={t(`Desplegar ${displaySpeciesName}`, `Open ${displaySpeciesName}`)}
                onClick={() => setSelectedDex(group.dexId)}
                className={`rounded-xl overflow-hidden border transition flex flex-col active:scale-95 ${
                  allDone
                    ? 'bg-zinc-100/75 border-zinc-200/60 opacity-60'
                    : 'bg-white border-zinc-200/90 shadow-xs'
                }`}
              >
                <div
                  className={`w-full px-2 py-1 flex items-center justify-between text-[10px] font-extrabold ${
                    !allDone ? 'team-pill-active border-b' : 'bg-zinc-200/70 text-zinc-500'
                  }`}
                >
                  <span className="font-mono">
                    {t('N.°', 'No.')} {formatHomeNumber(group.dexId)}
                  </span>
                  {allDone ? (
                    <CheckCircle2 className="w-3 h-3 text-emerald-500" />
                  ) : (
                    <span className="font-mono">
                      {obtainedInGroup}/{fullGroup.variants.length}
                    </span>
                  )}
                </div>

                <div className="w-full px-1.5 pt-2 pb-1.5 flex flex-col items-center text-center">
                  {(() => {
                    const groupUnavailableReason = getSpeciesUnavailableReason(group.dexId, category);
                    return (
                      <>
                        <img
                          src={cardSprite}
                          alt={displaySpeciesName}
                          loading="lazy"
                          className={`w-20 h-20 object-contain${
                            groupUnavailableReason ? ' grayscale opacity-55' : ''
                          }`}
                          onError={(e) => {
                            const el = e.currentTarget;
                            if (el.src !== cardFallback) el.src = cardFallback;
                          }}
                        />
                        <div className="text-[11px] font-bold truncate w-full text-zinc-900 mt-1">
                          {displaySpeciesName}
                        </div>
                        {groupUnavailableReason && (
                          <div className="mt-0.5 px-1.5 rounded-full bg-zinc-200/90 text-zinc-600 text-[8.5px] font-bold truncate max-w-full">
                            {getUnavailableBadgeLabel(groupUnavailableReason, lang)}
                          </div>
                        )}
                      </>
                    );
                  })()}
                  {regionLabels.length > 0 ? (
                    <div className="text-[9px] font-semibold team-text truncate w-full">
                      {regionLabels.join(' · ')}
                    </div>
                  ) : localizedLocHint ? (
                    <div className="text-[9px] text-zinc-500 truncate w-full">{localizedLocHint}</div>
                  ) : null}
                </div>
              </button>
            );
          })}
        </div>
      )}

      {/* Modal Sheet for Variants */}
      {activeGroup && (
        <div
          className="fixed inset-0 z-50 bg-black/60 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
          onClick={() => setSelectedDex(null)}
        >
          <div
            className="w-full max-w-lg max-h-[82vh] overflow-y-auto bg-white border border-zinc-200 rounded-3xl p-5 space-y-3 shadow-2xl"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2.5">
                <img
                  src={getPokemonSpriteUrl(activeGroup.dexId, category === 'shiny')}
                  alt={getLocalizedSpeciesNameById(activeGroup.dexId, lang, activeGroup.pokemonName)}
                  className="w-10 h-10 object-contain"
                />
                <div>
                  <h3 className="text-sm font-extrabold text-zinc-900">
                    {t('N.°', 'No.')} {formatHomeNumber(activeGroup.dexId)}{' '}
                    {getLocalizedSpeciesNameById(activeGroup.dexId, lang, activeGroup.pokemonName)}
                  </h3>
                  <p className="text-[11px] text-zinc-500">
                    {t(
                      'Toca cada forma para marcarla como obtenida',
                      'Tap each form to mark it as obtained'
                    )}
                  </p>
                </div>
              </div>
              <button
                type="button"
                onClick={() => setSelectedDex(null)}
                className="p-2 rounded-full bg-zinc-100 text-zinc-600"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <div className="grid grid-cols-3 gap-2">
              {activeGroup.variants.map((variant) => {
                const has = Boolean(formsObtained[variant.id]);
                const formLoc = getFormLocationHint(variant.id);
                const localizedFormLoc = formLoc ? translateRegionalDisplay(formLoc, lang) : undefined;
                const localizedVariantLabel = translateFormVariantLabel(
                  variant.label,
                  lang,
                  variant.id
                );
                const activeNotes = dexEntryById.get(activeGroup.dexId) ?? [];
                const hasRegionNote =
                  Boolean(variant.regionTag) &&
                  activeNotes.some(
                    (n) => normalizeToken(n) === normalizeToken(variant.regionTag!)
                  );

                return (
                  <div
                    key={variant.id}
                    className={`rounded-xl overflow-hidden border flex flex-col transition ${
                      has
                        ? 'bg-zinc-100 border-zinc-200 opacity-60'
                        : 'bg-zinc-50 border-zinc-200/90'
                    }`}
                  >
                    <button
                      type="button"
                      disabled={readOnly}
                      onClick={() =>
                        onToggleFormObtained(
                          variant.id,
                          `${activeGroup.pokemonName} (${localizedVariantLabel})`,
                          !has
                        )
                      }
                      className="p-2 w-full flex flex-col items-center text-center"
                    >
                      <div className="w-full flex justify-end">
                        {has ? (
                          <CheckCircle2 className="w-3.5 h-3.5 text-emerald-500" />
                        ) : (
                          <Circle className="w-3.5 h-3.5 text-zinc-400" />
                        )}
                      </div>
                      {(() => {
                        const variantUnavailableReason = getSpeciesUnavailableReason(
                          activeGroup.dexId,
                          category
                        );
                        return (
                          <>
                            <img
                              src={getFormVariantSpriteUrl(
                                variant,
                                activeGroup.dexId,
                                category === 'shiny'
                              )}
                              alt={`${activeGroup.pokemonName} ${localizedVariantLabel}`}
                              loading="lazy"
                              className={`w-16 h-16 object-contain my-0.5${
                                variantUnavailableReason ? ' grayscale opacity-55' : ''
                              }`}
                              onError={(e) => {
                                const el = e.currentTarget;
                                const fallback = getFormVariantFallbackUrl(
                                  variant,
                                  activeGroup.dexId,
                                  category === 'shiny'
                                );
                                const base = getPokemonSpriteUrl(
                                  activeGroup.dexId,
                                  category === 'shiny'
                                );
                                if (el.src !== fallback) {
                                  el.src = fallback;
                                } else if (el.src !== base) {
                                  el.src = base;
                                }
                              }}
                            />
                            <div className="text-[11px] font-bold leading-tight text-zinc-900 line-clamp-2">
                              {localizedVariantLabel}
                            </div>
                            {variantUnavailableReason && (
                              <div className="mt-0.5 px-1.5 rounded-full bg-zinc-200/90 text-zinc-600 text-[8.5px] font-bold truncate max-w-full">
                                {getUnavailableBadgeLabel(variantUnavailableReason, lang)}
                              </div>
                            )}
                          </>
                        );
                      })()}
                      {localizedFormLoc && (
                        <div className="mt-0.5 text-[9px] text-zinc-500 flex items-center justify-center gap-0.5 line-clamp-1">
                          <Globe className="w-2.5 h-2.5 shrink-0" />
                          <span className="truncate">{localizedFormLoc}</span>
                        </div>
                      )}
                    </button>

                    {activeGroup.kind === 'regional' && variant.regionTag && !readOnly && (
                      <button
                        type="button"
                        onClick={() =>
                          togglePerPokemonRegionNote(
                            activeGroup.dexId,
                            activeGroup.pokemonName,
                            variant.regionTag!
                          )
                        }
                        className={`mx-1.5 mb-1.5 py-0.5 rounded-full text-[10px] font-mono font-semibold border ${
                          hasRegionNote
                            ? 'team-pill-active'
                            : 'bg-white border-zinc-200 text-zinc-500'
                        }`}
                      >
                        //{variant.regionTag}
                      </button>
                    )}
                  </div>
                );
              })}
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

import React, { useEffect, useMemo, useState } from 'react';
import { Search, Plus, X, Trash2, CheckCircle2, Circle, Sparkles } from 'lucide-react';
import {
  DEFAULT_COSTUMES,
  getCostumeIconUrl,
  type CostumeItem,
  type CostumeStatus,
} from '../data/costumes';
import {
  POKEDEX_BY_ID,
  formatDexNumber,
  getLocalizedSpeciesNameById,
  getPokemonSpriteUrl,
} from '../data/pokedex';
import { normalizeToken } from '../data/vivillon';
import type { FilterCategory } from '../engine/pogoFilterEngine';
import { subscribeDataCatalogUpdates } from '../services/dataCatalogService';
import {
  getCostumeUnavailableReason,
  getUnavailableBadgeLabel,
} from '../data/availabilityCatalog';
import type { AppLanguage } from '../types/appTypes';
import { useI18n } from '../i18n/useI18n';
import {
  translateCostumeName as translateCostumeNameShared,
  translateEventText,
} from '../i18n/dynamicTranslator';

interface CostumesPanelProps {
  category: FilterCategory;
  statuses: Record<string, CostumeStatus>;
  customCostumes: CostumeItem[];
  readOnly: boolean;
  onUpdateStatus: (costumeId: string, status: CostumeStatus, label: string) => void;
  onAddCustomCostume: (item: CostumeItem) => void;
  onDeleteCustomCostume: (costumeId: string) => void;
}

interface SpeciesCostumeGroup {
  dexId: number;
  pokemonName: string;
  items: CostumeItem[];
  missingCount: number;
  unregisteredCount: number;
  obtainedCount: number;
}

function normalizeCostumeStatus(raw: CostumeStatus | undefined): 'wanted' | 'obtained' | 'unregistered' {
  if (raw === 'obtained') return 'obtained';
  if (raw === 'unregistered') return 'unregistered';
  return 'wanted';
}

function formatHomeNumber(id: number): string {
  return String(id).padStart(4, '0');
}

function toEnglishOrdinal(n: string): string {
  const num = Number(n);
  if (num % 100 >= 11 && num % 100 <= 13) return `${num}th`;
  if (num % 10 === 1) return `${num}st`;
  if (num % 10 === 2) return `${num}nd`;
  if (num % 10 === 3) return `${num}rd`;
  return `${num}th`;
}

function translateCostumeName(raw: string, lang: AppLanguage): string {
  if (lang === 'es' || !raw) return raw;
  if (lang === 'ja') return translateCostumeNameShared(raw, 'ja');
  const out = raw
    .replace(/(\d+)\.(?:º|er)(?=\s|$)/gi, (_m, n) => toEnglishOrdinal(n))
    .replace(/^Disfraz de revisor de tren$/i, 'Train Conductor Costume')
    .replace(/^Disfraz de Banette \(Mega\/Halloween\)$/i, 'Banette Costume (Mega/Halloween)')
    .replace(/^Disfraz Fiesta \/ Sushi$/i, 'Party / Sushi Costume')
    .replace(/^Disfraz de Halloween\b/i, 'Halloween Costume')
    .replace(/^Disfraz Halloween\b/i, 'Halloween Costume')
    .replace(/^Disfraz de Primavera\b/i, 'Spring Costume')
    .replace(/^Disfraz de Verano\b/i, 'Summer Costume')
    .replace(/^Disfraz Otoño\b/i, 'Fall Costume')
    .replace(/^Disfraz Wild Area\b/i, 'Wild Area Costume')
    .replace(/^Disfraz GO Fest\b/i, 'GO Fest Costume')
    .replace(/^Disfraz Fósil\b/i, 'Fossil Costume')
    .replace(/^Disfraz Especial\b/i, 'Special Costume')
    .replace(/^Disfraz de evento$/i, 'Event Costume')
    .replace(/^Disfraz (\d+(?:st|nd|rd|th) Aniversario)$/i, '$1 Costume')
    .replace(/^Disfraz de ([A-Za-z0-9'-]+)$/i, '$1 Costume')
    .replace(/\bGorro de Pikachu \/ Primavera\b/gi, 'Pikachu Visor / Spring')
    .replace(/\bGorro de Pikachu\b/gi, 'Pikachu Hat')
    .replace(/\bGorro de fiesta\b/gi, 'Party Hat')
    .replace(/\bGorro festivo\b/gi, 'Holiday Hat')
    .replace(/\bGorro de Navidad\b/gi, 'Santa Hat')
    .replace(/\bGorro navideño\b/gi, 'Holiday Hat')
    .replace(/\bGorro de invierno\b/gi, 'Winter Hat')
    .replace(/\bGorro \/ Gafas Año Nuevo\b/gi, "New Year's Hat / Glasses")
    .replace(/\bGorro chistera Año Nuevo\b/gi, "New Year's Top Hat")
    .replace(/\bGorro Año Nuevo\b/gi, "New Year's Hat")
    .replace(/\bBufanda de Shaymin\b/gi, 'Shaymin Scarf')
    .replace(/\bGorro Meloetta\b/gi, 'Meloetta Hat')
    .replace(/\bGorro de dormir\b/gi, 'Nightcap')
    .replace(/\bGorro Safari\b/gi, 'Safari Hat')
    .replace(/\bGorro de Bruno \(Hoenn\)/gi, "Brendan's Hat (Hoenn)")
    .replace(/\bPañuelo de Aura \(Hoenn\)/gi, "May's Bow (Hoenn)")
    .replace(/\bGorra de León \(Sinnoh\)/gi, "Lucas's Hat (Sinnoh)")
    .replace(/\bGorra de Maya \(Sinnoh\)/gi, "Dawn's Hat (Sinnoh)")
    .replace(/\bPañuelo de Hisui \(Chico\)/gi, 'Hisui Kerchief (Boy)')
    .replace(/\bPañuelo de Hisui \(Chica\)/gi, 'Hisui Kerchief (Girl)')
    .replace(/\bGorra de Lucho \(Teselia\)/gi, "Hilbert's Cap (Unova)")
    .replace(/\bGorra de Liza \(Teselia\)/gi, "Hilda's Cap (Unova)")
    .replace(/\bVisera de Rizzo \(Teselia\)/gi, "Nate's Visor (Unova)")
    .replace(/\bVisera de Nanci \(Teselia\)/gi, "Rosa's Visor (Unova)")
    .replace(/\bGorra de Ash\b/gi, 'Ash Hat')
    .replace(/\bGorra Fragment\b/gi, 'Fragment Hat')
    .replace(/\bGorra de Rayquaza\b/gi, 'Rayquaza Hat')
    .replace(/\bGorra de Umbreon\b/gi, 'Umbreon Hat')
    .replace(/\bGorra de Charizard\b/gi, 'Charizard Hat')
    .replace(/\bGorra de Lucario\b/gi, 'Lucario Hat')
    .replace(/\bGorra JCC Pokémon\b/gi, 'Pokémon TCG Hat')
    .replace(/\bGorra de flores \/ Fiesta\b/gi, 'Flower / Party Hat')
    .replace(/\bGorra GO Fest\b/gi, 'GO Fest Cap')
    .replace(/\bGorra especial\b/gi, 'Special Cap')
    .replace(/\bSombrero de explorador\b/gi, 'Explorer Hat')
    .replace(/\bSombrero tarta\b/gi, 'Cake Hat')
    .replace(/\bSombrero floral de primavera\b/gi, 'Spring Flower Hat')
    .replace(/\bSombrero de bruja\b/gi, 'Witch Hat')
    .replace(/\bSombrero de paja y gafas\b/gi, 'Straw Hat & Sunglasses')
    .replace(/\bSombrero de verano\b/gi, 'Summer Hat')
    .replace(/\bSombrero de cowboy\b/gi, 'Cowboy Hat')
    .replace(/\bSombrero Horizontes\b/gi, 'Horizons Hat')
    .replace(/\bGafas de aviador\b/gi, 'Aviator Goggles')
    .replace(/\bGafas de sol\b/gi, 'Sunglasses')
    .replace(/\bGafas elegantes\b/gi, 'Dapper Goggles')
    .replace(/\bMonóculo elegante\b/gi, 'Dapper Monocle')
    .replace(/\bSemana de la Moda \(Gafas y pajarita\)/gi, 'Fashion Week (Glasses & Bow Tie)')
    .replace(/\bSemana de la Moda\b/gi, 'Fashion Week')
    .replace(/\bGafas (\d{4})\b/gi, '$1 Glasses')
    .replace(/\bUniforme Béisbol\b/gi, 'Baseball Uniform')
    .replace(/\bVolador con globos\b/gi, 'Flying Balloon')
    .replace(/\bVolador globo 5\b/gi, 'Flying 5-Balloon')
    .replace(/\bVolador globos\b/gi, 'Flying Balloon')
    .replace(/\bTraje Sari \(Diwali\)/gi, 'Saree Costume (Diwali)')
    .replace(/\bTraje Kurta\b/gi, 'Kurta Costume')
    .replace(/\bTraje navideño\b/gi, 'Holiday Attire')
    .replace(/\bTraje festivo\b/gi, 'Holiday Attire')
    .replace(/\bAtuendo festivo\b/gi, 'Holiday Attire')
    .replace(/\bTraje de invierno\b/gi, 'Winter Attire')
    .replace(/\bTraje de buceo\b/gi, 'Scuba Suit')
    .replace(/\bChaqueta Universitaria\b/gi, 'Varsity Jacket')
    .replace(/\bChaqueta de cuero\b/gi, 'Studded Jacket')
    .replace(/\bPikachu Doctora\b/gi, 'Pikachu, Ph.D.')
    .replace(/\bPikachu Capitán\b/gi, "Captain's Hat Pikachu")
    .replace(/\bEstrella del Pop\b/gi, 'Pop Star')
    .replace(/\bEstrella del Rock\b/gi, 'Rock Star')
    .replace(/\bCasco espacial\b/gi, 'Space Helmet')
    .replace(/\bCorona de Luna\b/gi, 'Moon Crown')
    .replace(/\bCorona de Sol\b/gi, 'Sun Crown')
    .replace(/\bCorona de flores\b/gi, 'Flower Crown')
    .replace(/\bCorona real\b/gi, 'Crown')
    .replace(/\bCorona de amatista \/ Diamante\b/gi, 'Amethyst / Diamond Crown')
    .replace(/\bCorona de perla \/ Zafiro\b/gi, 'Pearl / Sapphire Crown')
    .replace(/\bFlores de cerezo\b/gi, 'Cherry Blossoms')
    .replace(/\bCamisa Batik\b/gi, 'Batik Shirt')
    .replace(/\bCamisa de cítricos\b/gi, 'Citrus Shirt')
    .replace(/\bCamisa Kariyushi\b/gi, 'Kariyushi Shirt')
    .replace(/\bCamiseta verde \(Safari\)/gi, 'Green T-Shirt (Safari)')
    .replace(/\bCamiseta azul \(Safari\)/gi, 'Blue T-Shirt (Safari)')
    .replace(/\bCamiseta especial\b/gi, 'Special T-Shirt')
    .replace(/\bVisera de Verano\b/gi, 'Summer Visor')
    .replace(/\bVisera especial\b/gi, 'Special Visor')
    .replace(/\bLazo Año Nuevo\b/gi, "New Year's Bow")
    .replace(/\bLazo festivo\b/gi, 'Holiday Bow')
    .replace(/\bLazo de Blanche \(Sabiduría\)/gi, "Blanche's Bow (Mystic)")
    .replace(/\bCollar de Candela \(Valor\)/gi, "Candela's Necklace (Valor)")
    .replace(/\bBrazalete de Spark \(Instinto\)/gi, "Spark's Armband (Instinct)")
    .replace(/\bBufanda solar\b/gi, 'Day Scarf')
    .replace(/\bBufanda lunar\b/gi, 'Night Scarf')
    .replace(/\bFlotador de verano\b/gi, 'Summer Swim Ring')
    .replace(/\bMoneda \/ Tesoro\b/gi, 'Coin / Treasure')
    .replace(/\bMundial Pokémon\b/gi, 'Pokémon Worlds')
    .replace(/\bMundial\b/gi, 'Worlds')
    .replace(/\bEvento Especial\b/gi, 'Special Event')
    .replace(/\bMewtwo Acorazado \(Película\)/gi, 'Armored Mewtwo (Movie)')
    .replace(/\bClon \(Película\)/gi, 'Clone (Movie)')
    .replace(/\bOscuro Apex\b/gi, 'Apex Shadow')
    .replace(/\bAniversario\b/gi, 'Anniversary')
    .replace(/\bAniv\./gi, 'Anniv.')
    .replace(/\bPrimavera\b/gi, 'Spring')
    .replace(/\bVerano\b/gi, 'Summer')
    .replace(/\bOtoño\b/gi, 'Fall')
    .replace(/\bInvierno\b/gi, 'Winter')
    .replace(/\bClásico\b/gi, 'Classic')
    .replace(/\bEstilo\b/gi, 'Style')
    .replace(/\bMalasia\b/gi, 'Malaysia')
    .replace(/\bFilipinas\b/gi, 'Philippines')
    .replace(/\bSingapur\b/gi, 'Singapore')
    .replace(/\bTaiwán\b/gi, 'Taiwan')
    .replace(/\bTailandia\b/gi, 'Thailand')
    .replace(/\(Azul\)/gi, '(Blue)')
    .replace(/\(Roj[oa]\)/gi, '(Red)')
    .replace(/\(Amarill[oa]\)/gi, '(Yellow)')
    .replace(/\(Verde\)/gi, '(Green)')
    .replace(/\(Rosa\)/gi, '(Pink)')
    .replace(/\(Normal\)/gi, '(Average)')
    .replace(/\(Pequeño\)/gi, '(Small)')
    .replace(/\(Grande\)/gi, '(Large)')
    .replace(/\(Extragrande\)/gi, '(Super)');

  return translateEventText(out, lang);
}

export const CostumesPanel: React.FC<CostumesPanelProps> = ({
  category,
  statuses,
  customCostumes,
  readOnly,
  onUpdateStatus,
  onAddCustomCostume,
  onDeleteCustomCostume,
}) => {
  const { lang, t } = useI18n();
  const [search, setSearch] = useState('');
  const [filterMode, setFilterMode] = useState<'missing' | 'unregistered' | 'all' | 'obtained'>('missing');
  const [showAdd, setShowAdd] = useState(false);
  const [newDex, setNewDex] = useState('25');
  const [newCostumeName, setNewCostumeName] = useState('');
  const [newEventHint, setNewEventHint] = useState('');
  const [selectedDex, setSelectedDex] = useState<number | null>(null);
  const [catalogTick, setCatalogTick] = useState(0);

  useEffect(() => subscribeDataCatalogUpdates(() => setCatalogTick((t) => t + 1)), []);

  const allCostumes = useMemo(() => {
    void catalogTick;
    return [...customCostumes, ...DEFAULT_COSTUMES];
  }, [customCostumes, catalogTick]);

  const counts = useMemo(() => {
    let missing = 0;
    let unregistered = 0;
    let obtained = 0;
    for (const c of allCostumes) {
      const st = normalizeCostumeStatus(statuses[c.id]);
      if (st === 'obtained') {
        obtained++;
      } else {
        missing++;
        if (st === 'unregistered') unregistered++;
      }
    }
    return { missing, unregistered, obtained };
  }, [allCostumes, statuses]);

  const totalSpeciesCount = useMemo(
    () => new Set(allCostumes.map((c) => c.dexId)).size,
    [allCostumes]
  );

  const speciesGroups = useMemo<SpeciesCostumeGroup[]>(() => {
    const q = normalizeToken(search);
    const map = new Map<number, SpeciesCostumeGroup>();

    for (const item of allCostumes) {
      const st = normalizeCostumeStatus(statuses[item.id]);
      if (filterMode === 'missing' && st === 'obtained') continue;
      if (filterMode === 'unregistered' && st !== 'unregistered') continue;
      if (filterMode === 'obtained' && st !== 'obtained') continue;

      if (q) {
        const jaSpeciesName = getLocalizedSpeciesNameById(item.dexId, 'ja', item.pokemonName);
        const matches =
          normalizeToken(item.pokemonName).includes(q) ||
          jaSpeciesName.includes(search.trim()) ||
          normalizeToken(translateEventText(item.pokemonName, 'en')).includes(q) ||
          normalizeToken(item.costumeName).includes(q) ||
          normalizeToken(translateCostumeName(item.costumeName, 'en')).includes(q) ||
          translateCostumeName(item.costumeName, 'ja').includes(search.trim()) ||
          normalizeToken(item.eventHint).includes(q) ||
          normalizeToken(translateEventText(item.eventHint, 'en')).includes(q) ||
          String(item.dexId) === q ||
          formatDexNumber(item.dexId).includes(q);
        if (!matches) continue;
      }

      let group = map.get(item.dexId);
      if (!group) {
        group = {
          dexId: item.dexId,
          pokemonName: item.pokemonName,
          items: [],
          missingCount: 0,
          unregisteredCount: 0,
          obtainedCount: 0,
        };
        map.set(item.dexId, group);
      }

      group.items.push(item);
      if (st === 'obtained') group.obtainedCount++;
      else {
        group.missingCount++;
        if (st === 'unregistered') group.unregisteredCount++;
      }
    }

    const statusRank = (id: string) => {
      const st = normalizeCostumeStatus(statuses[id]);
      if (st === 'unregistered') return 0;
      if (st === 'wanted') return 1;
      return 2;
    };

    return Array.from(map.values())
      .map((g) => ({
        ...g,
        items: [...g.items].sort((a, b) => statusRank(a.id) - statusRank(b.id)),
      }))
      .sort((a, b) => {
        const aMissing = a.missingCount > 0 ? 0 : 1;
        const bMissing = b.missingCount > 0 ? 0 : 1;
        if (aMissing !== bMissing) return aMissing - bMissing;
        return a.dexId - b.dexId;
      });
  }, [allCostumes, statuses, filterMode, search]);

  const activeGroup = useMemo(
    () =>
      selectedDex !== null
        ? speciesGroups.find((g) => g.dexId === selectedDex) ?? null
        : null,
    [selectedDex, speciesGroups]
  );

  const statusLabel: Record<'wanted' | 'obtained' | 'unregistered', string> = {
    wanted: t('Me falta', 'Missing'),
    obtained: t('Tengo', 'Have'),
    unregistered: t('Sin registrar', 'Unregistered'),
  };

  const handleCreateCustom = (e: React.FormEvent) => {
    e.preventDefault();
    if (readOnly) return;
    const dexNum = parseInt(newDex, 10);
    const costumeTrim = newCostumeName.trim();
    if (!dexNum || dexNum < 1 || dexNum > 1025 || !costumeTrim) return;
    const species = POKEDEX_BY_ID.get(dexNum);
    const item: CostumeItem = {
      id: `custom-${dexNum}-${Date.now()}`,
      dexId: dexNum,
      pokemonName: species?.name ?? `Pokémon #${dexNum}`,
      costumeName: costumeTrim,
      eventHint: newEventHint.trim() || t('Personalizado', 'Custom'),
      isCustom: true,
    };
    onAddCustomCostume(item);
    setSelectedDex(dexNum);
    setNewCostumeName('');
    setNewEventHint('');
    setShowAdd(false);
  };

  const toggleObtained = (item: CostumeItem, current: 'wanted' | 'obtained' | 'unregistered') => {
    if (readOnly) return;
    const next: 'wanted' | 'obtained' = current === 'obtained' ? 'wanted' : 'obtained';
    const displaySpecies = getLocalizedSpeciesNameById(item.dexId, lang, item.pokemonName);
    const displayCostume = translateCostumeName(item.costumeName, lang);
    onUpdateStatus(
      item.id,
      next,
      `${displaySpecies} (${displayCostume}) -> ${statusLabel[next]}`
    );
  };

  const toggleUnregistered = (item: CostumeItem, current: 'wanted' | 'obtained' | 'unregistered') => {
    if (readOnly) return;
    const next: 'wanted' | 'unregistered' = current === 'unregistered' ? 'wanted' : 'unregistered';
    const displaySpecies = getLocalizedSpeciesNameById(item.dexId, lang, item.pokemonName);
    const displayCostume = translateCostumeName(item.costumeName, lang);
    onUpdateStatus(
      item.id,
      next,
      `${displaySpecies} (${displayCostume}) -> ${statusLabel[next]}`
    );
  };

  return (
    <div className="space-y-2.5">
      {/* Unified High-Contrast Search + Filter Bar (Faltan | Sin registrar | Todos | Tengo) */}
      <div className="rounded-2xl overflow-hidden border luxury-accent-border shadow-sm bg-white">
        <div className="px-3 py-2 flex items-center gap-2 border-b border-zinc-200/80 bg-zinc-50">
          <Search className="w-4 h-4 shrink-0 text-rose-500" />
          <input
            type="text"
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            placeholder={t(
              `Buscar disfraz (${category === 'hundo' ? '100%' : 'Shinies'})...`,
              `Search costume (${category === 'hundo' ? '100%' : 'Shinies'})...`
            )}
            className="flex-1 bg-transparent text-xs font-semibold text-zinc-900 placeholder:text-zinc-500 focus:outline-none min-w-0"
          />
          {search && (
            <button
              type="button"
              onClick={() => setSearch('')}
              className="p-0.5 rounded-full bg-zinc-200 text-zinc-700"
            >
              <X className="w-3.5 h-3.5" />
            </button>
          )}
          <span className="text-[10px] font-bold text-zinc-500 shrink-0">
            {totalSpeciesCount} {t('especies', 'species')}
          </span>
          {!readOnly && (
            <button
              type="button"
              onClick={() => setShowAdd((v) => !v)}
              title={t('Añadir disfraz personalizado', 'Add custom costume')}
              className="w-6 h-6 rounded-full bg-zinc-200 text-zinc-900 flex items-center justify-center shrink-0"
            >
              <Plus className="w-3.5 h-3.5" />
            </button>
          )}
        </div>

        <div className="bg-white px-2.5 py-2 flex items-center flex-wrap gap-1.5">
          {(
            [
              ['missing', t(`Faltan (${counts.missing})`, `Missing (${counts.missing})`)],
              ['unregistered', t(`Sin registrar (${counts.unregistered})`, `Unregistered (${counts.unregistered})`)],
              ['all', t(`Todos (${allCostumes.length})`, `All (${allCostumes.length})`)],
              ['obtained', t(`Tengo (${counts.obtained})`, `Have (${counts.obtained})`)],
            ] as const
          ).map(([key, label]) => (
            <button
              key={key}
              type="button"
              onClick={() => setFilterMode(key)}
              className={`shrink-0 px-2.5 py-1 rounded-full text-[11px] font-bold border transition ${
                filterMode === key
                  ? 'team-pill-active'
                  : 'bg-zinc-100 border-transparent text-zinc-500'
              }`}
            >
              {label}
            </button>
          ))}
        </div>
      </div>

      {showAdd && !readOnly && (
        <form onSubmit={handleCreateCustom} className="soft-card rounded-2xl p-3 space-y-2">
          <div className="flex gap-2">
            <input
              type="number"
              min={1}
              max={1025}
              value={newDex}
              onChange={(e) => setNewDex(e.target.value)}
              placeholder={t('# Dex', 'Dex #')}
              className="w-20 px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900"
            />
            <input
              type="text"
              value={newCostumeName}
              onChange={(e) => setNewCostumeName(e.target.value)}
              placeholder={t('Nombre del disfraz', 'Costume name')}
              className="flex-1 px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900"
            />
          </div>
          <div className="flex gap-2">
            <input
              type="text"
              value={newEventHint}
              onChange={(e) => setNewEventHint(e.target.value)}
              placeholder={t('Evento (opcional)', 'Event (optional)')}
              className="flex-1 px-3 py-1.5 rounded-full bg-zinc-100 text-xs text-zinc-900"
            />
            <button type="submit" className="px-4 py-1.5 rounded-full team-btn font-bold text-xs">
              {t('Guardar', 'Save')}
            </button>
          </div>
        </form>
      )}

      {speciesGroups.length === 0 ? (
        <div className="soft-card rounded-3xl p-6 text-center text-xs text-zinc-500">
          {filterMode === 'unregistered'
            ? t(
                'No tienes disfraces marcados como «Sin registrar». Abre cualquier Pokémon para señalar los que te falte registrar.',
                'You have no costumes marked as "Unregistered". Open any Pokémon to flag the ones you still need to register.'
              )
            : t(
                'No hay disfraces que coincidan con el filtro actual.',
                'No costumes match the current filter.'
              )}
        </div>
      ) : (
        <div className="grid grid-cols-3 sm:grid-cols-4 md:grid-cols-5 gap-2">
          {speciesGroups.map((group) => {
            const allDone = group.missingCount === 0;
            const displaySpeciesName = getLocalizedSpeciesNameById(
              group.dexId,
              lang,
              group.pokemonName
            );
            const previewUrl =
              group.items.length === 1
                ? getCostumeIconUrl(group.items[0], category === 'shiny') ??
                  getPokemonSpriteUrl(group.dexId, category === 'shiny')
                : getPokemonSpriteUrl(group.dexId, category === 'shiny');
            const fallbackUrl = getPokemonSpriteUrl(group.dexId, category === 'shiny');

            return (
              <button
                key={group.dexId}
                type="button"
                aria-label={t(`Desplegar ${group.pokemonName}`, `Open ${displaySpeciesName}`)}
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
                    <span className="font-mono">{group.items.length}</span>
                  )}
                </div>

                <div className="w-full px-1.5 pt-2 pb-1.5 flex flex-col items-center text-center">
                  {(() => {
                    const groupUnavailableReason =
                      group.items.length > 0 &&
                      group.items.every((it) => getCostumeUnavailableReason(it, category) !== null)
                        ? getCostumeUnavailableReason(group.items[0], category)
                        : null;
                    return (
                      <>
                        <img
                          src={previewUrl}
                          alt={displaySpeciesName}
                          loading="lazy"
                          onError={(e) => {
                            const el = e.currentTarget;
                            if (el.src !== fallbackUrl) el.src = fallbackUrl;
                          }}
                          className={`w-20 h-20 object-contain${
                            groupUnavailableReason ? ' grayscale opacity-55' : ''
                          }`}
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
                  <div className="text-[9px] text-zinc-500 truncate w-full">
                    {group.unregisteredCount > 0
                      ? t(`${group.unregisteredCount} sin reg.`, `${group.unregisteredCount} unreg.`)
                      : group.items.length === 1
                        ? translateCostumeName(group.items[0].costumeName, lang)
                        : group.missingCount > 0
                          ? t(`Faltan ${group.missingCount}`, `${group.missingCount} missing`)
                          : t('Completo', 'Complete')}
                  </div>
                </div>
              </button>
            );
          })}
        </div>
      )}

      {/* Modal Sheet for Selected Species Costumes */}
      {activeGroup && (
        <div
          className="fixed inset-0 z-50 bg-black/65 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
          onClick={() => setSelectedDex(null)}
        >
          <div
            className="w-full max-w-lg max-h-[82vh] overflow-y-auto bg-white border luxury-accent-border rounded-3xl p-4 space-y-3 shadow-2xl"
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
                    {activeGroup.items.length}{' '}
                    {activeGroup.items.length === 1
                      ? t('disfraz', 'costume')
                      : t('disfraces', 'costumes')}{' '}
                    · {category === 'hundo' ? '100%' : 'Shinies'}
                  </p>
                </div>
              </div>
              <button
                type="button"
                onClick={() => setSelectedDex(null)}
                className="p-2 rounded-full bg-zinc-200 text-zinc-900"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <div className="grid grid-cols-3 gap-2">
              {activeGroup.items.map((item) => {
                const st = normalizeCostumeStatus(statuses[item.id]);
                const spriteUrl = getCostumeIconUrl(item, category === 'shiny');
                const fallbackUrl = getPokemonSpriteUrl(item.dexId, category === 'shiny');
                const displayCostume = translateCostumeName(item.costumeName, lang);
                const displaySpecies = getLocalizedSpeciesNameById(item.dexId, lang, item.pokemonName);

                return (
                  <div
                    key={item.id}
                    className={`rounded-xl border p-2 flex flex-col items-center text-center transition ${
                      st === 'obtained'
                        ? 'bg-emerald-50 border-emerald-200'
                        : st === 'unregistered'
                          ? 'bg-amber-50 border-amber-200'
                          : 'bg-zinc-50 border-zinc-200/90'
                    }`}
                  >
                    <div className="w-full flex items-center justify-between">
                      {item.isCustom && !readOnly ? (
                        <button
                          type="button"
                          onClick={() => onDeleteCustomCostume(item.id)}
                          title={t('Eliminar disfraz', 'Delete costume')}
                          className="text-zinc-400 hover:text-rose-500"
                        >
                          <Trash2 className="w-3 h-3" />
                        </button>
                      ) : (
                        <span />
                      )}
                      {st === 'obtained' ? (
                        <CheckCircle2 className="w-3.5 h-3.5 text-emerald-500" />
                      ) : st === 'unregistered' ? (
                        <Sparkles className="w-3.5 h-3.5 text-amber-500" />
                      ) : (
                        <Circle className="w-3.5 h-3.5 text-zinc-400" />
                      )}
                    </div>

                    <button
                      type="button"
                      disabled={readOnly}
                      onClick={() => toggleObtained(item, st)}
                      className="w-full flex flex-col items-center active:scale-95 transition"
                    >
                      {(() => {
                        const itemUnavailableReason = getCostumeUnavailableReason(item, category);
                        return (
                          <>
                            <img
                              src={spriteUrl ?? fallbackUrl}
                              alt={`${displaySpecies} ${displayCostume}`}
                              loading="lazy"
                              onError={(e) => {
                                const el = e.currentTarget;
                                if (el.src !== fallbackUrl) el.src = fallbackUrl;
                              }}
                              className={`w-16 h-16 object-contain my-0.5${
                                itemUnavailableReason ? ' grayscale opacity-55' : ''
                              }`}
                            />
                            <div className="text-[11px] font-bold leading-tight text-zinc-900 line-clamp-2 min-h-[26px]">
                              {displayCostume}
                            </div>
                            {itemUnavailableReason && (
                              <div className="mt-0.5 px-1.5 rounded-full bg-zinc-200/90 text-zinc-600 text-[8.5px] font-bold truncate max-w-full">
                                {getUnavailableBadgeLabel(itemUnavailableReason, lang)}
                              </div>
                            )}
                          </>
                        );
                      })()}
                    </button>

                    {!readOnly && (
                      <div className="mt-1.5 flex flex-col gap-1 w-full">
                        <button
                          type="button"
                          onClick={() => toggleObtained(item, st)}
                          className={`w-full py-1 rounded-full text-[9.5px] font-bold border ${
                            st === 'obtained'
                              ? 'bg-emerald-600 border-emerald-600 text-white'
                              : 'bg-zinc-200 border-zinc-300 text-zinc-900'
                          }`}
                        >
                          {st === 'obtained' ? t('✓ Tengo', '✓ Have') : t('Marcar tengo', 'Mark as have')}
                        </button>
                        {st !== 'obtained' && (
                          <button
                            type="button"
                            onClick={() => toggleUnregistered(item, st)}
                            className={`w-full py-0.5 rounded-full text-[9px] font-bold border ${
                              st === 'unregistered'
                                ? 'bg-amber-500/25 border-amber-500/50 text-amber-500'
                                : 'bg-white border-zinc-200 text-zinc-500'
                            }`}
                          >
                            {st === 'unregistered' ? t('★ Sin reg.', '★ Unreg.') : t('Sin reg.', 'Unreg.')}
                          </button>
                        )}
                      </div>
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

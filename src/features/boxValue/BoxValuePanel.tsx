import React, { useMemo, useState } from 'react';
import {
  Package,
  Plus,
  Minus,
  RotateCcw,
  SlidersHorizontal,
  ClipboardPaste,
  X,
} from 'lucide-react';
import { BOX_CATALOG_REVISION, DEFAULT_BOX_ITEMS } from './boxCatalog';
import {
  evaluateShopBox,
  parseBoxTextHelper,
  type BoxValuePreset,
} from './boxValueEngine';
import { useI18n } from '../../i18n/useI18n';

const BOX_ITEM_EN: Record<string, { label: string; shortLabel: string }> = {
  premium_pass: { label: 'Premium Battle Pass', shortLabel: 'Premium Pass' },
  remote_pass: { label: 'Remote Raid Pass', shortLabel: 'Remote Pass' },
  super_incubator: { label: 'Super Incubator', shortLabel: 'Super Inc.' },
  incubator: { label: 'Incubator', shortLabel: 'Incubator' },
  max_particles: { label: 'Max Particle Pack (800)', shortLabel: 'Max Particles' },
  elite_tm: { label: 'Elite TM (Fast / Charged)', shortLabel: 'Elite TM' },
  storage_upgrade: { label: 'Item Bag / Pokémon Storage (+50)', shortLabel: 'Storage +50' },
  star_piece: { label: 'Star Piece', shortLabel: 'Star Piece' },
  lucky_egg: { label: 'Lucky Egg', shortLabel: 'Lucky Egg' },
  poffin: { label: 'Poffin', shortLabel: 'Poffin' },
  rocket_radar: { label: 'Rocket Radar', shortLabel: 'Rocket Radar' },
  incense: { label: 'Incense / Lure Module', shortLabel: 'Incense/Lure' },
  filler_items: { label: 'Farmable filler (Balls / Potions / Revives)', shortLabel: 'Filler' },
};

export const BoxValuePanel: React.FC<{ onToast?: (msg: string) => void }> = ({ onToast }) => {
  const { isEn, t } = useI18n();
  const [priceInput, setPriceInput] = useState('');
  const [counts, setCounts] = useState<Record<string, number>>({});
  const [preset, setPreset] = useState<BoxValuePreset>('all');
  const [ignoreFiller, setIgnoreFiller] = useState(true);
  const [customPrices, setCustomPrices] = useState<Record<string, number>>({});
  const [valuedItems, setValuedItems] = useState<Record<string, boolean>>({});
  const [showRefModal, setShowRefModal] = useState(false);
  const [pasteText, setPasteText] = useState('');
  const [showPasteBox, setShowPasteBox] = useState(false);

  const boxPrice = Math.max(0, parseInt(priceInput, 10) || 0);

  const result = useMemo(
    () =>
      evaluateShopBox({
        boxPriceCoins: boxPrice,
        counts,
        preset,
        ignoreFarmableFiller: ignoreFiller,
        customPrices,
        valuedItemIds: valuedItems,
      }),
    [boxPrice, counts, preset, ignoreFiller, customPrices, valuedItems]
  );

  const stepItem = (id: string, delta: number) => {
    setCounts((prev) => ({
      ...prev,
      [id]: Math.max(0, (prev[id] ?? 0) + delta),
    }));
  };

  const handleApplyPaste = () => {
    const parsed = parseBoxTextHelper(pasteText);
    if (parsed.priceCoins) setPriceInput(String(parsed.priceCoins));
    if (Object.keys(parsed.counts).length > 0) {
      setCounts(parsed.counts);
      onToast?.(
        t('Objetos detectados del texto pegado', 'Items detected from pasted text')
      );
    } else {
      onToast?.(
        t('No se detectaron objetos en el texto', 'No items detected in pasted text')
      );
    }
    setShowPasteBox(false);
    setPasteText('');
  };

  const verdictDisplayLabel = !isEn
    ? result.verdictLabel
    : result.boxPriceCoins === 0 || result.totalItems === 0
    ? 'Add items & price'
    : result.verdict === 'chollo'
    ? '🔥 Great deal'
    : result.verdict === 'buena'
    ? '✅ Good deal'
    : result.verdict === 'timo'
    ? '❌ Bad deal (Rip-off)'
    : '⚖️ Fair / average';

  const verdictStyle =
    result.verdict === 'chollo'
      ? 'bg-emerald-500/20 border-emerald-500/45 text-emerald-400'
      : result.verdict === 'buena'
      ? 'bg-sky-500/20 border-sky-500/45 text-sky-300'
      : result.verdict === 'timo'
      ? 'bg-rose-500/20 border-rose-500/45 text-rose-400'
      : 'bg-amber-500/20 border-amber-500/45 text-amber-300';

  return (
    <div className="space-y-3.5">
      {/* Verdict Hero Card */}
      <div className="soft-card rounded-3xl p-4 space-y-3">
        <div className="flex items-start justify-between gap-2">
          <div className="flex items-center gap-2">
            <div className="w-9 h-9 rounded-2xl bg-amber-500/20 text-amber-400 flex items-center justify-center shrink-0">
              <Package className="w-5 h-5" />
            </div>
            <div>
              <div className="text-sm font-black text-zinc-900">
                {t('Calculadora de Cajas', 'Shop Box Calculator')}
              </div>
              <div className="text-[11px] text-zinc-500">
                {t(
                  'Valor oficial vs precio real de mercado',
                  'Official value vs real market price'
                )}
              </div>
            </div>
          </div>

          <div className="flex items-center gap-1">
            <button
              type="button"
              onClick={() => setShowPasteBox((v) => !v)}
              title={t('Pegar texto/OCR de caja', 'Paste box text/OCR')}
              aria-label={t('Pegar texto/OCR de caja', 'Paste box text/OCR')}
              className="p-2 rounded-full bg-zinc-100 text-zinc-700"
            >
              <ClipboardPaste className="w-4 h-4" />
            </button>
            <button
              type="button"
              onClick={() => setShowRefModal(true)}
              title={t('Editar precios de referencia', 'Edit reference prices')}
              aria-label={t('Editar precios de referencia', 'Edit reference prices')}
              className="p-2 rounded-full bg-zinc-100 text-zinc-700"
            >
              <SlidersHorizontal className="w-4 h-4" />
            </button>
            <button
              type="button"
              onClick={() => {
                setPriceInput('');
                setCounts({});
              }}
              title={t('Limpiar caja', 'Clear box')}
              aria-label={t('Limpiar caja', 'Clear box')}
              className="p-2 rounded-full bg-zinc-100 text-zinc-700"
            >
              <RotateCcw className="w-4 h-4" />
            </button>
          </div>
        </div>

        {/* Verdict Banner */}
        <div className={`p-3.5 rounded-2xl border space-y-1.5 ${verdictStyle}`}>
          <div className="flex items-center justify-between gap-2">
            <span data-testid="box-verdict" className="text-base font-black">
              {verdictDisplayLabel}
            </span>
            <span className="text-sm font-mono font-black">
              {result.realSavingsPct >= 0 ? '+' : ''}
              {result.realSavingsPct}% {t('real', 'net')}
            </span>
          </div>
          <div className="grid grid-cols-3 gap-2 text-[11px] font-mono pt-1">
            <div>
              <div className="opacity-70 text-[10px]">{t('PRECIO CAJA', 'BOX PRICE')}</div>
              <div className="font-bold">
                {result.boxPriceCoins} {t('PC', 'Coins')}
              </div>
            </div>
            <div>
              <div className="opacity-70 text-[10px]">{t('VALOR REAL', 'REAL VALUE')}</div>
              <div className="font-bold">
                {result.realMarketValueCoins} {t('PC', 'Coins')}
              </div>
            </div>
            <div>
              <div className="opacity-70 text-[10px]">{t('TIENDA OFICIAL', 'OFFICIAL SHOP')}</div>
              <div className="font-bold">
                {result.officialValueCoins} {t('PC', 'Coins')}
              </div>
            </div>
          </div>
          {result.costPerKeyItem.length > 0 && (
            <div className="flex flex-wrap gap-1.5 pt-1">
              {result.costPerKeyItem.map((k) => (
                <span
                  key={k.id}
                  className="px-2 py-0.5 rounded-full bg-black/20 text-[10px] font-mono font-bold"
                >
                  {isEn ? (BOX_ITEM_EN[k.id]?.shortLabel ?? k.label) : k.label}:{' '}
                  {k.effectiveCoins} {t('PC/u', 'Coins/ea')}
                </span>
              ))}
            </div>
          )}
        </div>

        {/* Price input + Preset filter */}
        <div className="grid grid-cols-2 gap-2">
          <label className="text-[11px] font-bold text-zinc-500 space-y-1">
            <span>{t('Precio de la caja (PokéMonedas)', 'Box price (PokéCoins)')}</span>
            <input
              type="number"
              min={0}
              value={priceInput}
              onChange={(e) => setPriceInput(e.target.value)}
              placeholder={t('Ej: 5425', 'e.g. 5425')}
              className="w-full px-3 py-2 rounded-2xl bg-zinc-100 text-sm font-mono font-black text-zinc-900"
            />
          </label>
          <label className="text-[11px] font-bold text-zinc-500 space-y-1">
            <span>{t('Modo de valoración', 'Valuation mode')}</span>
            <select
              value={preset}
              onChange={(e) => setPreset(e.target.value as BoxValuePreset)}
              className="w-full px-3 py-2 rounded-2xl bg-zinc-100 text-xs font-bold text-zinc-900"
            >
              <option value="all">{t('Todo lo útil', 'All useful items')}</option>
              <option value="passes_only">{t('Solo Pases', 'Passes only')}</option>
              <option value="incubators_only">{t('Solo Incubadoras', 'Incubators only')}</option>
              <option value="custom">{t('Personalizado', 'Custom')}</option>
            </select>
          </label>
        </div>

        <label className="flex items-center justify-between px-3 py-2 rounded-2xl bg-zinc-100/75 text-xs font-semibold text-zinc-800 cursor-pointer">
          <span>
            {t(
              'Ignorar relleno farmeable (0 monedas a Balls/Pociones)',
              'Ignore farmable filler (0 coins for Balls/Potions)'
            )}
          </span>
          <input
            type="checkbox"
            checked={ignoreFiller}
            onChange={(e) => setIgnoreFiller(e.target.checked)}
            className="w-4 h-4 accent-[var(--team-accent)]"
          />
        </label>

        {showPasteBox && (
          <div className="p-3 rounded-2xl bg-zinc-100/80 space-y-2">
            <textarea
              rows={3}
              value={pasteText}
              onChange={(e) => setPasteText(e.target.value)}
              placeholder={t(
                'Pega texto o captura OCR, ej: 5425 monedas, 99 pases premium, 2 superincubadoras...',
                'Paste text or OCR capture, e.g. 5425 coins, 99 premium passes, 2 super incubators...'
              )}
              className="w-full p-2.5 rounded-xl bg-white border border-zinc-200 text-xs text-zinc-900"
            />
            <button
              type="button"
              onClick={handleApplyPaste}
              className="w-full py-2 rounded-full team-btn text-xs font-bold"
            >
              {t('Extraer objetos y precio', 'Extract items & price')}
            </button>
          </div>
        )}
      </div>

      {/* Item Quantity Counters */}
      <div className="soft-card rounded-3xl p-4 space-y-2">
        <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500">
          {t('Objetos incluidos en la caja', 'Items included in box')}
        </div>
        <div className="space-y-1.5">
          {DEFAULT_BOX_ITEMS.map((item) => {
            const qty = counts[item.id] ?? 0;
            const unitVal = customPrices[item.id] ?? item.marketCoins;
            const itemLabel = isEn ? (BOX_ITEM_EN[item.id]?.label ?? item.label) : item.label;
            const itemShortLabel = isEn
              ? (BOX_ITEM_EN[item.id]?.shortLabel ?? item.shortLabel)
              : item.shortLabel;
            return (
              <div
                key={item.id}
                className={`px-3 py-2 rounded-2xl border flex items-center justify-between gap-2 ${
                  qty > 0 ? 'team-pill-active' : 'bg-zinc-50 border-zinc-200/70'
                }`}
              >
                <div className="min-w-0 flex-1 flex items-center gap-2">
                  {preset === 'custom' && (
                    <input
                      type="checkbox"
                      checked={valuedItems[item.id] !== false}
                      onChange={(e) =>
                        setValuedItems((prev) => ({ ...prev, [item.id]: e.target.checked }))
                      }
                      className="w-4 h-4 accent-[var(--team-accent)] shrink-0"
                    />
                  )}
                  <div className="min-w-0">
                    <div className="text-xs font-extrabold text-zinc-900 truncate">
                      {itemLabel}
                    </div>
                    <div className="text-[10px] font-mono text-zinc-500">
                      {t('Real', 'Market')}: {unitVal} {t('PC', 'Coins')} ·{' '}
                      {t('Oficial', 'Official')}: {item.officialCoins} {t('PC', 'Coins')}
                    </div>
                  </div>
                </div>

                <div className="flex items-center gap-1 shrink-0">
                  <button
                    type="button"
                    aria-label={t(`Restar ${item.shortLabel}`, `Decrease ${itemShortLabel}`)}
                    onClick={() => stepItem(item.id, -1)}
                    className="w-7 h-7 rounded-full bg-zinc-200 text-zinc-800 flex items-center justify-center"
                  >
                    <Minus className="w-3.5 h-3.5" />
                  </button>
                  <input
                    type="number"
                    min={0}
                    max={999}
                    aria-label={t(`Cantidad ${item.shortLabel}`, `Quantity ${itemShortLabel}`)}
                    value={qty}
                    onChange={(e) =>
                      setCounts((prev) => ({
                        ...prev,
                        [item.id]: Math.max(0, parseInt(e.target.value, 10) || 0),
                      }))
                    }
                    className="w-11 text-center text-xs font-mono font-black bg-transparent text-zinc-900"
                  />
                  <button
                    type="button"
                    aria-label={t(`Sumar ${item.shortLabel}`, `Increase ${itemShortLabel}`)}
                    onClick={() => stepItem(item.id, 1)}
                    className="w-7 h-7 rounded-full team-btn flex items-center justify-center"
                  >
                    <Plus className="w-3.5 h-3.5" />
                  </button>
                </div>
              </div>
            );
          })}
        </div>
      </div>

      {/* Editable Reference Prices Modal */}
      {showRefModal && (
        <div
          role="dialog"
          className="fixed inset-0 z-50 bg-black/60 backdrop-blur-xs flex items-end sm:items-center justify-center p-3"
          onClick={() => setShowRefModal(false)}
        >
          <div
            className="w-full max-w-md max-h-[82vh] overflow-y-auto soft-card rounded-3xl p-5 space-y-3"
            onClick={(e) => e.stopPropagation()}
          >
            <div className="flex items-center justify-between">
              <div>
                <h3 className="text-sm font-black text-zinc-900">
                  {t('Precios de referencia (PC/unidad)', 'Reference prices (Coins/unit)')}
                </h3>
                <p className="text-[11px] text-zinc-500">
                  {t('Última revisión base:', 'Last base revision:')} {BOX_CATALOG_REVISION}
                </p>
              </div>
              <button
                type="button"
                aria-label={t('Cerrar tabla de referencia', 'Close reference table')}
                onClick={() => setShowRefModal(false)}
                className="p-2 rounded-full bg-zinc-100 text-zinc-600"
              >
                <X className="w-4 h-4" />
              </button>
            </div>

            <div className="space-y-1.5">
              {DEFAULT_BOX_ITEMS.map((item) => (
                <div
                  key={item.id}
                  className="flex items-center justify-between gap-2 text-xs px-3 py-1.5 rounded-xl bg-zinc-100/75"
                >
                  <span className="font-semibold text-zinc-800 truncate">
                    {isEn ? (BOX_ITEM_EN[item.id]?.shortLabel ?? item.shortLabel) : item.shortLabel}
                  </span>
                  <input
                    type="number"
                    min={0}
                    step={0.5}
                    value={customPrices[item.id] ?? item.marketCoins}
                    onChange={(e) =>
                      setCustomPrices((prev) => ({
                        ...prev,
                        [item.id]: Math.max(0, Number(e.target.value) || 0),
                      }))
                    }
                    className="w-20 px-2 py-1 rounded-lg bg-white text-right font-mono font-bold text-zinc-900"
                  />
                </div>
              ))}
            </div>

            <button
              type="button"
              onClick={() => {
                setCustomPrices({});
                onToast?.(
                  t('Precios de referencia restaurados', 'Reference prices restored')
                );
              }}
              className="w-full py-2 rounded-full bg-zinc-100 text-xs font-bold text-zinc-700"
            >
              {t('Restaurar precios históricos', 'Restore historical prices')}
            </button>
          </div>
        </div>
      )}
    </div>
  );
};

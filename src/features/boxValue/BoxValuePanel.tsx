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

export const BoxValuePanel: React.FC<{ onToast?: (msg: string) => void }> = ({ onToast }) => {
  const [priceInput, setPriceInput] = useState('5425');
  const [counts, setCounts] = useState<Record<string, number>>({
    premium_pass: 99,
    super_incubator: 2,
    lucky_egg: 2,
  });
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
      onToast?.('Objetos detectados del texto pegado');
    } else {
      onToast?.('No se detectaron objetos en el texto');
    }
    setShowPasteBox(false);
    setPasteText('');
  };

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
              <div className="text-sm font-black text-zinc-900">Calculadora de Cajas</div>
              <div className="text-[11px] text-zinc-500">
                Valor oficial vs precio real de mercado
              </div>
            </div>
          </div>

          <div className="flex items-center gap-1">
            <button
              type="button"
              onClick={() => setShowPasteBox((v) => !v)}
              title="Pegar texto/OCR de caja"
              className="p-2 rounded-full bg-zinc-100 text-zinc-700"
            >
              <ClipboardPaste className="w-4 h-4" />
            </button>
            <button
              type="button"
              onClick={() => setShowRefModal(true)}
              title="Editar precios de referencia"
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
              title="Limpiar caja"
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
              {result.verdictLabel}
            </span>
            <span className="text-sm font-mono font-black">
              {result.realSavingsPct >= 0 ? '+' : ''}
              {result.realSavingsPct}% real
            </span>
          </div>
          <div className="grid grid-cols-3 gap-2 text-[11px] font-mono pt-1">
            <div>
              <div className="opacity-70 text-[10px]">PRECIO CAJA</div>
              <div className="font-bold">{result.boxPriceCoins} PC</div>
            </div>
            <div>
              <div className="opacity-70 text-[10px]">VALOR REAL</div>
              <div className="font-bold">{result.realMarketValueCoins} PC</div>
            </div>
            <div>
              <div className="opacity-70 text-[10px]">TIENDA OFICIAL</div>
              <div className="font-bold">{result.officialValueCoins} PC</div>
            </div>
          </div>
          {result.costPerKeyItem.length > 0 && (
            <div className="flex flex-wrap gap-1.5 pt-1">
              {result.costPerKeyItem.map((k) => (
                <span
                  key={k.id}
                  className="px-2 py-0.5 rounded-full bg-black/20 text-[10px] font-mono font-bold"
                >
                  {k.label}: {k.effectiveCoins} PC/u
                </span>
              ))}
            </div>
          )}
        </div>

        {/* Price input + Preset filter */}
        <div className="grid grid-cols-2 gap-2">
          <label className="text-[11px] font-bold text-zinc-500 space-y-1">
            <span>Precio de la caja (PokéMonedas)</span>
            <input
              type="number"
              min={0}
              value={priceInput}
              onChange={(e) => setPriceInput(e.target.value)}
              placeholder="Ej: 5425"
              className="w-full px-3 py-2 rounded-2xl bg-zinc-100 text-sm font-mono font-black text-zinc-900"
            />
          </label>
          <label className="text-[11px] font-bold text-zinc-500 space-y-1">
            <span>Modo de valoración</span>
            <select
              value={preset}
              onChange={(e) => setPreset(e.target.value as BoxValuePreset)}
              className="w-full px-3 py-2 rounded-2xl bg-zinc-100 text-xs font-bold text-zinc-900"
            >
              <option value="all">Todo lo útil</option>
              <option value="passes_only">Solo Pases</option>
              <option value="incubators_only">Solo Incubadoras</option>
              <option value="custom">Personalizado</option>
            </select>
          </label>
        </div>

        <label className="flex items-center justify-between px-3 py-2 rounded-2xl bg-zinc-100/75 text-xs font-semibold text-zinc-800 cursor-pointer">
          <span>Ignorar relleno farmeable (0 monedas a Balls/Pociones)</span>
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
              placeholder="Pega texto o captura OCR, ej: 5425 monedas, 99 pases premium, 2 superincubadoras..."
              className="w-full p-2.5 rounded-xl bg-white border border-zinc-200 text-xs text-zinc-900"
            />
            <button
              type="button"
              onClick={handleApplyPaste}
              className="w-full py-2 rounded-full team-btn text-xs font-bold"
            >
              Extraer objetos y precio
            </button>
          </div>
        )}
      </div>

      {/* Item Quantity Counters */}
      <div className="soft-card rounded-3xl p-4 space-y-2">
        <div className="text-[11px] font-extrabold uppercase tracking-wider text-zinc-500">
          Objetos incluidos en la caja
        </div>
        <div className="space-y-1.5">
          {DEFAULT_BOX_ITEMS.map((item) => {
            const qty = counts[item.id] ?? 0;
            const unitVal = customPrices[item.id] ?? item.marketCoins;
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
                      {item.label}
                    </div>
                    <div className="text-[10px] font-mono text-zinc-500">
                      Real: {unitVal} PC · Oficial: {item.officialCoins} PC
                    </div>
                  </div>
                </div>

                <div className="flex items-center gap-1 shrink-0">
                  <button
                    type="button"
                    aria-label={`Restar ${item.shortLabel}`}
                    onClick={() => stepItem(item.id, -1)}
                    className="w-7 h-7 rounded-full bg-zinc-200 text-zinc-800 flex items-center justify-center"
                  >
                    <Minus className="w-3.5 h-3.5" />
                  </button>
                  <input
                    type="number"
                    min={0}
                    max={999}
                    aria-label={`Cantidad ${item.shortLabel}`}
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
                    aria-label={`Sumar ${item.shortLabel}`}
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
                  Precios de referencia (PC/unidad)
                </h3>
                <p className="text-[11px] text-zinc-500">
                  Última revisión base: {BOX_CATALOG_REVISION}
                </p>
              </div>
              <button
                type="button"
                aria-label="Cerrar tabla de referencia"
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
                  <span className="font-semibold text-zinc-800 truncate">{item.shortLabel}</span>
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
                onToast?.('Precios de referencia restaurados');
              }}
              className="w-full py-2 rounded-full bg-zinc-100 text-xs font-bold text-zinc-700"
            >
              Restaurar precios históricos
            </button>
          </div>
        </div>
      )}
    </div>
  );
};

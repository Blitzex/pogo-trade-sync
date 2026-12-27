import { describe, it, expect, beforeEach } from 'vitest';
import { render, screen, fireEvent, waitFor, act } from '@testing-library/react';
import App from '../src/App';
import { loadPersistedState, parseAndValidateBackup } from '../src/services/storageService';
import { parsePogoFilter, serializePogoFilter } from '../src/engine/pogoFilterEngine';
import { decodeRoomInviteCode } from '../src/sync/syncEngine';
import {
  DEFAULT_COMPETITION_RULES,
  computePlayerTotals,
} from '../src/data/competitionTemplates';
import { ShowcasePanel } from '../src/components/ShowcasePanel';
import { IvScannerPanel } from '../src/components/IvScannerPanel';
import { DEFAULT_IV_RENAME_RULES } from '../src/engine/ivRenameEngine';
import { DEFAULT_COSTUMES } from '../src/data/costumes';

describe('Comprehensive Error Handling, Edge Cases & Back Navigation', () => {
  beforeEach(() => {
    window.localStorage.clear();
  });

  it('recovers cleanly from corrupted localStorage JSON without crashing', async () => {
    window.localStorage.setItem('pogo_trade_sync_state_v1', '{INVALID_JSON:::[[');
    const loaded = await loadPersistedState();
    expect(loaded.activeProfile).toBeNull();
    expect(loaded.myHundo.filter.dexEntries).toEqual([]);
    expect(loaded.competition).toBeDefined();
    expect(loaded.competition?.rules.length).toBeGreaterThan(10);
  });

  it('handles malformed, empty, duplicate, and huge Pokémon GO search filters safely', () => {
    expect(parsePogoFilter('').config.dexEntries).toEqual([]);
    expect(parsePogoFilter('   &&&,,,///!!!   ').config.dexEntries).toEqual([]);

    const noisy = '025,25,0025,99999,-5,abc,//nota,150,150&!4*&!variocolor&!4*';
    const parsed = parsePogoFilter(noisy);
    const ids = parsed.config.dexEntries.map((d) => d.dexId);
    expect(ids).toEqual([25, 150]);
    const serialized = serializePogoFilter(parsed.config);
    expect(serialized).toContain('025');
    expect(serialized).toContain('150');
    expect(serialized).toContain('!4*');
  });

  it('rejects corrupt backup JSON and invalid room invite codes gracefully', () => {
    expect(parseAndValidateBackup('not json').ok).toBe(false);
    expect(parseAndValidateBackup('{}').ok).toBe(false);
    expect(decodeRoomInviteCode('').ok).toBe(false);
    expect(decodeRoomInviteCode('AB').ok).toBe(false);
    expect(decodeRoomInviteCode('POGO-SYNC:not-valid-base64!!!').ok).toBe(false);
  });

  it('guarantees zero unreleased ONE_YEAR_ANNIVERSARY placeholders on Mewtwo/Lugia and no Arceus Flying bug', () => {
    const mewtwoCostumes = DEFAULT_COSTUMES.filter((c) => c.dexId === 150);
    const lugiaCostumes = DEFAULT_COSTUMES.filter((c) => c.dexId === 249);
    const arceusCostumes = DEFAULT_COSTUMES.filter((c) => c.dexId === 493);

    expect(mewtwoCostumes.some((c) => c.costumeName.toLowerCase().includes('one year'))).toBe(false);
    expect(mewtwoCostumes.some((c) => c.costumeName.includes('Acorazado'))).toBe(true);
    expect(lugiaCostumes.some((c) => c.costumeName.toLowerCase().includes('one year'))).toBe(false);
    expect(arceusCostumes).toHaveLength(0);
  });

  it('starts ShowcasePanel and CalcyPanel completely empty with zero Garchomp defaults', () => {
    const { unmount } = render(<ShowcasePanel />);
    expect(screen.getByTestId('showcase-points-output').textContent).toContain('—');
    expect(screen.queryByText(/Garchomp/i)).not.toBeInTheDocument();
    unmount();

    render(
      <IvScannerPanel
        rules={DEFAULT_IV_RENAME_RULES}
        team="valor"
        onUpdateRules={() => {}}
        onToast={() => {}}
      />
    );
    expect(screen.getByTestId('generated-nickname').textContent).toBe('—');
    expect(screen.getByLabelText('Pokémon')).toHaveValue('');
  });

  it('handles negative Competition totals cleanly (e.g. only CD Shinies caught)', () => {
    const totals = computePlayerTotals(
      { day1: { cd_shiny: 4 }, day2: { cd_shiny: 2, shiny: 1 } },
      DEFAULT_COMPETITION_RULES
    );
    expect(totals.day1).toBe(-8);
    expect(totals.day2).toBe(-3);
    expect(totals.total).toBe(-11);
  });

  it('navigates back through previous menus via window.__pogoHandleBack before allowing app exit', async () => {
    render(<App />);
    fireEvent.change(await screen.findByLabelText(/Nombre de entrenador/i), {
      target: { value: 'EntrenadorTest' },
    });
    fireEvent.change(screen.getByLabelText(/Contraseña privada/i), {
      target: { value: 'ClaveTest2026' },
    });
    fireEvent.click(screen.getByRole('button', { name: /Crear cuenta y entrar como EntrenadorTest/i }));
    const saveTestBtn = await screen.findByRole('button', { name: /Guardar y entrar a Inicio/i });
    fireEvent.change(screen.getByPlaceholderText(/Ej\. 50/i), { target: { value: '45' } });
    fireEvent.click(saveTestBtn);
    await waitFor(() =>
      expect(screen.getAllByText(/@EntrenadorTest/i).length).toBeGreaterThan(0)
    );

    // Dismiss 1st-visit Home tutorial cleanly once lazy chunk resolves
    const dismissTutorialIfOpen = async () => {
      const closeBtn = await screen
        .findByRole('button', { name: /Cerrar tutorial/i }, { timeout: 3000 })
        .catch(() => null);
      if (closeBtn) {
        fireEvent.click(closeBtn);
        const confirmYes = await screen.findByRole('button', { name: /Sí, cerrar/i });
        fireEvent.click(confirmYes);
        await waitFor(() =>
          expect(screen.queryByRole('button', { name: /Cerrar tutorial/i })).not.toBeInTheDocument()
        );
      }
    };
    await dismissTutorialIfOpen();

    const win = window as unknown as { __pogoHandleBack?: () => boolean };
    expect(typeof win.__pogoHandleBack).toBe('function');

    // At Home with no modals -> returns false (so native Android handles double-back-to-exit)
    expect(win.__pogoHandleBack!()).toBe(false);

    // Navigate Home -> Pokédex y Código hub -> Pokédex -> Quick Menu
    fireEvent.click(screen.getByRole('button', { name: /Pokédex y Código/i }));
    await dismissTutorialIfOpen();
    fireEvent.click(await screen.findByRole('button', { name: /^Pokédex/i }));
    await waitFor(() => expect(screen.getByText('Generaciones')).toBeInTheDocument());
    await dismissTutorialIfOpen();

    fireEvent.click(screen.getByRole('button', { name: /Abrir menú rápido/i }));
    expect(await screen.findByText(/Menú rápido/i)).toBeInTheDocument();

    // Back #1 closes Quick Menu (stays in Pokédex)
    let handled = false;
    act(() => {
      handled = win.__pogoHandleBack!();
    });
    expect(handled).toBe(true);
    await waitFor(() => expect(screen.queryByText(/Menú rápido/i)).not.toBeInTheDocument());

    // Back #2 returns from Pokédex -> Pokédex y Código hub
    act(() => {
      handled = win.__pogoHandleBack!();
    });
    expect(handled).toBe(true);
    await waitFor(() => expect(screen.getByRole('button', { name: /Vivillon/i })).toBeInTheDocument());

    // Back #3 returns from Pokédex y Código hub -> Inicio
    act(() => {
      handled = win.__pogoHandleBack!();
    });
    expect(handled).toBe(true);
    await waitFor(() =>
      expect(screen.getAllByText(/@EntrenadorTest/i).length).toBeGreaterThan(0)
    );

    // Back #4 at Inicio -> returns false
    act(() => {
      handled = win.__pogoHandleBack!();
    });
    expect(handled).toBe(false);
  });
});

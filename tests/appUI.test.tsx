import { describe, it, expect, beforeEach } from 'vitest';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import App from '../src/App';

describe('PoGO Trade Sync — Full Mobile UI Flow', () => {
  beforeEach(() => {
    window.localStorage.clear();
  });

  it('starts a new friend with an EMPTY list (0 Pokémon) by default instead of Blitzex list', async () => {
    render(<App />);

    expect(await screen.findByText('TradeSync PG')).toBeInTheDocument();

    const usernameInput = screen.getByLabelText(/Nombre de entrenador/i);
    expect(usernameInput).toHaveValue('');
    fireEvent.change(usernameInput, { target: { value: 'ElSirEscopeta' } });

    // Default initial list mode is "Empezar vacía" -> enters with 0 Pokémon
    fireEvent.click(screen.getByRole('button', { name: /Crear sala y entrar como ElSirEscopeta/i }));

    await waitFor(() => {
      expect(screen.getByText(/Mi lista \(ElSirEscopeta\)/i)).toBeInTheDocument();
    });
    expect(screen.getByText(/Código Pokémon GO \(0 Pokémon\)/i)).toBeInTheDocument();
    expect(screen.getByText(/Tu lista está vacía \(0 Pokémon\)/i)).toBeInTheDocument();

    // Already logged in -> clearly labeled "Pegar" button imports custom Pokémon GO code in 1 tap
    fireEvent.click(screen.getByRole('button', { name: /Pegar mi código personalizado de Pokémon GO/i }));
    const modalInput = await screen.findByPlaceholderText(/026,060,083/i);
    fireEvent.change(modalInput, { target: { value: '025,133,143&!4*&!variocolor' } });
    expect(screen.getByText(/3 Pokémon/i)).toBeInTheDocument();
    fireEvent.click(screen.getByRole('button', { name: /Guardar código en Cienes/i }));

    await waitFor(() => {
      expect(screen.getByText(/Código Pokémon GO \(3 Pokémon\)/i)).toBeInTheDocument();
    });
  });

  it('allows pasting an initial Pokémon GO filter on login, toggling Vivillon Floral, managing costumes, switching to Shinies, and Undo', async () => {
    render(<App />);

    expect(await screen.findByText('TradeSync PG')).toBeInTheDocument();

    fireEvent.change(screen.getByLabelText(/Nombre de entrenador/i), {
      target: { value: 'TrainerUno' },
    });

    // Choose "Pegar mi código" and paste custom code
    fireEvent.click(screen.getByRole('button', { name: /Pegar mi código/i }));
    const codeBox = screen.getByPlaceholderText(/Pega aquí tu código actual/i);
    fireEvent.change(codeBox, {
      target: { value: '026,083,//kanto,664,665,666&!4*&!variocolor&!Taiga' },
    });
    expect(screen.getByText(/Detectados 5 Pokémon/i)).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /Crear sala y entrar como TrainerUno/i }));

    await waitFor(() => {
      expect(screen.getByText(/Mi lista \(TrainerUno\)/i)).toBeInTheDocument();
    });
    expect(screen.getByText(/Código Pokémon GO \(5 Pokémon\)/i)).toBeInTheDocument();

    // Go to Vivillon via "Pokédex y Código" core hub -> Vivillon and mark Floral as obtained
    fireEvent.click(screen.getByRole('button', { name: /Pokédex y Código/i }));
    fireEvent.click(await screen.findByRole('button', { name: /Vivillon/i }));
    const floralBtn = await screen.findByRole('button', { name: /Floral/i });
    fireEvent.click(floralBtn);

    await waitFor(() => {
      expect(screen.getByText(/!Taiga&!Floral/)).toBeInTheDocument();
    });

    // Test Undo reverts `!Floral`
    fireEvent.click(screen.getByTitle(/Deshacer último cambio/i));
    await waitFor(() => {
      expect(screen.queryByText(/!Taiga&!Floral/)).not.toBeInTheDocument();
    });

    // Open Pokémon HOME quick menu and go to Disfraces (131 species, 332 costumes)
    fireEvent.click(screen.getByRole('button', { name: /Abrir menú rápido/i }));
    fireEvent.click(await screen.findByRole('button', { name: 'Disfraces' }));
    expect(await screen.findByText(/131 especies/i)).toBeInTheDocument();
    expect(screen.getAllByText('Pikachu').length).toBe(1);
    expect(screen.getAllByText('Snorlax').length).toBe(1);

    // Open Snorlax modal sheet -> shows all 3 Snorlax costumes
    fireEvent.click(screen.getByRole('button', { name: /Desplegar Snorlax/i }));
    expect(await screen.findByText('Chaqueta de cuero')).toBeInTheDocument();
    expect(screen.getByText('Sombrero de cowboy')).toBeInTheDocument();
    expect(screen.getByText('Gorro de dormir')).toBeInTheDocument();

    const noQuieroButtons = screen.getAllByRole('button', { name: 'No quiero' });
    fireEvent.click(noQuieroButtons[0]);
    expect(screen.getByText(/No quiero \(1\)/i)).toBeInTheDocument();

    // Switch to Shinies category -> starts clean with 0 Pokémon and independent costume statuses
    fireEvent.click(screen.getByRole('button', { name: 'Shinies' }));
    expect(await screen.findByText(/Disfraces \(Shinies\)/i)).toBeInTheDocument();
    expect(screen.getByText(/No quiero \(0\)/i)).toBeInTheDocument();
    expect(screen.getByText(/Código Pokémon GO \(0 Pokémon\)/i)).toBeInTheDocument();
  });

  it('supports collapsible Pokédex generations, missing-first order in Unown/Vivillon, and Limpiar Inventario inside Pokédex y Código', async () => {
    render(<App />);
    expect(await screen.findByText('TradeSync PG')).toBeInTheDocument();

    fireEvent.change(screen.getByLabelText(/Nombre de entrenador/i), {
      target: { value: 'TrainerGen' },
    });
    fireEvent.click(screen.getByRole('button', { name: /Pegar mi código/i }));
    fireEvent.change(screen.getByPlaceholderText(/Pega aquí tu código actual/i), {
      target: { value: '026,//alola,152&!4*&!Taiga' },
    });
    fireEvent.click(screen.getByRole('button', { name: /Crear sala y entrar como TrainerGen/i }));
    await waitFor(() => {
      expect(screen.getByText(/Mi lista \(TrainerGen\)/i)).toBeInTheDocument();
    });

    // Home promotes Cajas Tienda directly (no Bolsa y Tienda hub)
    expect(screen.getByRole('button', { name: /Cajas Tienda/i })).toBeInTheDocument();
    expect(screen.queryByRole('button', { name: /Bolsa y Tienda/i })).not.toBeInTheDocument();

    // Limpiar Inventario lives inside Pokédex y Código
    fireEvent.click(screen.getByRole('button', { name: /Pokédex y Código/i }));
    fireEvent.click(await screen.findByRole('button', { name: /Limpiar Inventario/i }));
    expect(await screen.findByText(/Limpiar Inventario Pokémon/i)).toBeInTheDocument();

    // Back returns to Pokédex y Código hub
    fireEvent.click(screen.getByRole('button', { name: /Pokédex y Código/i }));

    // Open Pokédex -> Generaciones collapsible accordions + regional Alola Raichu sprite
    fireEvent.click(await screen.findByRole('button', { name: /^Pokédex/i }));
    fireEvent.click(await screen.findByRole('button', { name: 'Generaciones' }));

    const gen1Btn = await screen.findByRole('button', { name: /Gen 1 · Kanto/i });
    const gen2Btn = screen.getByRole('button', { name: /Gen 2 · Johto/i });
    expect(gen1Btn).toHaveAttribute('aria-expanded', 'true');
    expect(gen2Btn).toHaveAttribute('aria-expanded', 'false');

    // Gen 1 expanded shows Raichu with its Alolan sprite (10100.png)
    const raichuImg = screen.getByAltText('Raichu') as HTMLImageElement;
    expect(raichuImg.src).toContain('/pokemon/10100.png');

    // Collapse Gen 1 & expand Gen 2 -> Chikorita appears, Raichu collapses
    fireEvent.click(gen1Btn);
    expect(gen1Btn).toHaveAttribute('aria-expanded', 'false');
    expect(screen.queryByAltText('Raichu')).not.toBeInTheDocument();

    fireEvent.click(gen2Btn);
    expect(gen2Btn).toHaveAttribute('aria-expanded', 'true');
    expect(screen.getByAltText('Chikorita')).toBeInTheDocument();

    // Back -> Unown: "Faltan" pill comes FIRST and defaults to missing items
    fireEvent.click(screen.getByRole('button', { name: /Pokédex y Código/i }));
    fireEvent.click(await screen.findByRole('button', { name: /Unown/i }));
    const unownFaltanBtn = await screen.findByRole('button', { name: /Faltan \(28\)/i });
    expect(unownFaltanBtn.className).toContain('team-pill-active');
  });
});

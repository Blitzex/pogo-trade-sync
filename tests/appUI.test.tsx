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
    fireEvent.change(usernameInput, { target: { value: 'TrainerCero' } });
    fireEvent.change(screen.getByLabelText(/Contraseña privada/i), {
      target: { value: 'ClaveTest2026' },
    });

    // Default initial list mode is "Empezar vacía" -> opens mandatory first-time Profile Setup before Home
    fireEvent.click(screen.getByRole('button', { name: /Crear cuenta y entrar como TrainerCero/i }));

    // Complete post-registration profile setup first (entering real trainer level) -> then land on Home
    const saveInitialProfile = await screen.findByRole('button', {
      name: /Guardar y entrar a Inicio/i,
    });
    fireEvent.change(screen.getByPlaceholderText(/Ej\. 50/i), { target: { value: '45' } });
    fireEvent.click(saveInitialProfile);

    await waitFor(() => {
      expect(screen.getByText(/@TrainerCero/i)).toBeInTheDocument();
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
    fireEvent.change(screen.getByLabelText(/Contraseña privada/i), {
      target: { value: 'ClaveTest2026' },
    });

    // Choose "Pegar mi código" and paste custom code
    fireEvent.click(screen.getByRole('button', { name: /Pegar mi código/i }));
    const codeBox = screen.getByPlaceholderText(/Pega aquí tu código actual/i);
    fireEvent.change(codeBox, {
      target: { value: '026,083,//kanto,664,665,666&!4*&!variocolor&!Taiga' },
    });
    expect(screen.getByText(/Detectados 5 Pokémon/i)).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /Crear cuenta y entrar como TrainerUno/i }));
    const saveUnoBtn = await screen.findByRole('button', { name: /Guardar y entrar a Inicio/i });
    fireEvent.change(screen.getByPlaceholderText(/Ej\. 50/i), { target: { value: '46' } });
    fireEvent.click(saveUnoBtn);

    await waitFor(() => {
      expect(screen.getByText(/@TrainerUno/i)).toBeInTheDocument();
    });
    expect(screen.getByText(/Código Pokémon GO \(5 Pokémon\)/i)).toBeInTheDocument();

    // Go to Vivillon via "Pokédex y Código" core hub -> Vivillon and mark Floral as obtained
    fireEvent.click(screen.getByRole('button', { name: /Códigos de búsqueda/i }));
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
    expect(await screen.findByText(/134 especies/i)).toBeInTheDocument();
    expect(screen.getAllByText('Pikachu').length).toBe(1);
    expect(screen.getAllByText('Snorlax').length).toBe(1);

    // Open Snorlax modal sheet -> shows all 3 Snorlax costumes
    fireEvent.click(screen.getByRole('button', { name: /Desplegar Snorlax/i }));
    expect(await screen.findByText('Chaqueta de cuero')).toBeInTheDocument();
    expect(screen.getByText('Sombrero de cowboy')).toBeInTheDocument();
    expect(screen.getByText('Gorro de dormir')).toBeInTheDocument();

    const sinRegButtons = screen.getAllByRole('button', { name: /Sin reg\./i });
    fireEvent.click(sinRegButtons[0]);
    expect(screen.getByText(/Sin registrar \(1\)/i)).toBeInTheDocument();

    // Switch to Shinies category -> starts clean with 0 Pokémon and independent costume statuses
    fireEvent.click(screen.getByRole('button', { name: 'Shinies' }));
    expect(await screen.findByPlaceholderText(/Buscar disfraz \(Shinies\)/i)).toBeInTheDocument();
    expect(screen.getByText(/Sin registrar \(0\)/i)).toBeInTheDocument();
    expect(screen.getByText(/Código Pokémon GO \(0 Pokémon\)/i)).toBeInTheDocument();
  });

  it('supports collapsible Pokédex generations, missing-first order in Unown/Vivillon, and Limpiar Inventario inside Pokédex y Código', async () => {
    render(<App />);
    expect(await screen.findByText('TradeSync PG')).toBeInTheDocument();

    fireEvent.change(screen.getByLabelText(/Nombre de entrenador/i), {
      target: { value: 'TrainerGen' },
    });
    fireEvent.change(screen.getByLabelText(/Contraseña privada/i), {
      target: { value: 'ClaveTest2026' },
    });
    fireEvent.click(screen.getByRole('button', { name: /Pegar mi código/i }));
    fireEvent.change(screen.getByPlaceholderText(/Pega aquí tu código actual/i), {
      target: { value: '026,//alola,122,//galar,152&!4*&!Taiga' },
    });
    fireEvent.click(screen.getByRole('button', { name: /Crear cuenta y entrar como TrainerGen/i }));
    const saveGenBtn = await screen.findByRole('button', { name: /Guardar y entrar a Inicio/i });
    fireEvent.change(screen.getByPlaceholderText(/Ej\. 50/i), { target: { value: '47' } });
    fireEvent.click(saveGenBtn);
    await waitFor(() => {
      expect(screen.getByText(/@TrainerGen/i)).toBeInTheDocument();
    });

    // Home promotes Cajas Tienda directly (no Bolsa y Tienda hub)
    expect(screen.getByRole('button', { name: /Cajas Tienda/i })).toBeInTheDocument();
    expect(screen.queryByRole('button', { name: /Bolsa y Tienda/i })).not.toBeInTheDocument();

    // Limpiar Inventario lives inside Pokédex y Código
    fireEvent.click(screen.getByRole('button', { name: /Códigos de búsqueda/i }));
    fireEvent.click(await screen.findByRole('button', { name: /Limpiar Inventario/i }));
    expect(await screen.findByText(/Limpiar Inventario Pokémon/i)).toBeInTheDocument();

    // Back returns to Pokédex y Código hub
    fireEvent.click(screen.getByRole('button', { name: /Códigos de búsqueda/i }));

    // Open Pokédex -> Nacional shows regional Alola Raichu sprite (10100.png) & Tengo counts 1024 (only Chikorita base is missing!)
    fireEvent.click(await screen.findByRole('button', { name: /^Pokédex/i }));
    const raichuNacionalImg = (await screen.findByAltText('Raichu')) as HTMLImageElement;
    expect(raichuNacionalImg.src).toContain('/pokemon/10100.png');
    expect(screen.getByRole('button', { name: /Tengo \(1024\)/i })).toBeInTheDocument();

    // Switch to Generaciones: Gen 1 · Kanto stays 151/151 COMPLETE (026,//alola & 122,//galar do NOT subtract from Kanto!)
    fireEvent.click(screen.getByRole('button', { name: 'Generaciones' }));

    const gen1Btn = await screen.findByRole('button', { name: /Gen 1 · Kanto/i });
    const gen2Btn = screen.getByRole('button', { name: /Gen 2 · Johto/i });
    const gen7Btn = screen.getByRole('button', { name: /Gen 7 · Alola/i });
    const dexGoBtn = screen.getByRole('button', { name: /Dex GO · Meltan/i });
    const gen8Btn = screen.getByRole('button', { name: /Gen 8 · Galar/i });
    const hisuiBtn = screen.getByRole('button', { name: /^Hisui/i });
    expect(gen1Btn).toHaveAttribute('aria-expanded', 'true');
    expect(gen1Btn.textContent).toContain('151/151');
    expect(gen2Btn).toHaveAttribute('aria-expanded', 'false');
    expect(gen2Btn.textContent).toContain('99/100');
    expect(gen7Btn.textContent).toContain('86/86');
    expect(gen7Btn.textContent).toContain('+1 reg.');
    expect(dexGoBtn.textContent).toContain('2/2');
    expect(gen8Btn.textContent).toContain('89/89');
    expect(gen8Btn.textContent).toContain('+1 reg.');
    expect(hisuiBtn.textContent).toContain('7/7');

    // Expand Gen 8 · Galar -> Mr. Mime (Galar) appears with its Galarian sprite (10168.png)
    fireEvent.click(gen8Btn);
    expect(gen8Btn).toHaveAttribute('aria-expanded', 'true');
    const mrMimeGalarImg = screen.getByAltText('Mr. Mime (Galar)') as HTMLImageElement;
    expect(mrMimeGalarImg.src).toContain('/pokemon/10168.png');

    // Collapse Gen 1 & expand Gen 2 -> Chikorita appears
    fireEvent.click(gen1Btn);
    expect(gen1Btn).toHaveAttribute('aria-expanded', 'false');
    fireEvent.click(gen2Btn);
    expect(gen2Btn).toHaveAttribute('aria-expanded', 'true');
    expect(screen.getByAltText('Chikorita')).toBeInTheDocument();

    // Back -> Unown: "Faltan" pill comes FIRST and defaults to missing items
    fireEvent.click(screen.getByRole('button', { name: /Volver a Códigos de búsqueda/i }));
    fireEvent.click(await screen.findByRole('button', { name: /Unown/i }));
    const unownFaltanBtn = await screen.findByRole('button', { name: /Faltan \(28\)/i });
    expect(unownFaltanBtn.className).toContain('team-pill-active');

    // Vivillon uses real official sprites instead of emoji
    fireEvent.click(screen.getByRole('button', { name: /Volver a Códigos de búsqueda/i }));
    fireEvent.click(await screen.findByRole('button', { name: /Vivillon/i }));
    const floralImg = (await screen.findByAltText('Vivillon Floral')) as HTMLImageElement;
    expect(floralImg.src).toContain('pm666.fMEADOW.icon.png');

    // Return to Home -> Cajas Tienda starts completely empty (zero default box counts!)
    fireEvent.click(screen.getByRole('button', { name: /Volver a Códigos de búsqueda/i }));
    fireEvent.click(screen.getAllByRole('button', { name: /Inicio/i })[0]);
    fireEvent.click(await screen.findByRole('button', { name: /Cajas Tienda/i }));
    expect(await screen.findByText(/Añade objetos y precio/i)).toBeInTheDocument();

    // Return to Home -> Amistad e Intercambios -> Intercambios: 5 friendship levels + automatic Busco tab separating Cienes 100% vs Shinies
    fireEvent.click(screen.getAllByRole('button', { name: /Inicio/i })[0]);
    fireEvent.click(await screen.findByRole('button', { name: /Amistad e Intercambios/i }));
    fireEvent.click(await screen.findByRole('button', { name: /^Intercambios/i }));

    const friendshipSelect = (await screen.findByLabelText(/Nivel de amistad/i)) as HTMLSelectElement;
    expect(friendshipSelect.options.length).toBe(5);
    fireEvent.change(friendshipSelect, { target: { value: 'forever' } });
    expect(screen.getByText(/Intercambio remoto desbloqueado/i)).toBeInTheDocument();

    fireEvent.click(screen.getByRole('button', { name: /Busco \(3\)/i }));
    expect(screen.getByRole('button', { name: /Cienes 100% \(3\)/i })).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /★ Shinies \(0\)/i })).toBeInTheDocument();
    expect(screen.getByAltText('Raichu')).toBeInTheDocument();
  });
});

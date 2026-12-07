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
});

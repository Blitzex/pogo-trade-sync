import { defineConfig } from 'vitest/config';
import react from '@vitejs/plugin-react';
import tailwindcss from '@tailwindcss/vite';

export default defineConfig({
  base: './',
  plugins: [react(), tailwindcss()],
  build: {
    target: 'es2020',
    cssCodeSplit: true,
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (id.includes('node_modules/react') || id.includes('node_modules/scheduler')) {
            return 'vendor-react';
          }
          if (id.includes('node_modules/lucide-react')) {
            return 'vendor-icons';
          }
          if (
            id.includes('/src/i18n/jaCatalog.ts') ||
            id.includes('/src/i18n/ja.ts') ||
            id.includes('/src/data/pokedexJaNames.ts')
          ) {
            return 'i18n-ja';
          }
          if (id.includes('/src/i18n/')) {
            return 'i18n-core';
          }
          if (id.includes('/src/data/costumes.ts')) {
            return 'data-costumes';
          }
          if (id.includes('/src/data/showcaseSizes.ts')) {
            return 'data-showcase';
          }
          if (id.includes('/src/data/pokedex.ts')) {
            return 'data-pokedex';
          }
          if (id.includes('/src/data/pokemonForms.ts')) {
            return 'data-forms';
          }
          return undefined;
        },
      },
    },
  },
  test: {
    environment: 'jsdom',
    globals: true,
    setupFiles: ['./tests/setup.ts'],
  },
});

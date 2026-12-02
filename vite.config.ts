import { defineConfig } from 'vitest/config';
import react from '@vitejs/plugin-react';
import tailwindcss from '@tailwindcss/vite';

export default defineConfig({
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
            id.includes('node_modules/nostr-tools') ||
            id.includes('node_modules/@noble') ||
            id.includes('node_modules/@scure')
          ) {
            return 'vendor-sync';
          }
          if (id.includes('/src/data/costumes.ts')) {
            return 'data-costumes';
          }
          if (id.includes('/src/data/showcaseSizes.ts')) {
            return 'data-showcase';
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

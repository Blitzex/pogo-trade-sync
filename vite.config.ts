import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { defineConfig, type Plugin } from 'vitest/config';
import react from '@vitejs/plugin-react';
import tailwindcss from '@tailwindcss/vite';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PG_SPRITES_SRC = path.resolve(__dirname, 'assets/pg-sprites');
const PG_SPRITE_FOLDERS = ['svg', 'forms', 'costumes', 'megas', 'gigamax', 'special', 'trainers'];

/**
 * Bundles the 3,921 bespoke SVGs directly inside `dist/pg-sprites/` (so Android AAB/APK
 * compresses them locally to ~4.5 MB with 0 ms offline loading, and GitHub Pages serves them
 * on the same origin without duplicating files in `public/` or git).
 */
function bundlePgSpritesPlugin(): Plugin {
  return {
    name: 'bundle-pg-sprites',
    configureServer(server) {
      server.middlewares.use('/pg-sprites', (req, res, next) => {
        const cleanRel = decodeURIComponent((req.url || '/').split('?')[0]).replace(/^\/+/, '');
        const fullPath = path.resolve(PG_SPRITES_SRC, cleanRel);
        if (!fullPath.startsWith(PG_SPRITES_SRC) || !fs.existsSync(fullPath) || !fs.statSync(fullPath).isFile()) {
          next();
          return;
        }
        res.setHeader('Content-Type', fullPath.endsWith('.svg') ? 'image/svg+xml' : 'application/octet-stream');
        fs.createReadStream(fullPath).pipe(res);
      });
    },
    closeBundle() {
      if (!fs.existsSync(PG_SPRITES_SRC)) return;
      const outDir = path.resolve(__dirname, 'dist/pg-sprites');
      fs.mkdirSync(outDir, { recursive: true });
      for (const folder of PG_SPRITE_FOLDERS) {
        const srcFolder = path.join(PG_SPRITES_SRC, folder);
        if (!fs.existsSync(srcFolder)) continue;
        fs.cpSync(srcFolder, path.join(outDir, folder), { recursive: true, force: true });
      }
    },
  };
}

export default defineConfig({
  base: './',
  plugins: [react(), tailwindcss(), bundlePgSpritesPlugin()],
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

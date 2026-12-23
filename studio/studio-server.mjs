#!/usr/bin/env node
/**
 * TradeSync PG Studio — Local Desktop Visual Editor Server
 * Binds strictly to 127.0.0.1:4177 (local PC only), auto-starts Vite HMR on 127.0.0.1:5173,
 * and allows safe visual + code editing directly inside the TradeSync PG repository.
 */
import http from 'node:http';
import fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { execFile, spawn } from 'node:child_process';
import { promisify } from 'node:util';
import net from 'node:net';

const execFileAsync = promisify(execFile);
const __dirname = path.dirname(fileURLToPath(import.meta.url));
const REPO_ROOT = path.resolve(__dirname, '..');
const STUDIO_PORT = Number(process.env.TRADESYNC_STUDIO_PORT || 4177);
const VITE_PORT = Number(process.env.TRADESYNC_VITE_PORT || 5173);
const CONFIG_REL = 'src/config/uiStudioConfig.json';
const CONFIG_ABS = path.join(REPO_ROOT, CONFIG_REL);
const NO_OPEN = process.argv.includes('--no-open');

let viteProcess = null;

function isPortOpen(port) {
  return new Promise((resolve) => {
    const sock = net.createConnection({ host: '127.0.0.1', port });
    sock.once('connect', () => {
      sock.destroy();
      resolve(true);
    });
    sock.once('error', () => {
      sock.destroy();
      resolve(false);
    });
  });
}

async function ensureViteRunning() {
  if (await isPortOpen(VITE_PORT)) {
    return true;
  }
  viteProcess = spawn(
    'npx',
    ['vite', '--host', '127.0.0.1', '--port', String(VITE_PORT), '--strictPort'],
    {
      cwd: REPO_ROOT,
      stdio: 'pipe',
      env: { ...process.env, FORCE_COLOR: '0' },
    }
  );
  viteProcess.stderr?.on('data', (d) => {
    const msg = d.toString().trim();
    if (msg) process.stderr.write(`[vite] ${msg}\n`);
  });

  for (let i = 0; i < 40; i++) {
    if (await isPortOpen(VITE_PORT)) return true;
    await new Promise((r) => setTimeout(r, 250));
  }
  return false;
}

function resolveSafeRepoPath(relPath) {
  if (typeof relPath !== 'string' || !relPath.trim()) return null;
  const normalized = relPath.replace(/\\/g, '/').replace(/^\/+/, '');
  if (normalized.includes('..') || normalized.startsWith('.git/')) return null;
  const abs = path.resolve(REPO_ROOT, normalized);
  if (!abs.startsWith(REPO_ROOT + path.sep)) return null;
  // Restrict edits to safe editable source/config files
  const allowedPrefixes = [
    'src/',
    'server/src/',
    'dist-apk/data-version.json',
    'AGENTS.md',
    'README.md',
  ];
  if (!allowedPrefixes.some((p) => normalized === p || normalized.startsWith(p))) {
    return null;
  }
  return { abs, rel: normalized };
}

async function listEditableFiles(dirRel = 'src', out = []) {
  const absDir = path.join(REPO_ROOT, dirRel);
  const entries = await fs.readdir(absDir, { withFileTypes: true }).catch(() => []);
  for (const ent of entries) {
    if (ent.name.startsWith('.') || ent.name === 'node_modules') continue;
    const childRel = `${dirRel}/${ent.name}`;
    if (ent.isDirectory()) {
      await listEditableFiles(childRel, out);
    } else if (/\.(ts|tsx|css|json)$/i.test(ent.name)) {
      out.push(childRel);
    }
  }
  return out;
}

function sendJson(res, status, data) {
  const body = JSON.stringify(data);
  res.writeHead(status, {
    'Content-Type': 'application/json; charset=utf-8',
    'Cache-Control': 'no-store',
  });
  res.end(body);
}

async function readBodyJson(req) {
  const chunks = [];
  let size = 0;
  for await (const chunk of req) {
    size += chunk.length;
    if (size > 2 * 1024 * 1024) throw new Error('Payload too large');
    chunks.push(chunk);
  }
  return JSON.parse(Buffer.concat(chunks).toString('utf-8') || '{}');
}

async function runGit(args) {
  const { stdout, stderr } = await execFileAsync('git', args, {
    cwd: REPO_ROOT,
    maxBuffer: 2 * 1024 * 1024,
  });
  return { stdout, stderr };
}

const server = http.createServer(async (req, res) => {
  try {
    const urlObj = new URL(req.url || '/', `http://127.0.0.1:${STUDIO_PORT}`);
    const pathname = urlObj.pathname;

    // Serve Studio HTML UI
    if (req.method === 'GET' && (pathname === '/' || pathname === '/index.html')) {
      const html = await fs.readFile(path.join(__dirname, 'index.html'), 'utf-8');
      res.writeHead(200, {
        'Content-Type': 'text/html; charset=utf-8',
        'Cache-Control': 'no-store',
      });
      res.end(html.replace(/__VITE_PORT__/g, String(VITE_PORT)));
      return;
    }

    if (req.method === 'GET' && pathname === '/api/health') {
      const viteUp = await isPortOpen(VITE_PORT);
      sendJson(res, 200, { ok: true, viteUp, viteUrl: `http://127.0.0.1:${VITE_PORT}` });
      return;
    }

    // Visual config GET / POST / RESET
    if (req.method === 'GET' && pathname === '/api/config') {
      const raw = await fs.readFile(CONFIG_ABS, 'utf-8');
      sendJson(res, 200, { ok: true, config: JSON.parse(raw) });
      return;
    }

    if (req.method === 'POST' && pathname === '/api/config') {
      const body = await readBodyJson(req);
      if (!body || typeof body.config !== 'object' || !body.config) {
        sendJson(res, 400, { ok: false, error: 'Configuración inválida.' });
        return;
      }
      await fs.writeFile(CONFIG_ABS, JSON.stringify(body.config, null, 2) + '\n', 'utf-8');
      sendJson(res, 200, { ok: true });
      return;
    }

    if (req.method === 'POST' && pathname === '/api/config/reset') {
      await runGit(['checkout', '--', CONFIG_REL]);
      const raw = await fs.readFile(CONFIG_ABS, 'utf-8');
      sendJson(res, 200, { ok: true, config: JSON.parse(raw) });
      return;
    }

    // Direct source file browser / reader / writer
    if (req.method === 'GET' && pathname === '/api/files') {
      const srcFiles = await listEditableFiles('src');
      const extras = ['server/src/index.ts', 'dist-apk/data-version.json', 'AGENTS.md', 'README.md'];
      const validExtras = [];
      for (const f of extras) {
        try {
          await fs.access(path.join(REPO_ROOT, f));
          validExtras.push(f);
        } catch {
          // ignore
        }
      }
      const files = [...validExtras, ...srcFiles.sort()];
      sendJson(res, 200, { ok: true, files });
      return;
    }

    if (req.method === 'GET' && pathname === '/api/file') {
      const target = resolveSafeRepoPath(urlObj.searchParams.get('path') || '');
      if (!target) {
        sendJson(res, 400, { ok: false, error: 'Ruta de archivo no permitida.' });
        return;
      }
      const content = await fs.readFile(target.abs, 'utf-8');
      sendJson(res, 200, { ok: true, path: target.rel, content });
      return;
    }

    if (req.method === 'POST' && pathname === '/api/file') {
      const body = await readBodyJson(req);
      const target = resolveSafeRepoPath(body.path);
      if (!target || typeof body.content !== 'string') {
        sendJson(res, 400, { ok: false, error: 'Archivo o contenido inválido.' });
        return;
      }
      if (target.rel.endsWith('.json')) {
        try {
          JSON.parse(body.content);
        } catch (err) {
          sendJson(res, 400, {
            ok: false,
            error: `JSON inválido: ${err instanceof Error ? err.message : 'error de sintaxis'}`,
          });
          return;
        }
      }
      await fs.writeFile(target.abs, body.content, 'utf-8');
      sendJson(res, 200, { ok: true, path: target.rel });
      return;
    }

    // Git safety helpers: status, diff, checkpoint commit, revert file
    if (req.method === 'GET' && pathname === '/api/git/status') {
      const { stdout } = await runGit(['status', '--short']);
      const files = stdout
        .split(/\r?\n/)
        .filter(Boolean)
        .map((line) => ({ status: line.slice(0, 2).trim(), path: line.slice(3).trim() }));
      sendJson(res, 200, { ok: true, files });
      return;
    }

    if (req.method === 'GET' && pathname === '/api/git/diff') {
      const fileParam = urlObj.searchParams.get('path');
      const args = ['diff'];
      if (fileParam) {
        const target = resolveSafeRepoPath(fileParam);
        if (target) args.push('--', target.rel);
      }
      const { stdout } = await runGit(args);
      sendJson(res, 200, { ok: true, diff: stdout.slice(0, 120_000) });
      return;
    }

    if (req.method === 'POST' && pathname === '/api/git/revert') {
      const body = await readBodyJson(req);
      if (body.path) {
        const target = resolveSafeRepoPath(body.path);
        if (!target) {
          sendJson(res, 400, { ok: false, error: 'Ruta no permitida para revertir.' });
          return;
        }
        await runGit(['checkout', '--', target.rel]);
      } else {
        await runGit(['checkout', '--', CONFIG_REL]);
      }
      sendJson(res, 200, { ok: true });
      return;
    }

    if (req.method === 'POST' && pathname === '/api/git/checkpoint') {
      const body = await readBodyJson(req);
      const rawMsg = typeof body.message === 'string' ? body.message.trim() : '';
      const msg = rawMsg ? `studio: ${rawMsg.slice(0, 72)}` : `studio: punto de guardado ${new Date().toLocaleString('es-ES')}`;
      await runGit(['add', 'src/', 'dist-apk/data-version.json']);
      try {
        await runGit(['commit', '-m', msg]);
        sendJson(res, 200, { ok: true, message: msg });
      } catch (err) {
        sendJson(res, 200, {
          ok: false,
          error: 'No hay cambios nuevos para guardar o git rechazó el commit.',
          detail: err instanceof Error ? err.message : '',
        });
      }
      return;
    }

    // Run npm test directly from Studio
    if (req.method === 'POST' && pathname === '/api/test') {
      try {
        const { stdout, stderr } = await execFileAsync('npm', ['test'], {
          cwd: REPO_ROOT,
          timeout: 60_000,
          maxBuffer: 2 * 1024 * 1024,
        });
        sendJson(res, 200, { ok: true, output: `${stdout}\n${stderr}`.trim().slice(-8000) });
      } catch (err) {
        const e = err;
        const output = `${e?.stdout || ''}\n${e?.stderr || ''}\n${e?.message || ''}`.trim();
        sendJson(res, 200, { ok: false, output: output.slice(-8000) });
      }
      return;
    }

    sendJson(res, 404, { ok: false, error: 'Ruta no encontrada' });
  } catch (err) {
    sendJson(res, 500, {
      ok: false,
      error: err instanceof Error ? err.message : 'Error interno de Studio',
    });
  }
});

function cleanup() {
  if (viteProcess && !viteProcess.killed) {
    viteProcess.kill('SIGTERM');
  }
  process.exit(0);
}

process.on('SIGINT', cleanup);
process.on('SIGTERM', cleanup);

async function start() {
  console.log('🚀 Iniciando TradeSync PG Studio...');
  const viteReady = await ensureViteRunning();
  if (!viteReady) {
    console.warn(`⚠️  Vite tardó en responder en http://127.0.0.1:${VITE_PORT}; puedes recargar el panel central en unos segundos.`);
  }

  server.listen(STUDIO_PORT, '127.0.0.1', () => {
    const studioUrl = `http://127.0.0.1:${STUDIO_PORT}`;
    console.log(`✅ TradeSync PG Studio listo en ${studioUrl}`);
    console.log(`📱 Vista previa en vivo conectada a http://127.0.0.1:${VITE_PORT}/?studioPreview=1`);
    console.log('   Pulsa Ctrl+C para cerrar Studio.');

    if (!NO_OPEN) {
      const opener = process.platform === 'darwin' ? 'open' : 'xdg-open';
      const child = spawn(opener, [studioUrl], { detached: true, stdio: 'ignore' });
      child.unref();
    }
  });
}

void start();

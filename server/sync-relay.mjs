#!/usr/bin/env node
/**
 * Lightweight zero-dependency Firebase-RTDB-compatible HTTP + SSE Sync Relay.
 * Supports GET/PUT on /rooms/:room/members.json and /rooms/:room/members/:member.json,
 * plus live Server-Sent Events (Accept: text/event-stream) for real-time cross-network sync.
 */
import http from 'node:http';

export function createSyncRelayServer() {
  /** @type {Map<string, Record<string, any>>} */
  const rooms = new Map();
  /** @type {Map<string, Record<string, any>>} */
  const roomMetas = new Map();
  /** @type {Map<string, Set<http.ServerResponse>>} */
  const sseClients = new Map();
  let simulateOutage = false;

  function getRoom(roomId) {
    if (!rooms.has(roomId)) rooms.set(roomId, {});
    return rooms.get(roomId);
  }

  function broadcast(roomId, path, data) {
    const clients = sseClients.get(roomId);
    if (!clients) return;
    const payload = `event: put\ndata: ${JSON.stringify({ path, data })}\n\n`;
    for (const res of clients) {
      res.write(payload);
    }
  }

  const server = http.createServer((req, res) => {
    res.setHeader('Access-Control-Allow-Origin', '*');
    res.setHeader('Access-Control-Allow-Methods', 'GET, PUT, OPTIONS');
    res.setHeader('Access-Control-Allow-Headers', 'Content-Type, Accept');

    if (req.method === 'OPTIONS') {
      res.writeHead(204);
      res.end();
      return;
    }

    if (simulateOutage) {
      res.writeHead(503, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify({ error: 'Simulated outage' }));
      return;
    }

    const urlObj = new URL(req.url || '/', 'http://localhost');
    const metaMatch = urlObj.pathname.match(/^\/rooms\/([^/]+)\/meta\.json$/);
    const membersMatch = urlObj.pathname.match(/^\/rooms\/([^/]+)\/members\.json$/);
    const memberMatch = urlObj.pathname.match(/^\/rooms\/([^/]+)\/members\/([^/]+)\.json$/);

    if (metaMatch && req.method === 'GET') {
      const roomId = decodeURIComponent(metaMatch[1]);
      res.writeHead(200, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify(roomMetas.get(roomId) || {}));
      return;
    }

    if (metaMatch && req.method === 'PUT') {
      const roomId = decodeURIComponent(metaMatch[1]);
      let body = '';
      req.on('data', (chunk) => {
        body += chunk;
      });
      req.on('end', () => {
        try {
          const parsed = JSON.parse(body);
          roomMetas.set(roomId, parsed);
          res.writeHead(200, { 'Content-Type': 'application/json' });
          res.end(JSON.stringify(parsed));
        } catch {
          res.writeHead(400, { 'Content-Type': 'application/json' });
          res.end(JSON.stringify({ error: 'Invalid JSON' }));
        }
      });
      return;
    }

    if (membersMatch && req.method === 'GET') {
      const roomId = decodeURIComponent(membersMatch[1]);
      const data = getRoom(roomId);

      if ((req.headers.accept || '').includes('text/event-stream')) {
        res.writeHead(200, {
          'Content-Type': 'text/event-stream',
          'Cache-Control': 'no-cache',
          Connection: 'keep-alive',
        });
        if (!sseClients.has(roomId)) sseClients.set(roomId, new Set());
        sseClients.get(roomId).add(res);
        res.write(`event: put\ndata: ${JSON.stringify({ path: '/', data })}\n\n`);
        req.on('close', () => {
          sseClients.get(roomId)?.delete(res);
        });
        return;
      }

      res.writeHead(200, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify(data));
      return;
    }

    if (memberMatch && req.method === 'PUT') {
      const roomId = decodeURIComponent(memberMatch[1]);
      const memberId = decodeURIComponent(memberMatch[2]);
      let body = '';
      req.on('data', (chunk) => {
        body += chunk;
      });
      req.on('end', () => {
        try {
          const parsed = JSON.parse(body);
          const room = getRoom(roomId);
          const meta = roomMetas.get(roomId) || parsed.roomMeta;
          if (parsed.roomMeta && !roomMetas.has(roomId)) {
            roomMetas.set(roomId, parsed.roomMeta);
          }
          const maxMembers = Number(meta?.maxMembers || 0);
          if (
            maxMembers > 0 &&
            !Object.prototype.hasOwnProperty.call(room, memberId) &&
            Object.keys(room).length >= maxMembers
          ) {
            res.writeHead(403, { 'Content-Type': 'application/json' });
            res.end(JSON.stringify({ error: 'Room full', maxMembers }));
            return;
          }
          room[memberId] = parsed;
          broadcast(roomId, `/${memberId}`, parsed);
          res.writeHead(200, { 'Content-Type': 'application/json' });
          res.end(JSON.stringify(parsed));
        } catch {
          res.writeHead(400, { 'Content-Type': 'application/json' });
          res.end(JSON.stringify({ error: 'Invalid JSON' }));
        }
      });
      return;
    }

    res.writeHead(404, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ error: 'Not found' }));
  });

  return {
    server,
    setOutage(flag) {
      simulateOutage = flag;
    },
    closeAllSse() {
      for (const set of sseClients.values()) {
        for (const res of set) res.end();
      }
      sseClients.clear();
    },
  };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const port = Number(process.env.PORT || 8787);
  const { server } = createSyncRelayServer();
  server.listen(port, '0.0.0.0', () => {
    console.log(`PoGO Trade Sync Relay listening on http://0.0.0.0:${port}`);
  });
}

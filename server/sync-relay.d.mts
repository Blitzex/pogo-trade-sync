import type http from 'node:http';

export function createSyncRelayServer(): {
  server: http.Server;
  setOutage: (flag: boolean) => void;
  closeAllSse: () => void;
};

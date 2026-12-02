/**
 * Lightweight bounded in-memory diagnostic logger (max 50 entries).
 * Used to attach context automatically when a user submits a bug report,
 * and viewable inside Developer Mode. Zero external telemetry.
 */

const MAX_LOGS = 50;
const logBuffer: string[] = [];

export function recordDiagnosticLog(scope: string, message: string): void {
  const ts = new Date().toISOString().slice(11, 19);
  const line = `[${ts}] [${scope}] ${message}`;
  logBuffer.unshift(line);
  if (logBuffer.length > MAX_LOGS) {
    logBuffer.length = MAX_LOGS;
  }
}

export function getRecentDiagnosticLogs(limit = 25): string[] {
  return logBuffer.slice(0, limit);
}

export function clearDiagnosticLogs(): void {
  logBuffer.length = 0;
}

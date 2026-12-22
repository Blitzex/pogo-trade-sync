export function isDeveloperAccount(username?: string | null): boolean {
  if (!username) return false;
  return username.trim().toLowerCase().replace(/\s+/g, '') === 'blitzex';
}

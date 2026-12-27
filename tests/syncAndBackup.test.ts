import { describe, it, expect } from 'vitest';
import {
  buildBackupPayload,
  createHundoStateFromCode,
  createInitialAppState,
  parseAndValidateBackup,
} from '../src/services/storageService';

describe('Account Backup Migration', () => {
  it('builds, validates, and restores full account JSON backups across devices', () => {
    const state = createInitialAppState();
    state.activeProfile = {
      id: 'trainer-test-1',
      username: 'TrainerAlpha',
      city: 'Madrid',
      team: 'mystic',
      createdAt: 1700000000000,
    };
    state.myHundo = createHundoStateFromCode('025,026,133,150,664,665,666&!4*&!variocolor');
    state.myHundo.costumeStatuses['snorlax-chaqueta'] = 'obtained';

    const payload = buildBackupPayload(state);
    const json = JSON.stringify(payload);

    const restored = parseAndValidateBackup(json);
    expect(restored.ok).toBe(true);
    if (restored.ok) {
      expect(restored.payload.profile.username).toBe('TrainerAlpha');
      expect(restored.payload.hundo.costumeStatuses['snorlax-chaqueta']).toBe('obtained');
      expect(restored.payload.hundo.filter.dexEntries.length).toBe(7);
    }

    expect(parseAndValidateBackup('{not json').ok).toBe(false);
    expect(parseAndValidateBackup(JSON.stringify({ app: 'other' })).ok).toBe(false);
  });
});

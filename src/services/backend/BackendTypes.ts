import type {
  BackendMode,
  BugReportItem,
  MemberSnapshot,
  SyncRoomConfig,
} from '../../types/appTypes';
import type { ConnectionState, RemoteUpdateEvent } from '../../sync/syncEngine';
import type { EventTemplate } from '../../features/events/eventsCatalog';
import type { DailyBonusScheduleOverride } from '../../features/bonuses/dailyBonusEngine';
import type { CostumeItem } from '../../data/costumes';
import type { PokemonSpecies } from '../../data/pokedex';
import type { LiveRegionalFormAddition, PokemonFormGroup } from '../../data/pokemonForms';
import type { PokemonCombatStats, PokemonFormVariantStats } from '../../data/pokemonCombatStats';
import type { LiveShowcaseSizePatch } from '../../data/showcaseSizes';
import type { LivePvpMetaPayload } from '../../data/pvpMetaRankings';
import type { LiveAvailabilityPatch } from '../../data/availabilityCatalog';

/** Reserved developer handle protected across profile registration */
export const RESERVED_DEVELOPER_HANDLE = 'blitzex';

export interface ProfileClaimRecord {
  normalizedName: string;
  displayName: string;
  ownerPublicKey: string;
  claimedAt: number;
}

export interface ProfileCheckResult {
  available: boolean;
  reason?: string;
  existingOwnerPublicKey?: string;
}

export interface RoomSyncProvider {
  readonly mode: BackendMode;
  connect(
    config: SyncRoomConfig,
    memberId: string,
    callbacks: {
      onStatusChange: (status: ConnectionState, message?: string) => void;
      onMembersSnapshot: (members: Record<string, MemberSnapshot>) => void;
      onRemoteUpdate: (event: RemoteUpdateEvent) => void;
      onOwnCloudSnapshot?: (snapshot: MemberSnapshot) => void;
    },
    initialKnownMembers?: Record<string, MemberSnapshot>
  ): {
    start: () => void;
    stop: () => void;
    pushSnapshot: (snapshot: MemberSnapshot) => Promise<boolean>;
    forceRefresh: () => void;
  };
}

export interface ProfileRegistryProvider {
  readonly mode: BackendMode;
  checkUsernameAvailability(
    username: string,
    localProfiles: { username: string; ownerPublicKey?: string }[],
    recoveryPublicKey?: string
  ): Promise<ProfileCheckResult>;
  registerProfileClaim(claim: ProfileClaimRecord): Promise<boolean>;
}

export interface BugReportProvider {
  readonly mode: BackendMode;
  submitBugReport(report: BugReportItem): Promise<{ ok: boolean; message: string }>;
  fetchBugReports(): Promise<BugReportItem[]>;
  markBugResolved(reportId: string): Promise<void>;
}

export interface LiveRaidBossEntry {
  dexId: number;
  formId?: string;
  tier?: '5*' | 'mega' | 'shadow' | '3*' | '1*';
  label?: string;
}

export interface DataCatalogManifest {
  catalogVersion: string;
  updatedAt: string;
  datasets: {
    eventsUrl?: string;
    boxCatalogUrl?: string;
    dailyBonusesUrl?: string;
  };
  /** Optional validated live official events override/additions (offline-first cached) */
  events?: EventTemplate[];
  /** Optional validated live seasonal/event bonus override for DailyBonusBanner */
  dailyBonuses?: DailyBonusScheduleOverride;
  /** Optional newly released Pokédex species (#1026+) */
  pokedexAdditions?: PokemonSpecies[];
  /** Optional newly released regional forms on existing species (auto-updates Pokédex + Formas + Region counts) */
  regionalFormAdditions?: LiveRegionalFormAddition[];
  /** Optional new alternate/multi-form groups */
  formGroupAdditions?: PokemonFormGroup[];
  /** Optional newly released event costumes (auto-updates Disfraces) */
  costumeAdditions?: CostumeItem[];
  /** Optional new/updated base combat stats for PvP & Raids */
  combatStatsAdditions?: PokemonCombatStats[];
  /** Optional new/updated alternate form stats & XXL multipliers */
  formStatsAdditions?: PokemonFormVariantStats[];
  /** Optional new/updated showcase heights/weights/types */
  showcaseSizeAdditions?: LiveShowcaseSizePatch[];
  /** Optional currently active rotating Raid Bosses for Chuleta de Incursiones */
  featuredRaidBosses?: LiveRaidBossEntry[];
  /** Optional regional spawn location notes */
  regionalLocations?: {
    species?: Record<string, string>;
    forms?: Record<string, string>;
  };
  /** Optional live PvPoke global meta rankings (Great / Ultra / Master) */
  pvpMetaRankings?: LivePvpMetaPayload;
  /** Optional live Pokémon GO species & shiny release availability (pogoapi.net) */
  availability?: LiveAvailabilityPatch;
}

export interface DataCatalogProvider {
  readonly mode: BackendMode;
  fetchManifest(): Promise<DataCatalogManifest | null>;
}

/**
 * Privacy-strict Vivillon Friend Finder directory entry (ZERO city/country/location).
 */
export interface VivillonDirectoryEntry {
  profileId: string;
  username: string;
  vivillonPatternId: string;
  friendCode: string;
  /** Up to 120 wanted hundo dexIds for client-side compatibility summary */
  wantedHundoDexIds: number[];
  /** Up to 120 wanted shiny dexIds for client-side compatibility summary */
  wantedShinyDexIds: number[];
  /** Up to 120 offered dexIds for client-side compatibility summary */
  offerDexIds: number[];
  /** Optional direct 1-on-1 room code when both trainers connect */
  directRoomCode?: string;
  lastActiveAt: number;
}

export interface VivillonDirectoryProvider {
  readonly mode: BackendMode;
  publishEntry(entry: VivillonDirectoryEntry, force?: boolean): Promise<boolean>;
  removeEntry(profileId: string): Promise<boolean>;
  fetchDirectory(): Promise<VivillonDirectoryEntry[]>;
}

export interface TelemetryBatchPayload {
  appVersion: string;
  sentAt: number;
  entries: string[];
}

export interface TelemetryProvider {
  readonly mode: BackendMode;
  /**
   * Sends a diagnostic JSONL batch if an encrypted collector is configured.
   * Returns uploaded=false (keeping entries queued locally) if no collector is configured —
   * NEVER publishes plaintext diagnostics to public relays.
   */
  sendBatch(batch: TelemetryBatchPayload): Promise<{ uploaded: boolean; reason?: string }>;
}

export interface BackendProviderBundle {
  readonly mode: BackendMode;
  roomSync: RoomSyncProvider;
  profileRegistry: ProfileRegistryProvider;
  bugReports: BugReportProvider;
  dataCatalog: DataCatalogProvider;
  vivillonDirectory: VivillonDirectoryProvider;
  telemetry: TelemetryProvider;
}

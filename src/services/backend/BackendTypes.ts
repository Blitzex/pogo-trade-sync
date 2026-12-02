import type {
  BackendMode,
  BugReportItem,
  MemberSnapshot,
  SyncRoomConfig,
} from '../../types/appTypes';
import type { ConnectionState, RemoteUpdateEvent } from '../../sync/syncEngine';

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

export interface DataCatalogManifest {
  catalogVersion: string;
  updatedAt: string;
  datasets: {
    eventsUrl?: string;
    boxCatalogUrl?: string;
  };
}

export interface DataCatalogProvider {
  readonly mode: BackendMode;
  fetchManifest(): Promise<DataCatalogManifest | null>;
}

export interface BackendProviderBundle {
  readonly mode: BackendMode;
  roomSync: RoomSyncProvider;
  profileRegistry: ProfileRegistryProvider;
  bugReports: BugReportProvider;
  dataCatalog: DataCatalogProvider;
}

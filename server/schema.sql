-- TradeSync PG — Cloudflare D1 (SQLite) Schema
-- Privacy-first: zero personal locations, zero images, encrypted account vaults & direct friendships.

CREATE TABLE IF NOT EXISTS profile_claims (
  normalized_name TEXT PRIMARY KEY,
  display_name TEXT NOT NULL,
  owner_public_key TEXT NOT NULL,
  claimed_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS vivillon_directory (
  profile_id TEXT PRIMARY KEY,
  username TEXT NOT NULL,
  vivillon_pattern_id TEXT NOT NULL,
  friend_code TEXT NOT NULL,
  wanted_hundo_json TEXT NOT NULL DEFAULT '[]',
  wanted_shiny_json TEXT NOT NULL DEFAULT '[]',
  offer_json TEXT NOT NULL DEFAULT '[]',
  direct_room_code TEXT,
  last_active_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_vivillon_active ON vivillon_directory(last_active_at);

CREATE TABLE IF NOT EXISTS telemetry_events (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  app_version TEXT NOT NULL,
  sent_at INTEGER NOT NULL,
  mode TEXT,
  dex_id INTEGER,
  species TEXT,
  ok INTEGER NOT NULL DEFAULT 1,
  entry_json TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_telemetry_sent ON telemetry_events(sent_at DESC);
CREATE INDEX IF NOT EXISTS idx_telemetry_ok ON telemetry_events(ok, sent_at DESC);

CREATE TABLE IF NOT EXISTS bug_reports (
  id TEXT PRIMARY KEY,
  payload_json TEXT NOT NULL,
  resolved INTEGER NOT NULL DEFAULT 0,
  created_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS catalog_state (
  id TEXT PRIMARY KEY,
  manifest_json TEXT NOT NULL,
  updated_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS user_accounts (
  normalized_username TEXT PRIMARY KEY,
  display_username TEXT NOT NULL,
  password_hash TEXT NOT NULL,
  password_salt TEXT NOT NULL,
  profile_id TEXT NOT NULL,
  vault_cipher TEXT,
  vault_updated_at INTEGER NOT NULL DEFAULT 0,
  created_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS auth_sessions (
  token_hash TEXT PRIMARY KEY,
  normalized_username TEXT NOT NULL,
  expires_at INTEGER NOT NULL,
  created_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_auth_sessions_user ON auth_sessions(normalized_username);
CREATE INDEX IF NOT EXISTS idx_auth_sessions_exp ON auth_sessions(expires_at);

CREATE TABLE IF NOT EXISTS user_friend_profiles (
  normalized_username TEXT PRIMARY KEY,
  display_username TEXT NOT NULL,
  profile_id TEXT NOT NULL,
  friend_code TEXT NOT NULL UNIQUE,
  pogo_friend_code TEXT NOT NULL DEFAULT '',
  legacy_room_code TEXT NOT NULL DEFAULT '',
  snapshot_json TEXT,
  snapshot_updated_at INTEGER NOT NULL DEFAULT 0,
  last_online_at INTEGER NOT NULL DEFAULT 0,
  app_version TEXT NOT NULL DEFAULT '',
  device_platform TEXT NOT NULL DEFAULT '',
  device_label TEXT NOT NULL DEFAULT ''
);
CREATE INDEX IF NOT EXISTS idx_ufp_friend_code ON user_friend_profiles(friend_code);
CREATE INDEX IF NOT EXISTS idx_ufp_pogo_code ON user_friend_profiles(pogo_friend_code);
CREATE INDEX IF NOT EXISTS idx_ufp_legacy_room ON user_friend_profiles(legacy_room_code);

CREATE TABLE IF NOT EXISTS friendships (
  user_a TEXT NOT NULL,
  user_b TEXT NOT NULL,
  created_at INTEGER NOT NULL,
  PRIMARY KEY (user_a, user_b)
);
CREATE INDEX IF NOT EXISTS idx_friendships_a ON friendships(user_a);
CREATE INDEX IF NOT EXISTS idx_friendships_b ON friendships(user_b);

CREATE TABLE IF NOT EXISTS friend_requests (
  requester TEXT NOT NULL,
  recipient TEXT NOT NULL,
  created_at INTEGER NOT NULL,
  PRIMARY KEY (requester, recipient)
);
CREATE INDEX IF NOT EXISTS idx_freq_recipient ON friend_requests(recipient);
CREATE INDEX IF NOT EXISTS idx_freq_requester ON friend_requests(requester);

CREATE TABLE IF NOT EXISTS dev_feedback (
  id TEXT PRIMARY KEY,
  sender_username TEXT NOT NULL,
  category TEXT NOT NULL,
  message TEXT NOT NULL,
  app_version TEXT NOT NULL DEFAULT '',
  is_read INTEGER NOT NULL DEFAULT 0,
  created_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_dev_feedback_created ON dev_feedback(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_dev_feedback_read ON dev_feedback(is_read, created_at DESC);

CREATE TABLE IF NOT EXISTS friend_sightings (
  id TEXT PRIMARY KEY,
  reporter_norm TEXT NOT NULL,
  reporter_username TEXT NOT NULL,
  kind TEXT NOT NULL,
  dex_id INTEGER NOT NULL,
  pokemon_name TEXT NOT NULL,
  lat REAL NOT NULL,
  lng REAL NOT NULL,
  task_text TEXT NOT NULL DEFAULT '',
  stop_name TEXT NOT NULL DEFAULT '',
  note TEXT NOT NULL DEFAULT '',
  created_at INTEGER NOT NULL,
  expires_at INTEGER NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_sightings_expires ON friend_sightings(expires_at);
CREATE INDEX IF NOT EXISTS idx_sightings_reporter ON friend_sightings(reporter_norm, expires_at);

CREATE TABLE IF NOT EXISTS postcard_vivillon_overrides (
  location_key TEXT PRIMARY KEY,
  pattern_id TEXT NOT NULL,
  votes INTEGER NOT NULL DEFAULT 1,
  updated_at INTEGER NOT NULL
);

CREATE TABLE IF NOT EXISTS shared_friendship_progress (
  pair_key TEXT PRIMARY KEY,
  user_a TEXT NOT NULL,
  user_b TEXT NOT NULL,
  target_tier TEXT NOT NULL,
  points_remaining INTEGER NOT NULL,
  is_lucky INTEGER NOT NULL DEFAULT 0,
  updated_at INTEGER NOT NULL,
  updated_by TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_sfp_user_a ON shared_friendship_progress(user_a);
CREATE INDEX IF NOT EXISTS idx_sfp_user_b ON shared_friendship_progress(user_b);

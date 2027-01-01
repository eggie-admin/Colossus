-- Pirate Daddy Studios phone system — MariaDB user store
-- Canon law inside the DB (ANSWERING-LUM.md, "Structure"):
--   * pointers + sigHex only — this schema NEVER stores a raw
--     password, a raw token, or any secret value.
--   * password auth, where used at all, stores an Argon2id VERIFIER
--     (a one-way hash) in password_verifier — labelled as such.
--     Federated sign-in rides the sentry and stores no password.
--   * sessions are identified by sigHex (ECDSA signature hex,
--     P-384 = 96 hex chars), never by a bearer secret.
--   * anything secret-shaped lives in the Secure Vault; this DB
--     holds the POINTER to it (vault_pointer), never the thing.
-- Admin is by script only: admin.py (Python-mutated admin law).
-- No phpMyAdmin. Ever.

CREATE DATABASE IF NOT EXISTS pds_phone
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE pds_phone;

-- ------------------------------------------------------------------
-- lanes: the identities of the house. One business, three standing
-- FQDN identities (Geoffrey's doctrine, Dec 27, 2026).
-- ------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS lanes (
  id          INT UNSIGNED NOT NULL AUTO_INCREMENT,
  slug        VARCHAR(32)  NOT NULL,               -- studios | film | third
  display_name VARCHAR(128) NOT NULL,
  fqdn        VARCHAR(255) NULL,                   -- NULL until pushed
  is_active   TINYINT(1)   NOT NULL DEFAULT 1,
  created_at  TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  UNIQUE KEY uq_lanes_slug (slug)
) ENGINE=InnoDB;

-- ------------------------------------------------------------------
-- users: the people (and seats) of the system. Every crew member
-- gets their own row, their own extension, their own mailbox seat.
-- ------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS users (
  id                INT UNSIGNED NOT NULL AUTO_INCREMENT,
  username          VARCHAR(64)  NOT NULL,
  display_name      VARCHAR(128) NOT NULL,
  lane_id           INT UNSIGNED NULL,
  email             VARCHAR(255) NULL,             -- business email only; Geoffrey's personal email NEVER appears here
  -- Argon2id verifier hash for local password auth, if the seat
  -- uses one. A verifier is not a password and cannot be reversed
  -- into one. NULL for sentry-only seats (the normal case).
  password_verifier VARCHAR(255) NULL,
  -- ECDSA P-384 signature hex binding this row to its last signed
  -- manifest pass. Pointer-grade proof, not a secret.
  sig_hex           CHAR(96)     NULL,
  -- Pointer to this seat's entry in the Secure Vault (a reference
  -- string, e.g. a vault item name) — never the secret itself.
  vault_pointer     VARCHAR(255) NULL,
  is_active         TINYINT(1)   NOT NULL DEFAULT 1,
  created_at        TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at        TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP
                                 ON UPDATE CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  UNIQUE KEY uq_users_username (username),
  KEY idx_users_lane (lane_id),
  CONSTRAINT fk_users_lane FOREIGN KEY (lane_id)
    REFERENCES lanes (id) ON DELETE SET NULL
) ENGINE=InnoDB;

-- ------------------------------------------------------------------
-- identities: the sentry. Sign-in order is standing law:
--   Google -> GitHub -> Meta -> Apple
-- sentry_rank records that order (1 = first). One user, many
-- federated identities; provider_subject is the provider's own
-- subject id — an identifier, not a credential.
-- ------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS identities (
  id               INT UNSIGNED NOT NULL AUTO_INCREMENT,
  user_id          INT UNSIGNED NOT NULL,
  provider         ENUM('google','github','meta','apple') NOT NULL,
  provider_subject VARCHAR(255) NOT NULL,
  sentry_rank      TINYINT UNSIGNED NOT NULL,      -- google=1 github=2 meta=3 apple=4
  linked_at        TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  UNIQUE KEY uq_identity_provider_subject (provider, provider_subject),
  KEY idx_identity_user (user_id),
  CONSTRAINT fk_identity_user FOREIGN KEY (user_id)
    REFERENCES users (id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ------------------------------------------------------------------
-- extensions: the PBX seats. One extension per user per context.
-- greeting_pointer is a PATH to the greeting asset (a file), never
-- audio stored in the DB.
-- ------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS extensions (
  id               INT UNSIGNED NOT NULL AUTO_INCREMENT,
  user_id          INT UNSIGNED NOT NULL,
  extension        VARCHAR(16)  NOT NULL,          -- '100' | '101' | '102' | ...
  context          ENUM('studios','film') NOT NULL DEFAULT 'studios',
  sip_uri          VARCHAR(255) NULL,              -- e.g. sip:nicole@sip.linphone.org
  greeting_pointer VARCHAR(255) NULL,              -- path to greeting file asset
  is_active        TINYINT(1)   NOT NULL DEFAULT 1,
  created_at       TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  UNIQUE KEY uq_extensions_extension (extension),
  KEY idx_extensions_user (user_id),
  CONSTRAINT fk_extensions_user FOREIGN KEY (user_id)
    REFERENCES users (id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ------------------------------------------------------------------
-- sessions: identified by sigHex only. No bearer tokens, no
-- session secrets — a session row proves a signed manifest pass
-- happened; it cannot be replayed as a credential.
-- ------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS sessions (
  id             BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  user_id        INT UNSIGNED NOT NULL,
  session_sig_hex CHAR(96) NOT NULL,
  client_pointer VARCHAR(255) NULL,                -- which front/stage (widget, app, bar) — a label, not a secret
  issued_at      TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
  expires_at     TIMESTAMP NULL,
  revoked_at     TIMESTAMP NULL,
  PRIMARY KEY (id),
  UNIQUE KEY uq_sessions_sig (session_sig_hex),
  KEY idx_sessions_user (user_id),
  CONSTRAINT fk_sessions_user FOREIGN KEY (user_id)
    REFERENCES users (id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ------------------------------------------------------------------
-- call_messages: Rung 1's paper trail. Lum answers, takes a
-- message, transcribes it — the DB stores POINTERS to the audio
-- and transcript files in the workspace, plus the summary text.
-- Audio and transcripts themselves are files, never blobs here.
-- ------------------------------------------------------------------
CREATE TABLE IF NOT EXISTS call_messages (
  id                 BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
  extension          VARCHAR(16)  NOT NULL,        -- the door that was knocked on
  caller_pointer     VARCHAR(255) NULL,            -- caller's number/URI as presented
  audio_pointer      VARCHAR(255) NULL,            -- path to recorded message audio
  transcript_pointer VARCHAR(255) NULL,            -- path to transcript file
  summary            TEXT         NULL,
  handed_to_user_id  INT UNSIGNED NULL,            -- whose hands it landed in
  created_at         TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (id),
  KEY idx_callmsg_ext (extension),
  CONSTRAINT fk_callmsg_user FOREIGN KEY (handed_to_user_id)
    REFERENCES users (id) ON DELETE SET NULL
) ENGINE=InnoDB;

-- ==================================================================
-- SEEDS — canon seats (Dec 27, 2026)
-- Verifier/sig values are NOT seeded: they are set by admin.py at
-- account creation and by signed manifest passes. A seed row with
-- a fake hash would be a lie in the store; NULL is the truth.
-- ==================================================================
INSERT INTO lanes (slug, display_name, fqdn) VALUES
  ('studios', 'Pirate Daddy Studios', 'piratedaddystudios.games'),
  ('film',    'Pirate Daddy Film',    NULL),  -- CANON-FILL: Film FQDN attach is Geoffrey's call
  ('third',   'Third FQDN identity',  NULL)   -- CANON-FILL: third FQDN unnamed — his call, pending
ON DUPLICATE KEY UPDATE display_name = VALUES(display_name);

INSERT INTO users (username, display_name, lane_id, email) VALUES
  ('geoffrey', 'Geoffrey Ward',       (SELECT id FROM lanes WHERE slug='studios'), 'admin@piratedaddystudios.games'),
  ('lum',      'Lum',                 (SELECT id FROM lanes WHERE slug='studios'), NULL),
  ('nicole',   'Nicole Buzynski',     (SELECT id FROM lanes WHERE slug='studios'), 'nicole@piratedaddystudios.games')
ON DUPLICATE KEY UPDATE display_name = VALUES(display_name);
-- Notes on the seeds:
--  * Geoffrey's email is the admin@ ROLE address — the system's
--    face. His personal email stays private and is never seeded.
--  * Lum's email is NULL: an AI seat, no mailbox. She answers; she
--    does not receive mail.
--  * Nicole = Girl Daddy, social lead/handler, ext 102 (below).

INSERT INTO extensions (user_id, extension, context, sip_uri, greeting_pointer) VALUES
  ((SELECT id FROM users WHERE username='geoffrey'), '100', 'studios', NULL, NULL),
  ((SELECT id FROM users WHERE username='lum'),      '101', 'studios', NULL, 'voip/lum-answering-greeting-v1.mp3'),
  ((SELECT id FROM users WHERE username='nicole'),   '102', 'studios', 'sip:nicole@sip.linphone.org', NULL)
ON DUPLICATE KEY UPDATE context = VALUES(context);
-- Geoffrey's own sip_uri stays NULL until his Linphone signup
-- password lands (the secure-card gate) — the store records the
-- truth, not the plan.

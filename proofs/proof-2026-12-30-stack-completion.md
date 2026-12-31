# Proof — Stack Completion Pass (NGINX primary, MariaDB strict, FQDN showcase)

Date: Wed Dec 30, 2026, ~22:53 EST · Order: Geoffrey — "Okay stop — the only thing you are missing is…" (the substrate stack, completed to his list), plus two alignment notes folded in at 22:54 EST (Ubuntu 26 LTS pairing + per-FQDN reverse topology; CSS parallax / NPM JavaScript + WebGPU / Destiny Child feed). Lane: Lum (orchestrator) + this crew. Context: [`proof-2026-12-30-one-lane-alignment.md`](proof-2026-12-30-one-lane-alignment.md), [`proof-2026-12-30-plugin-system.md`](proof-2026-12-30-plugin-system.md), [`proof-2026-12-30-netplan-npm-ttl.md`](proof-2026-12-30-netplan-npm-ttl.md).

Everything below is STAGED, not deployed — no node exists yet (the one RED: Oracle VM provisioning, the Professor's console steps). No live installs, no Cloudflare touches, no RED gates crossed.

---

## 1. What was missing (his list, verbatim sense)

CSS · HTML5 · JavaScript · WebGPU · Python · a strict SQL database (MariaDB) · a community MySQL hardening script · certbot signing off at NGINX · NGINX as its own encapsulated web server · the enterprise install through NPM · the FQDN sites as static embedded showcase pages (latest Spotify / latest Instagram post / latest art piece).

## 2. The hardening script — chosen, read, forked

**Chosen: the DevSec Hardening Framework's MySQL hardening role** — `roles/mysql_hardening` inside `dev-sec/ansible-collection-hardening` (5,584 stars, 844 forks, Apache-2.0, pushed the same day — the maintained successor to the archived standalone `dev-sec/ansible-mysql-hardening` role).

**Verified by reading it, not by its README's promise:**

- `defaults/main.yml`: `mysql_remove_remote_root: true`, `mysql_remove_anonymous_users: true`, `mysql_remove_test_database: true`, plus hardened server options (secure-auth, local-infile=0, skip-symbolic-links, secure-file-priv, safe-user-create, skip-show-database).
- `tasks/mysql_secure_installation.yml`: the role **fails closed** if the root password is still its placeholder; sets the root password (`host_all`), installs a mode-0400 `~/.my.cnf`, deletes the test database, deletes anonymous users, and deletes every `root` row whose host is not localhost / 127.0.0.1 / ::1 — no remote root.
- Role README requires "an existing installation of MySQL **or MariaDB**" and its tasks branch explicitly on MariaDB ≥ 10.4 — it fits a strict MariaDB install.
- Bonus fit, noted not adopted here: the same collection carries the community `nginx_hardening` role, if the Professor ever wants the edge hardened by the same hand.

**Forked per the vendor rule:** `gh repo fork dev-sec/ansible-collection-hardening --clone=false` → `eggie-admin/ansible-collection-hardening`; `isFork=true` verified by API read-back. The lane installs the collection from the fork, never from upstream or Galaxy.

**Staged for MariaDB** (all in `mirror/deploy/`):

- `mariadb-lane.cnf.template` — the strict drop-in: `STRICT_TRANS_TABLES,…` sql_mode, InnoDB, utf8mb4, `bind-address = 127.0.0.1` (lane-only, never public/LAN/tailnet), local-infile off, symbolic links off, secure-file-priv empty.
- `mysql-hardening-playbook.yml` — applies `devsec.hardening.mysql_hardening` with all three removals on; the root password is read at run time from `/srv/luhm/secrets/mariadb.root` (pointer-only in the SoT, value never in git/chat/SQL).
- `install-mariadb.sh` — the sealed step: fails closed if the secret file is missing or not mode 600 → apt install → render drop-in → restart → collection from our fork → playbook → **seal check** (anonymous users + non-local root + test DB must all count zero, or the step fails loudly).

## 3. NGINX primary — Caddy demoted, annotated, kept

`mirror/deploy/nginx-lane.conf.template` rewritten as the PRIMARY and the lane's encapsulated web server:

- **Certbot signs off at NGINX**: the header carries the sealed issuance flow (`certbot certonly --nginx` for every lane name, authenticator-only so it never rewrites the file; cert paths are certbot's own), renewal by `certbot.timer`, proven once by `certbot renew --dry-run`. Let's Encrypt only, per canon.
- **Vhosts carried over and completed**: `stream.` (:8787), `gen.` (:7801), `genapi.` (:8188) as before — plus `term.` (:7681, ttyd read-only), which the old nginx alternative lacked, the dark `api.` façade, port-80 ACME/redirect, and default-drop servers.
- **New: the apex showcase vhost** — `piratedaddystudios.games` + `www.`, public by design, serving the static embed page from `/srv/luhm/showcase` with TTL-law headers (page revalidates, versioned assets cache 86400).
- **Per-FQDN reverse topology made explicit** (22:54 alignment): a map block at the top of the template — FQDN → focus → upstream/source — with the repo layout mirroring the map, and the showcase's notes homed in GitHub (`deploy/showcase/README.md`).

`Caddyfile.template` header rewritten: **ALTERNATIVE — demoted**, retained annotated, with the correction cited. Every other "Caddy primary" claim in the package was brought into line in the same pass: `ONE-LANE-RUNBOOK.md` (companion line, TTL table, onboarding step 5, bring-up order, watch-terminal section), `ONE-LANE-INVENTORY.md` (companion line), `balancer/README.md` (NGINX stays the edge; cluster-delta step now edits the nginx template), `mirror/README.md` (proxy rows swapped, three new rows added).

## 4. The enterprise install runs through NPM

`mirror/deploy/bootstrap-lane.sh` (new) is the bring-up driver — packages → certbot issuance → NGINX render + `nginx -t` → MariaDB sealed step → workspace clone + stream → status — and the mirror `package.json` is its npm home: `npm run deploy:bootstrap`, `npm run deploy:mariadb`, `npm run deploy:check` (all staged; `deploy:check` runs clean in the sandbox). `bootstrap-lane.sh` fails closed when `LANE_HOME_CIDR` is unset: an unknown range leaves the gate closed, never open.

## 5. The FQDN showcase — one static template

`mirror/deploy/showcase/index.html` + `README.md` (the notes live in GitHub, per his alignment):

- **Percent layout only** (widths %, heights vh/vmin, one wrapping flex row), minimal chrome (header, three panels, one footer line), house style matched to the Pages site (ground `#0a0a0c`, Georgia serif, amber `#ffb43c`).
- **Spotify**: the real Pirate Daddy Radio embed — channel `all-vibes` (`6s4oqg37MKeqMnRXtGTEbP`, from the Radio Toy Space record), with the full channel-ID list commented into the slot for swaps; playlist contents follow Spotify on their own.
- **Instagram**: the official embed block for @eggiebagelface with `__INSTAGRAM_POST_URL__` placeholders clearly marked in both spots — Instagram has no "latest post" embed, so the permalink rotates by hand today (a future bot rewrites exactly that slot).
- **Latest art**: `__LATEST_ART_IMAGE__` / `__LATEST_ART_TITLE__` / `__LATEST_ART_LINK__` placeholders, public-lane work only.
- Static-checked: HTML parses with balanced tags; no scripts of ours on the page (platform embed code only).

## 6. Alignment notes folded in (22:54 EST)

- **Ubuntu 26 LTS on BOTH stacks, cloned as a pair** — stated in the runbook's new stack section, in `PLUGIN-SYSTEM.md`'s substrate, and in `bootstrap-lane.sh`'s header: the Oracle VM stack and the GitHub workspace stack are Ubuntu 26 LTS aligned; the VM is a clone of the workspace stack.
- **Reverse topology per FQDN** — the NGINX template's map block (§3) and the runbook's stack section state it; repo layout mirrors it.
- **Simple embed system, notes in GitHub** — `deploy/showcase/` (§5).
- **CSS parallax** named as a house technique in both the runbook stack section and the `PLUGIN-SYSTEM.md` substrate (the Lum Hangout's layered-parallax trick is the reference build).
- **NPM JavaScript + WebGPU** named as the live layer's full alignment; **live 3D is the WebGPU lane's purpose, fed by the Destiny Child mutation pipeline** (Drive vault donor, mutated, never raw as final) — substrate, both documents.

## 7. Webmin — left open, on purpose

Recorded in the runbook's stack section in his words: "we might move to Webmin eventually. I don't know if we need to do that." **Not adopted, not installed, not staged.** It stays a question until he rules.

## 8. Verification (sandbox, static — the package's standing caveat)

- `npm run deploy:check`: `bash -n` clean on `bootstrap-lane.sh`, `install-mariadb.sh`, `bootstrap-vm.sh`.
- `package.json` parses as valid JSON with the new scripts.
- `mysql-hardening-playbook.yml` YAML-parses.
- NGINX template rendered with test values: zero leftover placeholders, braces balanced (20/20), all nine server blocks present (apex, stream, gen, genapi, term, api, port-80, 2× default-drop). No nginx binary exists in the sandbox — `nginx -t` remains an on-node bring-up step, as with every template in this package.
- Fork verified: `eggie-admin/ansible-collection-hardening`, `isFork=true`.
- Nothing deployed, nothing installed anywhere, Cloudflare untouched, no gate crossed.

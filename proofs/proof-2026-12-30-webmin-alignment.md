# Proof — Webmin alignment (staged)

*Wed Dec 30, 2026 ~23:08 EST. Ordered by Geoffrey: Webmin makes
sense as the web-based VM-backend manager — root privileges, the
repo pulled into apt, install + setup are the accepted cost — but
he does NOT like Webmin's own web server, so keep it simple: align
Webmin to the NGINX server, with the MariaDB / Python / uv / Gradle
stack managed through it. Confirming experience note, same minute:
he used to REPLACE miniserv outright, but found it works better
when miniserv and the front server work together — which is the
pattern staged here.*

## What was staged (nothing installed — no VM stands)

1. **ONE-LANE-RUNBOOK.md**
   - The "Webmin — OPEN QUESTION" line is replaced by the adopted
     pattern, dated ~23:08: **PROPOSED-adopted** (Crown promotes),
     his reasoning in one line — website-handled VM back end, root +
     apt-repo install acknowledged as the cost — and the shape:
     miniserv localhost-only, NGINX fronts it.
   - New **"Webmin bring-up"** section: official apt repo in
     (signing key + `download.webmin.com/download/repository`),
     `apt-get install webmin`; miniserv config keys
     (`bind=127.0.0.1`, `port=10000`, `ssl=0` — TLS terminates at
     NGINX); proxy trust (`referers=admin.piratedaddystudios.games`
     in `/etc/webmin/config`, no webprefix, the gate is NGINX's);
     his experience note dated in as the pattern's justification;
     first login via the lane only (`https://admin.…/`), port 10000
     never opened in any firewall.
   - The reverse-topology parenthetical gains `admin`.
2. **nginx-lane.conf.template**
   - New **`admin.` vhost**: proxies to `127.0.0.1:10000` with the
     Webmin header set (Host, X-Real-IP, X-Forwarded-For/-Proto/
     -Host), gated exactly like `term.` — source range + basic
     auth + `Cache-Control: no-store`, certbot TLS at NGINX.
   - `admin.` added to the per-FQDN topology map, the certbot
     issuance list, and the port-80 server names.
   - Static render check: braces 22/22, **10 server blocks**
     (was 9), zero leftover placeholders. `nginx -t` remains an
     on-node bring-up step (no nginx binary in the sandbox — the
     package's standing caveat).
3. **Daemon inventory**
   - HEADLESS-SPELLS.md gains row 9: `webmin.service` (miniserv),
     vendor apt repo (the vendor rule's apt-shaped case, no GitHub
     fork), GPL-3.0 family.
   - Count annotation, dated: the altar-prep inventory counted
     12 units (10 services + 2 timers); Webmin makes it **13 units
     (11 services + 2 timers)**. A matching addendum is appended to
     proof-2026-12-30-altar-prep.md — appended, never rewritten.

## The shape in one line

NGINX (certbot TLS, source-gated, basic auth, no-store) →
`admin.<lane-domain>` → `127.0.0.1:10000` miniserv, loopback only —
Webmin manages MariaDB / Python / uv / Gradle; its own web server
never faces the lane.

## Honest edges

- PROPOSED-adopted throughout: Crown promotes; this proof stages
  paper, not a running service. Nothing was installed, no host was
  touched, no Cloudflare config was approached.
- Webmin runs as root by design — that is the Professor's named,
  accepted cost, contained by the loopback bind + NGINX gate.

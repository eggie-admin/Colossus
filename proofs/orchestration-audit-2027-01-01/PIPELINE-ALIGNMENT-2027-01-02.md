# PIPELINE ALIGNMENT — Jan 2, 2027 (seal addendum)

Geoffrey's order, Jan 2, 2027 ~01:34 EST: align the local system to the
full pipeline — reverse proxy → forward-facing proxy → HTTPS to
fully-qualified domain names, web traffic out through the forward
proxy, Netplan aligned, dev-doc quick starts pulled and mutated to
canon, hard-coded as YAML/config — and seal it under the Never-Again
List (§7 of the Final Architecture Pass) so he never has to do or say
it again. Dictation resolutions, said aloud in chat: "peroxy" =
**proxy**; "agi-admin" = **eggie-admin**.

## What was inspected (facts, this sandbox cell)

- The pass ran inside the disposable sandbox cell (`htch-runtime`),
  NOT the VM of record. The VM spec of record stands unchanged:
  **Ubuntu 26 LTS headless minimal, tasksel first** (the cell's own
  readout is not the spec and is not recorded as one).
- Privilege: the cell runs the agent as **root directly** — no
  eggie-admin account exists here, the sudo group is empty, and
  `/etc/sudoers.d/` holds only the stock README. There is no sudo
  layer to align in this cell; the posture of record is staged as
  config (below) for the node, where provisioning owns user creation.
- NGINX: installed, systemd-**enabled, inactive** in the cell (the
  known disposable-VM churn pattern; the convergence package is the
  fix of record, unchanged by this pass).
- Forward proxy: the cell's egress already rides a **platform-imposed**
  forward proxy (environment + apt proxy config point at the sandbox
  egress proxy). That proxy is the platform's, not ours, and was not
  touched or claimed.
- Netplan: binary present; **`/etc/netplan/` is empty** in the cell;
  networking is spawnd-managed (static runtime resolv.conf, nspawn).
  Applying Netplan here would reconfigure the sandbox's plumbing, not
  the node's — staged, not applied (below).

## Docs pulled and mutated

- NGINX reverse-proxy quick starts (nginx.org pattern: `server` block,
  `proxy_pass`, forwarded headers; `nginx -t` before reload) — mutated
  to canon: HTTPS only, FQDN names of record, IPv6, fail-closed
  default, Let's Encrypt cert paths.
- Netplan official examples (networkd renderer, `routes:`-based
  default gateway — deprecated `gateway4` not used, dual-stack) —
  mutated to canon tokens.
- Squid forward-proxy quick-start pattern (http_port + ACLs) — see the
  one honest substitution below.

## What was staged (Colossus `mirror/deploy/pipeline-alignment/`)

Configs as files, not prose:

| File | What it is |
|---|---|
| `nginx-reverse-proxy.conf` | Inbound lane: fail-closed default servers (444), ACME + HTTP→HTTPS redirect for names of record, TLS policy (LE paths), proxy header/timeout policy, radio vhost |
| `squid-forward-proxy.conf` | Outbound lane: source-network ACLs (loopback/tailnet/home), CONNECT to 443 only, deny-all tail, no cache |
| `proxy-env.sh` | Agent-shell egress env pointing at the forward lane |
| `netplan-50-luhm.yaml` | Node network: networkd, DHCPv4/v6 + RA, DNS tokens (node PowerDNS first), mode 600 at install |
| `admin-posture.yaml` | eggie-admin + `agents` group sudo posture, key-only SSH (cloud-init fragment) |
| `apply-pipeline.sh` | One-command apply on the node: renders tokens from environment, validates each layer before applying it, aborts on any failure |
| `README.md` | Topology, the Squid reasoning, canon locks, honest state |

**One honest substitution, named:** stock NGINX cannot forward-proxy
HTTPS (no CONNECT support without a third-party module, and canon
bolts no third-party modules onto the reverse proxy). The forward lane
is therefore a dedicated forward proxy (Squid) and NGINX remains the
reverse proxy — one tool per lane, the pipeline shape Geoffrey ordered
unchanged.

**Validation evidence (run in the cell, validation only):**
`nginx -t` on the rendered reverse-proxy config — **successful**
(against throwaway P-384 validation certs in /tmp, deleted after;
never deployed — deployed TLS is Let's Encrypt only). The config uses
the portable `listen … ssl http2` form after the cell's NGINX 1.24
rejected the 1.25.1+ `http2 on;` directive. `netplan generate`
against a root-dir copy of the rendered YAML — **exit 0**, produced
the networkd unit. Both YAMLs parse clean; `apply-pipeline.sh` passes
`bash -n`. Squid's own `squid -k parse` runs on the node (Squid is not
installed in the cell) — recorded as node-side validation, not claimed
here.

**Cloudflare: not touched.** No config read or written; the public
side remains DNS of record, verified read-only in prior passes. The
Let's Encrypt wildcard / DNS-01 question stays gated on ruling **C1**
— named here again, not acted on.

## Never-Again List — §7 addendum entry (sealed by this pass)

> **11. Pipeline alignment** — reverse proxy → forward proxy → HTTPS
> FQDNs, Netplan, proxy egress, admin posture: the config set of
> record lives in `mirror/deploy/pipeline-alignment/` and lands with
> one command (`apply-pipeline.sh`). Geoffrey never re-explains the
> pipeline shape again; Lum renders, validates, and applies it.

## Residual (exact)

- **Node-side apply** — the staged set lands when a node of record
  runs `apply-pipeline.sh`: gated on HARD-BLOCK #1 (Oracle) for the
  always-on node, or any real-iron boot. Agent-movable the moment a
  node exists; nothing further is owed by Geoffrey.
- **Squid validation** — `squid -k parse` on the node at apply time
  (apply script runs it before restarting the service; fail-closed).
- **Render values** — `HOME_RANGE`, `RADIO_UPSTREAM_PORT`, the node
  NIC name and DNS addresses are read from the node at apply time by
  the script; none were guessed into the record.
- **C1 (Cloudflare)** — unruled; the wildcard/DNS-01 lane stays shut
  until his word. Unchanged by this pass.

Nothing public was posted. No secrets appear in any file in this pass —
render tokens and pointers only.

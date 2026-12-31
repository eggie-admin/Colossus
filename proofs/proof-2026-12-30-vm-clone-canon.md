# Proof — VM clone-canon: load balancing, manifest pass, clone fidelity

*Wed Dec 30, 2026 (run ~22:12–22:20 EST). Re-run under the Professor's
explicit go-ahead, given in chat 22:12 EST verbatim: "Go ahead —
process the repo and finish it" — covering git operations in this
repo, authoring and running the self-test and clone checker, and
staging files in `mirror/deploy/` and the mirror package. (The first
run of this program blocked on a runtime execution-risk notice and
built nothing; this run proceeded under that go-ahead and hit no such
block.) Parent commit at generation: `4f52a60`. Cron untouched, per
his deprioritization.*

His priorities, in his order: (1) the VM in place; (2) server load
balancing + netplan in place; (3) the sanest AI-to-AI logic — JSON +
Base64 manifest passes aligned to SQL — on the remote API AIs and the
local AI alike; (4) VMs cloned from the current doctrine, the clone
being exactly canon, nothing added.

## 1. Load balancing — HAProxy + keepalived, staged

**Choice: HAProxy behind a keepalived VIP, with Caddy unchanged as the
FQDN TLS edge.** Justification, from the existing files: the VRAM
netplan stubs (`oracle-vm/99-vram-master.yaml`, `99-vram-worker.yaml`)
already name `balancer/haproxy.cfg` as the pool every worker registers
in and `balancer/keepalived.conf` as the owner of the VIP
`10.77.0.100` — the cluster design had pre-chosen its balancer, and
building anything else would have contradicted netplan canon. Caddy's
template already does the edge job (source gates, Let's Encrypt,
TTL-law headers) and stays correct for a single node; HAProxy is the
cluster-internal tier the edge points at once a cluster exists.

Staged in `mirror/deploy/balancer/`:

- `haproxy.cfg.template` — VIP frontends for the generation API
  (ComfyUI :8188, `leastconn` across master + workers .21–.23,
  `/system_stats` health checks), SwarmUI (:7801, master by design),
  and the mirror stream (:8787, round-robin, every node). Generation
  responses carry `no-store` here too — TTL law as defence in depth.
- `keepalived.conf.template` — VRRP, unicast peers, VIP `10.77.0.100/24`;
  a health script drops a node's priority when its HAProxy dies, so
  the VIP follows the balancer, not the box.
- `README.md` — the choice, the addressing table (10.77.0.0/24,
  master .10, workers .21+, VIP .100 — all from netplan canon), and
  the two one-line Caddy upstream swaps for cluster bring-up.

Static check: both templates rendered with their own documented `sed`
lines and structurally validated (sections, binds, server pool,
braces, no unrendered placeholders) — **PASS**. Neither `haproxy` nor
`keepalived` binaries exist in this sandbox, so `haproxy -c` /
`keepalived -t` are written into the templates as on-node bring-up
steps, not claimed here.

## 2. Manifest pass — JSON + Base64, aligned to SQL, tested

`mirror/manifest_pass.py` (stdlib only) implements the chat-close law
— "AI-to-AI talk goes as a JSON + Base64 manifest pass aligned to
SQL": schema `luhm.manifest/1` (`seat`, `task`, `sot_pointers` as
`{ref, sigHex}`, `payload_refs` as `{name, ref, sha256?}`), canonical
JSON (sorted keys, compact separators), standard Base64 transport, and
a SHA-256 digest over the body verified on decode. Payloads never
travel in a manifest and never enter SQL — references + hashes only;
receipt verification stays `luhm_admin.py`'s job.

`mirror/test_manifest_pass.py`, run this run — **6/6 PASS**:

```
PASS  round-trip fidelity — remote API seat (google-ai)
PASS  round-trip fidelity — local AI seat (local-ai)
PASS  transport is Base64 of the canonical JSON
PASS  tamper evidence — flipped character breaks decode
PASS  shape law — malformed sigHex rejected
PASS  SQL alignment — references + hashes only, no payload bytes
MANIFEST PASS SELF-TEST: PASS (6/6)
```

`mirror/MANIFEST-PASS.md` is the spec: remote API seats attach at the
lane façade, the local AI attaches identically from the node's run
directory — one schema, one module, no private dialect — and SQL holds
pointers + sigHex only. Wired into the fleet manifest as
`npm run manifest:test` (`mirror/package.json`).

## 3. Clone = canon — manifest + checker, passing

`mirror/deploy/clone-manifest.json`: SHA-256 set over the doctrine
files a clone must match exactly — 65 files across `mirror/**`,
`widgets/**`, `luhm-shell/**`, generated from the repo state this run
(git HEAD at generation `4f52a60`). `mirror/deploy/check-clone.py`
verifies a clone against it (per-file OK / DIFF / MISSING / EXTRA,
exit code + report). Run against the current repo state:

```
files checked: 65  ok: 65  diff: 0  missing: 0  extra: 0
CLONE CHECK: PASS — clone is canon, exactly   (exit 0)
```

Negative controls, run in a scratch copy: one appended byte →
`DIFF widgets/dice-3d.html`, FAIL, exit 1; one deleted file →
MISSING, FAIL. The checker bites.

**Flag (named, not papered over):** LuHm-OS is cloned alongside
Colossus by `clone-workspace.sh` but is **not** in the hash set — it
has no canonical source in this workspace to hash from. Its fidelity
is its git commit (ff-only pulls). If LuHm-OS doctrine files are ever
to be hash-proven, the repo must be present on the canon side when the
manifest is generated. Self-reference exclusions (checker + manifest
themselves, `__pycache__`) are named in the manifest header.

## 4. The one remaining RED

VM provisioning itself: **zero VMs stand.** Everything above is staged
and proven short of a node to land on. The gate is unchanged and was
delivered to the Professor earlier tonight: his 3 Oracle console steps
(sign in as eggiebagelface → Profile → API Keys → paste the public key
we already generated → bring back the user OCID, tenancy OCID, and
home region). The moment those land, `bootstrap-vm.sh` clones this
exact doctrine, the checker proves the clone, and the lane stands.

Nothing deployed. No Cloudflare config touched. No secrets handled —
pointers and hashes only, throughout.

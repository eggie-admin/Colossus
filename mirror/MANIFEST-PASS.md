# The Manifest Pass — how the mesh talks to itself

*Wed Dec 30, 2026. Implements the standing canon (AGENTS.md, chat-close
law): "AI-to-AI talk goes as a JSON + Base64 manifest pass aligned to
SQL." Module: [`manifest_pass.py`](manifest_pass.py). Proof of
fidelity: [`test_manifest_pass.py`](test_manifest_pass.py) — 6/6 checks
pass, including round-trips for a remote API seat and the local AI.*

> **Dialect of record (reconciled Jan 1, 2027 — Final Cast Run; audit
> gap 6 closed):** the task-manifest dialect of record for live traffic
> is **`luhmOs.aiTaskManifest.v2`** (law: `doctrine/aiManifestFormatV1.json`,
> PROPOSED_CANON_LAW; brief: CANON_BRIEF §4), carried by the goddess-sidecar
> pipeline (`mirror/goddess-sidecar/`) with receipts as
> `luhmOs.providerExecutionReceipt.v1`. The `luhm.manifest/1` schema in
> this document is this module's **mirror-transport envelope** — the
> Base64 canonical-JSON carriage format (pointers + sigHex only) — a
> different layer from the task dialect. `luhm.manifest/1` is never
> emitted as a task manifest, and `luhmOs.aiTaskManifest.v2` is the only
> schema a live lane emits as current.

## The contract

When any seat hands work to any other seat, it sends a **manifest**:
a small JSON object (schema `luhm.manifest/1`), carried as standard
Base64 of its canonical UTF-8 encoding (sorted keys, compact
separators). A manifest names:

- `seat` — who is sending (lum, urd, skuld, yume, google-ai, local-ai, …)
- `task` — one line: what is being asked
- `sot_pointers` — the SQL source-of-truth entries that authorize and
  anchor the work, each as `{ref, sigHex}` — a pointer plus its ECDSA
  receipt, **never the underlying value**
- `payload_refs` — where the actual material lives, each as
  `{name, ref, sha256?}` with a lane scheme (`git:`, `drive:`, `vm:`,
  `https:`) — a reference plus a hash, **never the payload**
- `sha256` — digest of the canonical body; the receiver verifies it on
  decode, so a manifest altered in transit does not pass

## Who attaches, and how

**Remote API AIs** (the class-A lane — Google AI, OpenAI, Copilot and
peers from `deploy/ONE-LANE-INVENTORY.md`) attach at the lane façade:
outbound, the lane wraps the request in a manifest and sends the
Base64 string as the message body; inbound, the reply is expected in
the same form and is decoded + digest-verified before any seat acts on
it. A reply that fails validation is a rejected key's cousin: a fact
to report, not a puzzle to retry around (runbook failure law).

**The local AI** (on the node — the mirror's own agent layer) attaches
identically, minus the network: it reads and writes the same Base64
manifests to the node's run directory and to the SoT admin flow. Same
schema, same module, same digest law — the local seat gets no private
dialect. That is the point of one contract: a manifest written by the
local AI is byte-identical in form to one written by a remote API seat,
so any seat can verify any other's pass without translation.

## SQL alignment

The SQL state file (`luhm-dev/luhm-sot.db`, administered only via
`luhm_admin.py`) is the alignment layer, and the rule is the standing
one: **pointers + sigHex only, never raw secrets, never payloads.**
A manifest's `sot_pointers` are exactly the rows the SoT holds; the
manifest adds no data the SoT doesn't already name, and the SoT never
grows a copy of anything a payload ref points at. Verification of a
sigHex against its SoT receipt is `luhm_admin.py`'s job — the
transport validates shape and digest, the SoT validates authority.

## TTL note

Manifests are working papers, not records: on the node they live in
temp/run space under the lane's TTL law (24 h scratch, emptied by
schedule — `deploy/ONE-LANE-RUNBOOK.md`). The durable trace of a pass
is its SoT pointer, which outlives the manifest that carried it.

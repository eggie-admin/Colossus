# Clone-readiness judgment — Skuld's seat (architecture/R&D)

**Date:** Fri Jan 1, 2027 (EST) · **Order:** Geoffrey's seat allocation —
"when Skuld feels it's ready she clones the GitHub to Oracle and sets
that up with an unassisted AI Ubuntu 26... just clone the fucking thing."
His OS words, recorded as stated: **"unassisted AI Ubuntu 26"** (the
package of record already targets Ubuntu 26.04 ARM, `cloud-init-ubuntu26.yaml`).
**Basis:** the alignment gate gap list in
`~/workspace/orchestration-audit-2027-01-01/AUDIT-GITHUB-WORKSPACE-ALIGNMENT.md`
(gate verdict at audit time: NOT PASSED), re-checked against tonight's
later work.

## Verdict: NOT READY — the studio is ready; the gate is not.

The Crown Cathedral studio build itself is green: verified on the bench,
landed byte-identical in the GitHub record tonight, and the clone package
now carries it (see `STUDIO-CLONE-PACKAGE.md` in `mirror/deploy/oci-bot/`).
What is not ready is the workspace-as-clone-source: five gate items stand
open and two are only partial, and one of the open items is a Crown
decision no seat can make for Geoffrey. Cloning now would freeze a
divergent source of truth onto the VM and call it canon — the exact
failure the gate exists to prevent.

Independently of this verdict: **the clone cannot fire at all until
HARD-BLOCK #1 closes** — no user OCID, tenancy OCID, or home region
exists anywhere in the workspace or the GitHub record. That is a
dependency (Geoffrey's console paste), not a decision any seat can take.

## The ten gate items, one by one

| # | Item | State after tonight |
|---|------|---------------------|
| 1 | Regenerate `clone-manifest.json` at HEAD; adjudicate the 8 DIFFs; `check-clone.py` passes | **OPEN.** Tonight's commits (widget seal `81b5eb8`, this studio landing) moved HEAD again. Regeneration must be the *last* step before the clone fires, after items 2–3 land, or it re-stales on the next commit. Deliberately not regenerated in this pass. |
| 2 | Land tonight's untracked Colossus work (eSIM status doc, `widgets/batsu-widget-system/`) | **OPEN** — untouched by this pass; they sit in the working tree of the same repo this judgment commits to, listed here so the record says so plainly. (The studio landing is separate, new work and is committed.) |
| 3 | Bring tonight's non-repo deliverables into the GitHub record | **PARTIAL.** The studio build — the worst case, living in ephemeral `/tmp` — is now in the record. The orchestration audits, radio genre manifest, Sex Metal Barbie package, title cards, inflection set, and `madness-femme-fatale/` remain outside any repo. |
| 4 | Reconcile `currentSourceTruthV3` to one copy of record | **OPEN.** Two divergent copies still stand (canon 86 keys vs LuHm-OS 81 keys). A clone fired today carries the repo copy and silently outvotes the canon copy. This is the single most dangerous open item for clone fidelity. |
| 5 | Machine-layer doctrine (CHAT-OPEN-DEFAULT, MACHINE-LAYER-SPEC) into the GitHub record | **OPEN.** Still only in the non-repo `~/workspace/canon/`. The doctrine every chat opens from would not be in a GitHub-only clone. |
| 6 | Name the manifest transport dialect of record | **CLOSED (engineering ruling, Skuld).** The two names were never in conflict once layers are named: `luhmOs.aiTaskManifest.v2` is the task/SQL-layer manifest schema; `luhm.manifest/1` is the transport envelope the shipped module implements. Tonight's widget-system reconciliation recorded the same layering. Crown confirmation is Geoffrey's, but no engineering ambiguity remains. |
| 7 | Manifest pass carries live traffic; external-provider round-trip proof | **PARTIAL.** The goddess sidecar seam went live tonight (SQL read in the Cast step 1–2 report: `aiManifestStream` 2, `providerReceipt` 2, `taskEnvelope` 3, `taskTransition` 4 — real rows, up from 0/0/1/0). The external-provider leg still stands at `LOCAL_ROUNDTRIP_PASS_EXTERNAL_PROVIDER_BLOCKED`; no provider outside this VM has round-tripped a manifest. |
| 8 | Resolve the duplicate LuHm-OS clone (luhm-clone local branches/dirs) | **OPEN.** Worse tonight, not better: widgetSystemCanonV2 was committed locally in `luhm-clone` and not pushed. One working clone of record (kiosk-git) must be ruled and the other retired or landed. |
| 9 | Land the stragglers (voip/backbone Oracle commit, luhm-mesh-image CI commit, kai9000, babylon-stage) | **OPEN.** The voip/backbone unpushed commit is Oracle prep that exists only locally — it should land before, not after, a clone that claims to carry the Oracle package. |
| 10 | Crown decisions on the uncrowned law (aiManifestFormatV1, widgetSystemCanonV1 STOP/PROPOSED; currentSourceTruthV3 AMBER, promotion=false) | **OPEN — Geoffrey's alone.** He gave full green to the Cathedral *build*; he has not crowned the format law or promoted the source of truth. The gate cannot self-close on uncrowned law unless he rules PROPOSED sufficient for the clone. |

## What would flip this verdict to READY

Items 4, 5, 8, 9 landed; item 2 landed; item 3's remaining trees landed
or explicitly ruled out of clone scope; item 10 answered by Geoffrey
(crown, or PROPOSED-is-sufficient); then item 1 regenerated last and
`check-clone.py` green. Item 7's external leg is the only remainder that
can honestly stay partial — the clone does not depend on a provider
round-trip, and the local seam is already live.

## What this judgment does NOT block

The clone *package* is prepared and one-command-ready (see
`STUDIO-CLONE-PACKAGE.md`). The moment HARD-BLOCK #1 closes and the gate
items above land, the fire sequence is: fill the OCI config → run the
launch loop → the VM self-builds. No further engineering stands between
the paste and the clone.

— Skuld's seat, via Lum's orchestration, Jan 1 2027.

---

## Re-audit addendum — Final Cast Run, Jan 1, 2027 (~23:59 EST)

**Authorization of record:** the Professor's Cast order (Jan 1, 2027,
23:51 EST), the Titan escalation (23:57 EST), and Escalation 2
(23:59 EST). Item 10 is answered by those orders: **PROPOSED is
sufficient** — work that passes the audit merges and deploys.

The ten gate items, re-checked against live evidence tonight:

| # | Item | State at re-audit |
|---|------|-------------------|
| 1 | Clone manifest regenerated; check-clone passes | **CLOSED.** Regenerated at Colossus `1e3b97d`, committed `c6ff27f`: check-clone PASS — 344/344 files, 0 diff, 0 missing, 0 extra |
| 2 | Tonight's untracked Colossus work landed | **CLOSED.** Widgets `9c31edb`; eSIM status in the record (`bf4c678` line) |
| 3 | Non-repo deliverables into the record | **CLOSED** (Final Cast commit `1e3b97d`): orchestration audits, title cards, Sex Metal Barbie production, PROJEKT MELODY document layer (media masters Library-resident — over git's hard limits, disposition in `productions/projekt-melody/README.md`), voice-spells docs, goddess-sidecar, voip/backbone |
| 4 | currentSourceTruthV3 one copy | **CLOSED.** One md5 (`0d9c3bca…`) across canon, luhm-clone, kiosk-git and the GitHub blob; 86 keys; posture unchanged (AMBER / promotion false / STOP) |
| 5 | Machine-layer doctrine in the record | **CLOSED.** LuHm-OS PR #631; §10 supersede via PR #632 (merge `985d85ca`) |
| 6 | Dialect of record | **CLOSED.** Skuld's layering ruling stands; `mirror/MANIFEST-PASS.md` now states it on its face (Final Cast commit `1e3b97d`) |
| 7 | Live manifest traffic | **CLOSED for the local + OpenAI legs.** Ledger after this run's smoke: taskEnvelope 11 / streamEvent 18 / aiManifestStream 10 / taskTransition 20 / providerReceipt 10 — real rows, exact footprints, AMBER ceiling. The CI fixture's Google leg stays unexercised until the Gemini connector (approved tonight, building under the parent) lands |
| 8 | Duplicate LuHm-OS clone resolved | **CLOSED.** Every luhm-clone branch pushed (ahead = 0 on all), both clones' main at `985d85ca`; divergence zero. `capsule/art-site-v1` alone has no remote branch — blocked on the declined `workflow` scope, carried as residual |
| 9 | Stragglers landed | **CLOSED except the scope pair.** kai9000 `9e3dce0`, babylon-stage `0fc55e7`, backbone in Colossus (`1e3b97d`). luhm-mesh-image's CI commit (`90fafd4`) cannot push — it creates `.github/workflows/build-image.yml` and the token lacks the `workflow` scope (same wall as capsule) |
| 10 | Crown decisions | **ANSWERED.** The Cast + Titan + Escalation 2 orders rule PROPOSED sufficient for this run; full-green Professor approval recorded in `proofs/orchestration-audit-2027-01-01/FINAL-CAST-RUN-2027-01-01.md` |

**Re-audit verdict: the gate is READY; the clone still cannot fire.**
The only remaining dependency is HARD-BLOCK #1 — the Oracle console
paste (user OCID / tenancy OCID / home region), which exists nowhere in
the workspace or the record and is the Professor's hand alone. The fire
sequence is unchanged from the judgment above: fill the OCI config →
run the launch loop → the VM self-builds. The two `workflow`-scope
pushes are residuals, not clone blockers (neither tree is clone-source
doctrine).

— Final Cast Run coordinator, Jan 1, 2027.

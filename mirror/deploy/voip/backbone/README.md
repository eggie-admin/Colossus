# Oracle VM — Sanest Approach (audit + reconcile, 2026-11-30)

Professor's order: Render out, Oracle in; VM snapshot + auto-install;
web + file server on the VM; rsync syncing APIs/files to Google Drive;
the workflow should already be in canon — sanity check, hard audit,
reconcile gaps, merge the workflow, deploy.

## Audit verdict — the workflow WAS already in canon
- `~/workspace/luhm-dev/SERVER-BUILD-SPEC.md` (2026-11-22): repo layout,
  Netplan template, package manifest, Cloudflare Tunnel (privatePortal),
  migration order (each step reversible), verify.sh checklist.
- `~/workspace/luhm-dev/ORACLE-INSTANCE-CHECKLIST-2026-11-29.md`: tenancy
  `eggiebagelface`, A1.Flex 2 OCPU/12 GB plan, Ubuntu 26.04 ARM64 (else
  24.04 Minimal), capacity fallback (rotate ADs → 1 OCPU/6 GB), SSH key
  as his Crown step, keep-alive rule, cutover as a separate Crown call.
- Authorization on record (Nov 29): create it, branded Pirate Daddy
  Studios, NO Pay-As-You-Go upgrade. Parked only because the browser
  window never handed back. His Nov 30 order resumes it.

## Gaps reconciled in this pass
1. **Scope narrowed (his Nov 30 word):** this box = **web + file server
   only**. The Nov 22 full creative toolchain (Blender/GIMP/Go) is NOT
   in this install. MCP harness can ride later as a Python service.
2. **Sync corrected:** rsync cannot push to Google Drive or GitHub.
   Sane chain, now in `cloud-init.yaml`'s `luhm-sync.sh` (hourly timer):
   git pull for canon → rsync for local API/file mirrors → **rclone**
   (the rsync-for-cloud tool) syncing files + api-cache to
   `gdrive:LuHm-VM-Sync/`. Drive OAuth is configured once on the box;
   tokens never enter repo/chat. Bonus: hourly sync keeps the Always
   Free instance above Oracle's 7-day idle-reclaim line.
3. **Vendor AI roster reconciled** (his Nov 30 list): Cloudflare AI,
   Google AI, Meta AI, OpenAI, GitHub AI, Copilot, Gemma (local).
   Truth notes: GitHub AI and Copilot are one vendor family (Copilot is
   the product); Cloudflare stays networkOnly with aiAuthority=0 in
   canon regardless of Workers AI existing; "Genma" = Gemma, his local
   agent line via Google AI Edge Gallery on phone/tablet. Muse = Meta
   AI's seat (this app). Recorded in SQL v3 D12.
4. **Render:** status becomes RETIRING — it stays LIVE until the VM
   verifies green and the Professor calls the cutover (checklist §5).
   Nothing is deleted in this pass.

## The snapshot / auto-install
`cloud-init.yaml` in this folder is the VM snapshot recipe: paste it as
user-data in the OCI creation advanced options (or hand it to the
browser run) and a fresh Ubuntu instance boots into: nginx serving
/srv/luhm/www + /files on localhost:8080 (tunnel-fronted), the sync
timer, ufw with SSH only, unattended upgrades, America/Detroit.

## Serving doctrine (Professor, 2026-11-30)
- **Canonical names redirect to a directory.** A name like `/lum` 301s
  to `/lum/` and the directory's index serves — names are directories,
  not bare files. (`www` itself is fine as-is; the apex↔www canonical
  301 already lives at Cloudflare.)
- **Directories are hidden.** autoindex OFF everywhere; dotfiles, .git,
  .env and backup files denied with a plain 404; no listing ever.
- **JavaScript minification for sensitive code.** Sources live in
  `/srv/luhm/www-src`, OUTSIDE the web root and unreachable by URL;
  `luhm-minify.sh` (terser, compress+mangle, NO source maps) is the only
  path into the served tree, and nginx serves only the minified build.
  Honest limit, stated plainly: minification raises the cost of reading
  shipped JS — it is not encryption. Anything truly secret never ships
  to the browser at all; it stays server-side (secrets law).
  The Professor's stated purpose (Nov 30): the same trick as the old
  jQuery minification plugin from his mutated-jQuery/npm work — when
  someone opens devtools or view-source to debug or read his code,
  they meet ONE minified line (the 'encryption line'), not the readable
  run of code. terser's default output is exactly that single line.

## What still needs the Professor (hard stops, by design)
- SSH keypair generation/download at creation (his machine, his key).
- Any Oracle prompt for card, MFA, or Pay-As-You-Go upgrade: STOP.
- rclone `gdrive` OAuth on the box (his Google sign-in, once).
- The mcp DNS cutover off Render (separate Crown, after verification).

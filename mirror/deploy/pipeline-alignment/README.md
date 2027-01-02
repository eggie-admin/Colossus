# Pipeline alignment — the local system on the full canon pipeline

Staged Jan 2, 2027 by the pipeline-alignment pass (Geoffrey's order,
01:34 EST). Seal of record:
`proofs/orchestration-audit-2027-01-01/PIPELINE-ALIGNMENT-2027-01-02.md`.

## The pipeline (one direction each way, one tool per lane)

```
public ──HTTPS/FQDN──▶ NGINX reverse proxy ──▶ node-local services
                       (nginx-reverse-proxy.conf; lane vhosts in
                        ../nginx-lane.conf.template)
agents ──▶ Squid forward proxy ──▶ the web
           (squid-forward-proxy.conf + proxy-env.sh)
host network: netplan-50-luhm.yaml (networkd, dual-stack)
privilege:    admin-posture.yaml (eggie-admin + agents group, key-only)
apply:        apply-pipeline.sh (render tokens from environment,
              validate-then-apply, fail-closed)
```

## Why Squid carries the forward lane

Stock NGINX cannot forward-proxy HTTPS: `ngx_http_proxy_module` is
reverse-only and the CONNECT method needs a third-party module. Canon
bolts no third-party modules onto the reverse proxy, so outbound web
traffic rides a dedicated forward proxy (Squid, source-network ACLs,
CONNECT to 443 only, deny-all tail) and agent shells point at it via
`proxy-env.sh`. NGINX stays what canon made it: the encapsulated web
server and reverse proxy.

## Canon locks honored by every file here

- HTTPS only; port 80 exists solely for ACME + redirect.
- FQDN names of record only (`piratedaddystudios.games` + its named
  subdomains); unknown names are dropped (444), never served.
- IPv6 listeners and dual-stack addressing throughout.
- TLS by Let's Encrypt only; cert paths are certbot's own.
- Fail-closed everywhere: default servers drop, forward ACLs end in
  `deny all`, apply script aborts on any failed check.
- Cloudflare config is NEVER touched by this lane; the public side is
  DNS of record, verified read-only.
- No secrets in any file: render tokens come from the environment at
  apply time; SQL holds pointers + sigHex only.

## State when staged (honest)

These files are STAGED IN THE RECORD, not applied to a live node: the
alignment pass ran inside the disposable sandbox cell (spawnd-managed
networking, platform egress proxy, no Netplan files, agent running as
root with no eggie-admin account), which is not the VM of record and
must not be reconfigured as if it were. On the node of record (Ubuntu
26 LTS headless minimal, per canon), `apply-pipeline.sh` is the one
command that lands the whole set. NGINX syntax of the reverse-proxy
file was proven with `nginx -t` against throwaway validation certs in
the sandbox (validation only — never deployed); the Netplan and admin
YAMLs parse clean. Squid config validation (`squid -k parse`) runs on
the node, where Squid is installed.

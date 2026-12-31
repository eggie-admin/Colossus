# Balancer — VRAM-net load balancing + VIP failover

*Staged Wed Dec 30, 2026. NOT DEPLOYED — no node exists yet (the one RED:
Oracle VM provisioning, the Professor's 3 console steps).*

## The choice: HAProxy + keepalived (NGINX stays the edge)

The cluster design had already made this choice before this package was
written: the VRAM netplan stubs (`oracle-vm/99-vram-master.yaml`,
`99-vram-worker.yaml`) name `balancer/haproxy.cfg` as the pool every
worker registers in and `balancer/keepalived.conf` as the owner of the
VIP `10.77.0.100`. Building the balancer as anything else would have
contradicted the netplan canon. So:

- **NGINX** (`../nginx-lane.conf.template`) remains the single FQDN
  TLS edge — source-gated vhosts, certbot-signed Let's Encrypt,
  TTL-law headers. Nothing about the edge changes for a single node.
  (Edge corrected Dec 30, 2026: NGINX is primary; the Caddy template
  is the retained alternative.)
- **HAProxy** (`haproxy.cfg.template`) is the cluster-internal balancer.
  It listens on the VIP and spreads the generation API (ComfyUI, :8188)
  across master + workers with `leastconn` and `/system_stats` health
  checks, serves SwarmUI (:7801, master-only by design — SwarmUI
  dispatches to the pool), and round-robins the stateless mirror stream
  (:8787) across every node. Generation responses get `no-store` here
  too, as defence in depth under the edge's TTL-law headers.
- **keepalived** (`keepalived.conf.template`) owns the VIP. VRRP with
  unicast peers on the cluster subnet; a health script drops a node's
  priority when its HAProxy process dies, so the VIP follows the
  *balancer*, not the box.

## Addressing (from netplan canon — never improvised)

| Role | Address |
|---|---|
| Cluster subnet | `10.77.0.0/24` |
| Master | `10.77.0.10` |
| Workers | `10.77.0.21`, `.22`, `.23`, … |
| VIP (keepalived) | `10.77.0.100` |

Adding a worker = one netplan stub on the worker (its own `.2x`
address) + one `server` line per pool in `haproxy.cfg`. Nothing else.

## Bring-up deltas at cluster time

1. Render both templates (headers carry the exact `sed` lines) and
   validate on the node: `haproxy -c`, `keepalived -t`.
2. In `../nginx-lane.conf.template` as rendered on the master, change
   exactly two upstreams from localhost to the VIP: `gen.` →
   `10.77.0.100:7801`, `genapi.` → `10.77.0.100:8188`. (The single-node
   default in the committed template stays localhost — it is correct
   until a cluster exists.)
3. Confirm from a second node: `curl http://10.77.0.100:8787/` answers,
   and killing HAProxy on the master moves the VIP within ~5 s.

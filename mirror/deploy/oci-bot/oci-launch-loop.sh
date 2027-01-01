#!/bin/bash
# oci-launch-loop.sh — the Oracle bot (Geoffrey, Dec 24 2026).
# Bot identity: OCI CLI 3.99.1 retry loop. Community-bot check (Dec 24):
# apt carries NO Oracle Cloud capacity bot; npm carries only Oracle's oci-*
# TypeScript SDK libraries; the known community bot (hitrov/oci-arm-host-
# capacity, staged under hidden_files/oci-tools/) is PHP (composer.json) and
# FAILS Geoffrey's Python-alignment rule, on top of its Dec 23 security flag.
# The Python-aligned bot is this loop around the OCI CLI (Python 3.12 venv) —
# the route PROVISIONING-ROUTE.md already chose as primary.
#
# STRICT ALWAYS-FREE ONLY: the only shapes this script may launch are
# VM.Standard.A1.Flex and VM.Standard.E2.1.Micro. Any payment prompt or
# non-free shape stops the run cold.
# Sizing sequence (Professor, Dec 31 2026): launch target is 2 OCPU /
# 12 GB — the current published Always Free allowance (1,500 OCPU-hr +
# 9,000 GB-hr/mo). The sanctioned jump to 4 OCPU / 24 GB (~$27/mo PAYG)
# happens only once the service is live: edit --shape-config then.
# IPv6 (mandatory per DESIGN.md "The package"): the VCN is created with
# --is-ipv6-enabled (Oracle assigns a /56 GUA), the subnet takes a /64
# from it, and the instance launches with --assign-ipv6-ip. Every IPv6
# step is failure-tolerant — a refusal logs a named gap and the run
# continues IPv4 rather than walling.
set -uo pipefail
cd "$(dirname "$0")/../.."
ROOT=$PWD
export OCI_CLI_CONFIG_FILE="$ROOT/hidden_files/oci-config/config"
export SUPPRESS_LABEL_WARNING=True
OCI="$ROOT/tooling/oci-venv/bin/oci"
LOG="$ROOT/hidden_files/bot/bot.log"
STATE="$ROOT/hidden_files/bot/instance.json"
PUBKEY_FILE="$HOME/.ssh/id_ed25519.pub"
mkdir -p "$(dirname "$LOG")"
log(){ echo "[$(date -u +%FT%TZ)] $*" | tee -a "$LOG"; }

# --- Wall check: config must carry real OCIDs + region -------------------
if grep -Eq '<(USER_OCID|TENANCY_OCID|HOME_REGION)_FROM_CONSOLE>' "$OCI_CLI_CONFIG_FILE"; then
  log "WALL: OCI config still has console placeholders (user/tenancy/region). The API key in hidden_files/oci/ (fingerprint 78:26:38:f8:92:fa:09:d3:9d:38:b9:03:ed:8e:c6:c8) must be pasted into the Oracle console (Profile -> API Keys -> Add API Key -> Paste Public Key) and the user OCID, tenancy OCID and home region copied back into hidden_files/oci-config/config. Terminal cannot mint OCIDs. STOP."
  exit 42
fi
TENANCY=$(sed -n 's/^tenancy=//p' "$OCI_CLI_CONFIG_FILE" | tr -d '[:space:]')
$OCI os ns get >/dev/null 2>&1 || { log "WALL: oci os ns get failed — token pull rejected (key not registered in console, or OCIDs wrong). STOP."; exit 43; }
log "token pull OK (oci os ns get verified)"

# --- Network: VCN + IGW + route + security list + public subnet ----------
VCN_ID=$($OCI network vcn list --compartment-id "$TENANCY" --query "data[?\"display-name\"=='eggie-vcn'] | [0].id" --raw-output 2>/dev/null)
IPV6_ON=false
VCN6=""
SUBNET6=""
if [ -z "${VCN_ID:-}" ] || [ "$VCN_ID" = "null" ]; then
  VCN_ID=$($OCI network vcn create --compartment-id "$TENANCY" --cidr-block 10.0.0.0/16 --display-name eggie-vcn --dns-label eggievcn --is-ipv6-enabled true --query 'data.id' --raw-output --wait-for-state AVAILABLE 2>/dev/null)
  if [ -z "${VCN_ID:-}" ] || [ "$VCN_ID" = "null" ]; then
    log "note: VCN create with --is-ipv6-enabled refused; retrying IPv4-only (named gap: VCN IPv6 enablement)"
    VCN_ID=$($OCI network vcn create --compartment-id "$TENANCY" --cidr-block 10.0.0.0/16 --display-name eggie-vcn --dns-label eggievcn --query 'data.id' --raw-output --wait-for-state AVAILABLE)
  fi
  VCN6=$($OCI network vcn get --vcn-id "$VCN_ID" --query 'data."ipv6-cidr-blocks"[0]' --raw-output 2>/dev/null)
  if [ -n "${VCN6:-}" ] && [ "$VCN6" != "null" ]; then
    IPV6_ON=true
    log "VCN IPv6 prefix: $VCN6"
  fi
  IGW_ID=$($OCI network internet-gateway create --compartment-id "$TENANCY" --vcn-id "$VCN_ID" --is-enabled true --display-name eggie-igw --query 'data.id' --raw-output --wait-for-state AVAILABLE)
  RT_ID=$($OCI network vcn get --vcn-id "$VCN_ID" --query 'data."default-route-table-id"' --raw-output)
  ROUTE_RULES='[{"networkEntityId":"'"$IGW_ID"'","destination":"0.0.0.0/0","destinationType":"CIDR_BLOCK"}]'
  INGRESS_RULES='[{"protocol":"6","source":"0.0.0.0/0","tcpOptions":{"destinationPortRange":{"min":22,"max":22}}},{"protocol":"6","source":"0.0.0.0/0","tcpOptions":{"destinationPortRange":{"min":80,"max":80}}},{"protocol":"6","source":"0.0.0.0/0","tcpOptions":{"destinationPortRange":{"min":443,"max":443}}}]'
  EGRESS_RULES='[{"protocol":"all","destination":"0.0.0.0/0"}]'
  if [ "$IPV6_ON" = true ]; then
    ROUTE_RULES='[{"networkEntityId":"'"$IGW_ID"'","destination":"0.0.0.0/0","destinationType":"CIDR_BLOCK"},{"networkEntityId":"'"$IGW_ID"'","destination":"::/0","destinationType":"CIDR_BLOCK"}]'
    INGRESS_RULES='[{"protocol":"6","source":"0.0.0.0/0","tcpOptions":{"destinationPortRange":{"min":22,"max":22}}},{"protocol":"6","source":"0.0.0.0/0","tcpOptions":{"destinationPortRange":{"min":80,"max":80}}},{"protocol":"6","source":"0.0.0.0/0","tcpOptions":{"destinationPortRange":{"min":443,"max":443}}},{"protocol":"6","source":"::/0","tcpOptions":{"destinationPortRange":{"min":22,"max":22}}},{"protocol":"6","source":"::/0","tcpOptions":{"destinationPortRange":{"min":80,"max":80}}},{"protocol":"6","source":"::/0","tcpOptions":{"destinationPortRange":{"min":443,"max":443}}}]'
    EGRESS_RULES='[{"protocol":"all","destination":"0.0.0.0/0"},{"protocol":"all","destination":"::/0"}]'
  fi
  $OCI network route-table update --rt-id "$RT_ID" --route-rules "$ROUTE_RULES" --wait-for-state AVAILABLE >/dev/null
  SL_ID=$($OCI network vcn get --vcn-id "$VCN_ID" --query 'data."default-security-list-id"' --raw-output)
  $OCI network security-list update --security-list-id "$SL_ID" --ingress-security-rules "$INGRESS_RULES" --egress-security-rules "$EGRESS_RULES" --wait-for-state AVAILABLE >/dev/null
  log "VCN created: $VCN_ID"
else
  log "note: existing VCN found — IPv6 state left as-is (OCI CLI 3.99.1 vcn update has no IPv6 flag; enablement happens at VCN creation. Named gap.)"
fi
SUBNET_ID=$($OCI network subnet list --compartment-id "$TENANCY" --vcn-id "$VCN_ID" --query "data[?\"display-name\"=='eggie-subnet'] | [0].id" --raw-output 2>/dev/null)
if [ -z "${SUBNET_ID:-}" ] || [ "$SUBNET_ID" = "null" ]; then
  if [ "$IPV6_ON" = true ]; then
    # Carve a /64 out of the VCN /56: subnet selector 0x07 in the low
    # byte of the fourth hextet (OCI's documented subnet position).
    SUBNET6=$("$ROOT/tooling/oci-venv/bin/python" -c 'import ipaddress,sys; n=ipaddress.IPv6Network(sys.argv[1]); print(ipaddress.IPv6Network((int(n.network_address) + (7 << 64), 64)))' "$VCN6" 2>/dev/null) || SUBNET6=""
    if [ -n "${SUBNET6:-}" ]; then
      SUBNET_ID=$($OCI network subnet create --compartment-id "$TENANCY" --vcn-id "$VCN_ID" --cidr-block 10.0.0.0/24 --ipv6-cidr-block "$SUBNET6" --display-name eggie-subnet --dns-label eggiesubnet --query 'data.id' --raw-output --wait-for-state AVAILABLE 2>/dev/null)
      if [ -n "${SUBNET_ID:-}" ] && [ "$SUBNET_ID" != "null" ]; then
        log "subnet created (dual-stack): $SUBNET_ID ipv6 $SUBNET6"
      else
        log "note: dual-stack subnet create refused; retrying IPv4-only (named gap: subnet IPv6)"
        IPV6_ON=false
        SUBNET6=""
        SUBNET_ID=""
      fi
    else
      log "note: could not derive an IPv6 /64 from VCN prefix $VCN6; creating IPv4-only subnet (named gap)"
      IPV6_ON=false
    fi
  fi
  if [ -z "${SUBNET_ID:-}" ] || [ "$SUBNET_ID" = "null" ]; then
    SUBNET_ID=$($OCI network subnet create --compartment-id "$TENANCY" --vcn-id "$VCN_ID" --cidr-block 10.0.0.0/24 --display-name eggie-subnet --dns-label eggiesubnet --query 'data.id' --raw-output --wait-for-state AVAILABLE)
    log "subnet created: $SUBNET_ID"
  fi
fi

# --- Image: newest Canonical Ubuntu LTS ARM, 26.04 preferred -------------
IMAGE_ID=$($OCI compute image list --compartment-id "$TENANCY" --operating-system "Canonical Ubuntu" --sort-by TIMECREATED --sort-order DESC --query "data[?contains(\"display-name\", 'aarch64')] | [?contains(\"display-name\", '26.04')] | [0].id" --raw-output 2>/dev/null)
if [ -z "${IMAGE_ID:-}" ] || [ "$IMAGE_ID" = "null" ]; then
  IMAGE_ID=$($OCI compute image list --compartment-id "$TENANCY" --operating-system "Canonical Ubuntu" --sort-by TIMECREATED --sort-order DESC --query "data[?contains(\"display-name\", 'aarch64')] | [0].id" --raw-output)
  log "note: no Ubuntu 26.04 ARM image listed; using newest Canonical Ubuntu ARM image $IMAGE_ID"
else
  log "Ubuntu 26.04 ARM image: $IMAGE_ID"
fi

USER_DATA=$(base64 -w0 "$ROOT/hidden_files/bot/cloud-init-ubuntu26.yaml")
SSH_KEY=$(cat "$PUBKEY_FILE")

# --- Launch retry loop: A1.Flex Always Free only --------------------------
IPV6_ARG=()
[ "$IPV6_ON" = true ] && IPV6_ARG=(--assign-ipv6-ip true)
for AD in $($OCI iam availability-domain list --compartment-id "$TENANCY" --query 'data[].name' --raw-output); do
  for attempt in $(seq 1 40); do
    OUT=$($OCI compute instance launch \
      --compartment-id "$TENANCY" --availability-domain "$AD" \
      --shape VM.Standard.A1.Flex \
      --shape-config '{"ocpus": 2, "memoryInGBs": 12}' \
      --image-id "$IMAGE_ID" --subnet-id "$SUBNET_ID" \
      --assign-public-ip true "${IPV6_ARG[@]}" --display-name eggie-oracle-ubuntu26 \
      --metadata "{\"ssh_authorized_keys\": \"$SSH_KEY\", \"user_data\": \"$USER_DATA\"}" \
      --query 'data.id' --raw-output 2>&1) && {
        echo "{\"instance_id\": \"$OUT\", \"launched_utc\": \"$(date -u +%FT%TZ)\"}" > "$STATE"
        log "LAUNCHED Always-Free A1.Flex in $AD: $OUT (state in $STATE)"
        log "NEXT: SSH eggie-admin@<public-ip> (key auth, passwordless sudo); hardening service runs at first boot; then create the Cloudflare A record for the VM host with ttl=86400 (longest settable) via the custom.cloudflare-api token."
        exit 0
      }
    if echo "$OUT" | grep -qi 'OutOfHostCapacity'; then
      log "attempt $attempt in $AD: out of host capacity — retrying"
      sleep 60
    else
      log "WALL: launch failed with a non-capacity error: $(echo "$OUT" | head -c 400). STOP."
      exit 44
    fi
  done
done
log "capacity not found in any AD this run; cron will retry next cycle"
exit 45

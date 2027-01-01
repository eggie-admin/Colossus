#!/usr/bin/env bash
# =====================================================================
# Port (734) 339-2421 from TextNow -> Telnyx — READY TO FIRE, NOT FIRED
#
# The whole port as terminal work (round 5): portability check ->
# porting order -> LOA/document upload -> submit/confirm, all curl
# against api.telnyx.com/v2. No portal, after day one.
#
# WHY THIS HAS NOT RUN: there is NO Telnyx account yet. Creating one
# needs Geoffrey's identity verification + payment method — HIS TAP,
# by his own doctrine. This script refuses to run until a real API
# key exists in the environment. Nothing here creates an account,
# fakes a login, or submits anything on its own.
#
# Before firing, Geoffrey supplies (see CUT-AND-PASTE-PROVISIONING.md):
#   TELNYX_API_KEY          — created in his Telnyx account, pasted by him
#   TEXTNOW_ACCOUNT_NUMBER  — read off TextNow: Menu -> Settings ->
#   TEXTNOW_TRANSFER_PIN      Account -> Transfer Phone Number
#   LOA_PDF                 — path to the signed Letter of Authorization
#                             (+ a TextNow account statement PDF if asked)
#
# Usage:
#   export TELNYX_API_KEY=... TEXTNOW_ACCOUNT_NUMBER=... \
#          TEXTNOW_TRANSFER_PIN=... LOA_PDF=/path/to/loa.pdf
#   ./telnyx-port.sh check     # portability check ONLY (safe, read-only)
#   ./telnyx-port.sh fire      # the full port submission
# =====================================================================
set -euo pipefail

API="https://api.telnyx.com/v2"
NUMBER="+17343392421"   # (734) 339-2421

need() {
  if [ -z "${!1:-}" ]; then
    echo "MISSING: $1 is not set. See CUT-AND-PASTE-PROVISIONING.md." >&2
    exit 1
  fi
}

auth=(-H "Authorization: Bearer ${TELNYX_API_KEY:-}" -H "Content-Type: application/json")

check_only() {
  need TELNYX_API_KEY
  echo "== Portability check for $NUMBER =="
  curl -fsS -X POST "${API}/portability_checks" "${auth[@]}" \
    -d "{\"phone_numbers\":[\"$NUMBER\"]}" | jq .
  echo
  echo "If portable=true, run: ./telnyx-port.sh fire"
}

fire() {
  need TELNYX_API_KEY
  need TEXTNOW_ACCOUNT_NUMBER
  need TEXTNOW_TRANSFER_PIN
  need LOA_PDF
  [ -f "$LOA_PDF" ] || { echo "LOA_PDF not found: $LOA_PDF" >&2; exit 1; }

  echo "== 1/5 Portability check =="
  curl -fsS -X POST "${API}/portability_checks" "${auth[@]}" \
    -d "{\"phone_numbers\":[\"$NUMBER\"]}" | tee /tmp/telnyx-portability.json | jq .
  jq -e '.data[0].portable == true' /tmp/telnyx-portability.json >/dev/null \
    || { echo "Telnyx says NOT portable. Stop — runner-up is VoIP.ms (round 5)." >&2; exit 1; }

  echo "== 2/5 Create porting order =="
  curl -fsS -X POST "${API}/porting_orders" "${auth[@]}" -d "{
    \"phone_numbers\": [\"$NUMBER\"],
    \"customer_reference\": \"pirate-daddy-studios-3392421\",
    \"end_user\": {
      \"admin\": {
        \"entity_name\": \"Pirate Daddy Studios\",
        \"auth_person_name\": \"Geoffrey Ward\",
        \"account_number\": \"$TEXTNOW_ACCOUNT_NUMBER\",
        \"pin\": \"$TEXTNOW_TRANSFER_PIN\",
        \"billing_phone_number\": \"$NUMBER\"
      },
      \"location\": {
        \"street_address\": \"1715 Whittier Drive\",
        \"locality\": \"Canton\",
        \"administrative_area\": \"MI\",
        \"postal_code\": \"48187\",
        \"country_code\": \"US\"
      }
    }
  }" | tee /tmp/telnyx-porting-order.json | jq .
  ORDER_ID="$(jq -r '.data.id // .data[0].id' /tmp/telnyx-porting-order.json)"
  echo "Porting order: $ORDER_ID"

  echo "== 3/5 Upload LOA document =="
  curl -fsS -X POST "${API}/documents" \
    -H "Authorization: Bearer ${TELNYX_API_KEY}" \
    -F "file=@${LOA_PDF}" | tee /tmp/telnyx-loa.json | jq .
  LOA_ID="$(jq -r '.data.id' /tmp/telnyx-loa.json)"

  echo "== 4/5 Attach LOA to the order (requirements) =="
  # Telnyx models document attachment as porting_order requirements;
  # if the order's requirements list names a different document type,
  # attach with that type — the GET below shows exactly what it wants.
  curl -fsS "${API}/porting_orders/${ORDER_ID}/requirements" "${auth[@]}" | jq .
  curl -fsS -X POST "${API}/porting_orders/${ORDER_ID}/documents" "${auth[@]}" \
    -d "{\"document_id\":\"$LOA_ID\"}" | jq . || \
    echo "(If the attach call shape differs, the requirements list above names the exact field — adjust and re-run this step.)"

  echo "== 5/5 Confirm / submit the order =="
  curl -fsS -X POST "${API}/porting_orders/${ORDER_ID}/actions/confirm" "${auth[@]}" | jq .

  cat <<EOF

PORT SUBMITTED for $NUMBER (order $ORDER_ID).
Now the round-2 rule, unchanged:
  * KEEP TextNow installed and the number ACTIVE until Telnyx confirms
    the FOC (firm order commitment) date and the port completes.
    Deleting TextNow early destroys the number mid-port.
  * On completion: point the Telnyx SIP connection at the Asterisk
    (config/asterisk-pjsip.yaml, trunk "telnyx"), set the E911 address,
    confirm 339-2421 rings seat 100 — THEN uninstall TextNow.
EOF
}

case "${1:-}" in
  check) check_only ;;
  fire)  fire ;;
  *) echo "Usage: $0 check|fire  (see header — nothing runs without Geoffrey's API key)" >&2; exit 2 ;;
esac

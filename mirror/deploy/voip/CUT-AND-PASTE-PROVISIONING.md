# CUT-AND-PASTE PROVISIONING — the whole setup, one sitting, in order

Geoffrey: when you come back, this is the single block you work down.
Everything that only YOU can supply is marked **HIS TAP** with a blank.
Nothing here invents a credential or a number. Lum's crew has staged
everything else already (APKs hash-verified, scripts written, configs
hand-written in `config/`).

Order matters: Telnyx account first (it's the only website in the
whole build, and only once), then the TextNow numbers off the phone,
then one terminal block fires the port, then the phone gets its apps.

---

## BLOCK 1 — Telnyx signup (HIS TAP — the one web sitting)

This is the step no script can do: Telnyx requires identity
verification and a payment method before porting unlocks, at every
provider in the field (round 5). One sitting, then the website never
opens again.

1. Go to telnyx.com and create the account:
   - Email: **bigdaddy@piratedaddystudios.games**
   - Business name: **Pirate Daddy Studios, Inc.**
   - **HIS TAP:** password — you set it; it goes in the Secure Vault, not here.
2. Complete identity verification (**HIS TAP** — your ID, your face check).
3. Add a payment method and load a small balance (**HIS TAP** — ~$10
   covers months; steady state is ≈ $3.32/mo, port-in is $0).
4. Create an API key (Mission Control → API Keys) and copy it.
   **HIS TAP:** paste it into the Secure Vault, and into Block 3 below
   when you fire the port.

> Do NOT close TextNow or touch the number until Block 4 says so.

## BLOCK 2 — TextNow transfer numbers (HIS TAP — read off the phone)

Keep the TextNow app installed and the number active — deleting it
before the port completes destroys (734) 339-2421.

On the phone, in TextNow:

**Menu → Settings → Account → Transfer Phone Number**

Read off the screen and fill these two blanks (or tell Lum and she'll
hold them in the vault — never write them in this file):

- TextNow account number: `____________________`
- Transfer PIN: `____________________`

## BLOCK 3 — Fire the port (terminal — one paste)

From the Pi terminal (or any terminal in the mesh), with the values
from Blocks 1–2 in hand. The script is `~/workspace/voip/telnyx-port.sh`
— it refuses to run if anything is missing.

```sh
cd ~/workspace/voip
export TELNYX_API_KEY='________paste API key here________'
export TEXTNOW_ACCOUNT_NUMBER='________from Block 2________'
export TEXTNOW_TRANSFER_PIN='________from Block 2________'
export LOA_PDF='________path to signed LOA pdf________'

# Safe first: portability check only (read-only)
./telnyx-port.sh check

# Then the whole port, one go:
./telnyx-port.sh fire
```

What it does, in order: portability check on +17343392421 → creates
the porting order → uploads the LOA → attaches it → confirms.
If Telnyx says not portable, the script stops and the runner-up is
VoIP.ms (round 5) — same number, same plan, Lum re-stages it.

## BLOCK 4 — Wait for FOC, THEN finish (HIS TAP to confirm)

1. Telnyx confirms a port date (FOC). **Keep TextNow alive until the
   port completes** — typically days, not minutes.
2. When the number lands on Telnyx, Lum points the SIP connection at
   the Asterisk (trunk already written in `config/asterisk-pjsip.yaml`)
   and sets the E911 address: 1715 Whittier Drive, Canton, MI 48187.
3. Test: call (734) 339-2421 — seat 100 rings.
4. **Only after that ring:** uninstall TextNow. The freeze problem
   dies with the app; the number is yours now.

## BLOCK 5 — The phone's apps (phone in hand — one paste)

With the phone plugged in by USB (this is the "install the eSIMs"
sitting — the SIP identity is the line; it rides any data pipe):

```sh
# The lane:
curl -sSL -o /tmp/F-Droid.apk https://f-droid.org/F-Droid.apk
adb install -r /tmp/F-Droid.apk

# The stack (already downloaded + hash-verified in apk-lane/):
cd ~/workspace/voip/apk-lane
adb install -r com.celzero.bravedns_709.apk        # Rethink (tunnel)
adb install -r com.craxiom.networksurvey_122004.apk # Network Survey (towers)
adb install -r com.tutpro.baresip_609.apk           # baresip (seat 100)
adb install -r org.jitsi.meet_26050004.apk          # Jitsi Meet (the room)
```

Then the three on-phone setups in `apk-lane/INSTALL-PHONE.md`
(Rethink tunnel, Network Survey MQTT, baresip seat 100 — password
from the vault).

## BLOCK 6 — The home base (when the Pi is in reach)

On the Pi desktop (Ubuntu, Cinnamon/MATE), from the terminal:

```sh
cd ~/workspace/voip
sudo ./host-install-ubuntu.sh
```

Idempotent — safe to re-run. Installs Asterisk, Mosquitto, WireGuard;
creates no accounts and writes no secrets. The rest of the Pi ladder
is `deploy/` (the two-touches flow).

---

### What's already done (so you don't redo it)

- ✅ APKs downloaded from F-Droid official repo, SHA-256 verified
  (`apk-lane/MANIFEST.md`)
- ✅ Host install script written (`host-install-ubuntu.sh`)
- ✅ Configs hand-written (`config/asterisk-pjsip.yaml`,
  `config/wireguard-peers.yaml`, `config/provisioning.yaml`)
- ✅ Port script staged and guarded (`telnyx-port.sh`)
- ⏳ Waiting on you: Block 1 (Telnyx sitting), Block 2 (two numbers
  off the TextNow screen), a phone in hand, and the Pi in reach.
  Nothing else is pending.

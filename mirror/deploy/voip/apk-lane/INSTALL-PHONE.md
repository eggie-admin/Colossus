# Install the phone stack — one command block (phone in hand required)

**The one step that cannot happen from a terminal somewhere else:**
the phone has to be physically plugged in (USB, with USB debugging on)
or reachable by `adb connect`. Everything below is cut-and-paste once
it is. The APKs are already staged and hash-verified in this folder —
see `MANIFEST.md`.

## Step 0 — the lane itself: F-Droid

The F-Droid client is the store this whole stack lives in. Install it
first; after that, updates for all four apps flow through F-Droid.

```sh
# On the terminal, with the phone plugged in:
curl -sSL -o /tmp/F-Droid.apk https://f-droid.org/F-Droid.apk
adb install -r /tmp/F-Droid.apk
```

## Step 1 — the four staged APKs, in order

Order matters only for sense: tunnel first, then the logger that rides
it, then the phone seat, then the room.

```sh
cd ~/workspace/voip/apk-lane

# 1. Rethink — the WireGuard tunnel client (car -> Pi)
adb install -r com.celzero.bravedns_709.apk

# 2. Network Survey — tower logger, streams MQTT over the tunnel
adb install -r com.craxiom.networksurvey_122004.apk

# 3. baresip — the SIP seat (seat 100 in the car)
adb install -r com.tutpro.baresip_609.apk

# 4. Jitsi Meet — the Company Room
adb install -r org.jitsi.meet_26050004.apk
```

## Step 2 — first-run setup (on the phone, Geoffrey's taps)

1. **Rethink:** add a WireGuard tunnel using the phone-side values in
   `../config/wireguard-peers.yaml` (keys are generated on the phone —
   the public key goes back into that file's placeholder).
2. **Network Survey:** enable logging; set the MQTT stream to the Pi
   (`10.66.0.1`, port 8883, inside the tunnel) per
   `../config/provisioning.yaml`.
3. **baresip:** add the seat-100 account — registrar and seat map are
   in `../config/provisioning.yaml`; the password comes from the
   Secure Vault, never from a file in this workspace.
4. **Jitsi Meet:** point it at the Company Room address when the room
   is live; no account needed.

## What "done" looks like

Phone on the hotspot, tunnel up in Rethink, seat 100 registered in
baresip, Network Survey streaming — and the number (734) 339-2421
rings the car once the Telnyx port (separate, staged in
`../telnyx-port.sh`) has landed.

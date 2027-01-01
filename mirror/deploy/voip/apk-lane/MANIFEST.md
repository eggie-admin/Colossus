# APK lane — manifest (staged Dec 29, 2026)

The aligned phone stack, pulled from the **official F-Droid repo** only.
Every APK below was downloaded from `https://f-droid.org/repo/` and its
SHA-256 verified against the repo index metadata (`index-v2.json`,
fetched Dec 29, 2026). **All four hashes verified — match.**

| App | Package ID | Version (name / code) | License (per F-Droid index) | SHA-256 (index) | Verified |
|---|---|---|---|---|---|
| Network Survey | `com.craxiom.networksurvey` | 2.2 / 122004 | Apache-2.0 | `76b8efda1f6f45b1f772645178be4d2ebffcf0f9a51389856902127e1a3c65d5` | ✅ match |
| Rethink: DNS + Firewall + VPN | `com.celzero.bravedns` | v0.5.8 / 709 | Apache-2.0 | `0e8e5d70496b506038ca4afaef868fadaac6e0b5416b80aa6e139174fa181004` | ✅ match |
| Jitsi Meet | `org.jitsi.meet` | 26.5.0 / 26050004 | Apache-2.0 | `ca02ce307bd5ef1c2bd6aa1891039173e0eb5653f4303c43ef588b1c03458267` | ✅ match |
| baresip | `com.tutpro.baresip` | 96.1.7 / 609 | BSD-3-Clause | `0e747f85947d814b2a4e4673efea214cbcf262d1ce5c7f4a61dce902693b1077` | ✅ match |

## Source URLs (one per APK, as downloaded)

- Network Survey — https://f-droid.org/repo/com.craxiom.networksurvey_122004.apk
  (package page: https://f-droid.org/packages/com.craxiom.networksurvey/)
- Rethink — https://f-droid.org/repo/com.celzero.bravedns_709.apk
  (package page: https://f-droid.org/packages/com.celzero.bravedns/)
- Jitsi Meet — https://f-droid.org/repo/org.jitsi.meet_26050004.apk
  (package page: https://f-droid.org/packages/org.jitsi.meet/)
- baresip — https://f-droid.org/repo/com.tutpro.baresip_609.apk
  (package page: https://f-droid.org/packages/com.tutpro.baresip/)

## Files on disk (this folder)

- `com.craxiom.networksurvey_122004.apk` — 41,265,318 bytes
- `com.celzero.bravedns_709.apk` — 32,270,073 bytes
- `org.jitsi.meet_26050004.apk` — 23,778,479 bytes
- `com.tutpro.baresip_609.apk` — 30,015,282 bytes

Sizes match the index metadata exactly. Re-verify any time with:

```sh
cd ~/workspace/voip/apk-lane && sha256sum *.apk
```

## Lane notes

- baresip is BSD-3-Clause, not Apache-2.0 — that is the round-5 finding,
  unchanged: **no Apache-2.0 SIP client exists on F-Droid**; baresip is
  the closest permissive-lane SIP seat. Linphone (GPLv3) stays a named
  exception on paper only and is **not** staged here.
- The F-Droid client itself is the lane's installer — see
  `INSTALL-PHONE.md` in this folder (step 0). It is fetched from
  https://f-droid.org/F-Droid.apk at install time, not staged here,
  because the repo index's newest F-Droid client build is an alpha;
  the stable direct download is the right door.
- Nothing here was installed anywhere. These are staged files.

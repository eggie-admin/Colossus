# Netplan packages — what the documentation requires, recommends, and what our build actually needs

Pirate Daddy Studios phone system · Net Plan layer · Dec 27, 2026
Source: official Netplan documentation, netplan.readthedocs.io (stable), read Dec 27, 2026.
Pages used: **YAML configuration reference** (`/netplan-yaml/`), **Reference index** (`/reference/`),
**libnetplan API** (`/apidoc/`), **Netplan tutorial** (`/netplan-tutorial/`), **How-to guides index**
(`/howto/`), **How to use D-Bus configuration API** (`/dbus-config/`), **Netplan security** (`/security/`).

## Honesty note before the lists

The Netplan docs do **not** publish a single "Depends:" list. They state requirements
in prose, per feature: a renderer must exist, "you need X installed" for specific
device types, and "Requires dependency" callouts for individual keys. So below:

- **Required** = the docs state Netplan cannot do its core job without it, or say
  outright "you need … installed".
- **Recommended / feature-conditional** = the docs name it for an optional feature,
  an alternate renderer, an integration, or a build/test path.
- Where the docs name a *tool* but never an apt package name, that is flagged
  **(package name not stated in docs)** rather than guessed.
- **npm:** the Netplan documentation never involves npm anywhere. This layer is
  OS packages via apt only. (Geoffrey's npm-first law governs the tooling/bot
  layer in `backbone/bootstrap-ubuntu26.sh`; it does not reach Netplan.)

---

## 1. Required (per the docs)

| Package / component | What the docs say | Doc page |
|---|---|---|
| **Netplan itself** (Ubuntu/Debian package `netplan.io`) | The CLI (`netplan apply/generate/get/set/try/status`) is the tool every page drives; config lives in `/{lib,etc,run}/netplan/*.yaml`. | Tutorial; How-to guides index |
| **`libnetplan`** (ships inside the netplan package) | "a component of the Netplan project that contains the logic for data parsing, validation and generation", used by `generate`, `netplan-dbus` and the `apply/try/get/set` CLI. | Reference → libnetplan API |
| **A renderer: `systemd-networkd`** (package `systemd`) | `renderer` valid values are `networkd` and `NetworkManager`, default `networkd`; "Configured devices get handled by systemd-networkd by default". One of the two must be present — a renderer is not optional. | YAML reference, `renderer` + Introduction |
| **— or `NetworkManager`** (package `network-manager`) | The alternate renderer; Ubuntu Desktop's usual choice, and the *only* back end for `modems:` and Wi-Fi AP mode. Required only if selected as renderer. | YAML reference, `renderer`, `modems`, `wifis` |
| **YAML support** | All configuration is YAML (v1.1 format); parsing is libnetplan's job. The docs name the format, not a separate runtime apt package — **status: required as a format, package name not stated in docs** (the parser is built into libnetplan). | Reference → YAML configuration |
| **systemd / D-Bus runtime** (`systemd`, `dbus`) | Netplan generates systemd `.service` units; the `io.netplan.Netplan` D-Bus daemon (`netplan-dbus`) is the documented programmatic control API, driven in the how-to with `busctl` (ships with `systemd`). | Security → "Systemd .service units"; Reference → Netplan D-Bus; D-Bus how-to |
| **`iproute2`** | The YAML reference points route-table naming at `{/etc,/usr/share}/iproute2/rt_tables` — iproute2's files define the table namespace our policy routing uses. **Status: referenced by the docs, not stated as a hard install requirement — treat as required-in-practice.** | YAML reference, Routing (`table`) |

---

## 2. Recommended / feature-conditional (per the docs)

Install these only when the matching feature is used. None are needed for a
plain wired `networkd` config.

| Package | Condition the docs attach | Doc page |
|---|---|---|
| **`wpasupplicant`** | "systemd-networkd does not have native support Wi-Fi, so you need wpasupplicant installed if you let the networkd renderer handle Wi-Fi." Conditional-required for `wifis:` on networkd. | YAML reference, `wifis` |
| **`iw`** | "**Requires dependency: `iw`**" for the Wi-Fi `regulatory-domain` key when used outside the networkd (wpasupplicant) back end. | YAML reference, `wifis` → `regulatory-domain` |
| **`rdnssd`** | "**`rdnssd`(8) is required to use RDNSS with networkd.** No extra software is required for NetworkManager." Conditional on IPv6 RDNSS under networkd. (Package name: the docs name the daemon; the apt package is `rdnssd` — name matches the daemon, flagged as docs-name-the-daemon.) | YAML reference, `dhcp6` |
| **ModemManager** (`mmcli`) | `modems:` is NetworkManager-only; device/SIM IDs are "as given by the WWAN management service" and found "using `mmcli`" — i.e. ModemManager. **Package name not stated in docs** (the service and its `mmcli` tool are). | YAML reference, `modems` |
| **Open vSwitch** | "If Open vSwitch is not available on the system, netplan treats the presence of `openvswitch` configuration as an error." Required only if any `openvswitch:` mapping is used. **Apt package name (`openvswitch-switch`) not stated in docs.** | YAML reference, `openvswitch` |
| **WireGuard (kernel)** | `tunnels:` supports `mode: wireguard`; the security page lists the crypto provider as "WireGuard (Linux kernel) – `linux-image`". Userspace `wireguard-tools` is **not** named in the docs. | YAML reference, `tunnels`; Security → crypto packages |
| **`libssl3`** | Listed as the OpenSSL provider for Open vSwitch, systemd-networkd and wpa_supplicant. | Security → "Packages providing cryptographic functionality" |
| **`libgnutls30`** | Listed as the GnuTLS provider for NetworkManager. | Security → crypto packages |
| **`linux-image`** | Listed as the package providing WireGuard (in-kernel). | Security → crypto packages |
| **`cloud-init`** | Integration, not a Netplan dependency: cloud-init *generates* `/etc/netplan/50-cloud-init.yaml` at instance initialisation; the tutorial warns edits to that file do not persist, and shows disabling cloud-init's network config via `/etc/cloud/cloud.cfg.d/99-disable-network-config.cfg`. | Tutorial, "Checking Netplan configuration files" |
| **Python bindings for libnetplan** | The Reference states libnetplan can be used "using the corresponding Python bindings" — the documented automation path alongside the D-Bus API. (The Debian/Ubuntu package name `python3-netplan` comes from packaging, **not** from the docs — marked as beyond-docs.) | Reference → libnetplan API |
| **`python3-rich`** | Pretty-printing for `netplan status` (structural JSON/YAML output works without it). Documented in the `netplan status` spec/PR rather than the stable reference — **status: recommended, weakly documented**. | Netplan status spec (via docs' CLI history) |
| **LXD** (`snap install lxd`) | Tutorial prerequisite **for the practice lab only** — a way to try Netplan in VMs, not a runtime requirement. | Tutorial, Pre-requisites |
| **Build-from-source set** | Only for building Netplan itself (Contribute docs / project README): `build-essential pkg-config meson libglib2.0-dev libyaml-dev libsystemd-dev uuid-dev bash-completion python3-dev python3-cffi python3-coverage python3-pytest python3-pytest-cov pyflakes3 pycodestyle libcmocka-dev gcovr pandoc`. **Not a runtime requirement — we install the distro package instead.** | Contribute docs / project README, "Build dependencies" |

---

## 3. Our automation set — filtered to this build

Judged against what is actually in this folder and `backbone/`:
`00-base.yaml` + `50-voice-lane.yaml` + one `60-vm-*.yaml` per box —
renderer **networkd**, wired ethernet only (`enp0s6`, DHCP4, DHCP6 off),
one **VLAN voice lane** (`vlan-voice`, id 10), **policy routing** (table 100,
metric 50, priority 100), Cloudflare nameservers, three cloned Ubuntu 26 VMs
(Studios / Film / third FQDN), cloud-init first boot, Python-mutated admin.

### Install / assert on every clone

| Package | Why (one line) |
|---|---|
| `netplan.io` | The tool itself — renders the 00/50/60 ladder and provides `netplan try` for SSH-safe applies. |
| `systemd` (incl. `systemd-networkd`, `systemd-resolved`, `busctl`) | Our renderer is `networkd`; resolved consumes the Cloudflare nameservers; `busctl` drives the D-Bus automation API. |
| `iproute2` | Our config lives on routes, metrics and routing-policy in table 100 — iproute2 owns the `rt_tables` namespace and the `ip` tool the deploy checks use (`ip -br link`). |
| `cloud-init` | Already the backbone's first-boot layer — it writes `/etc/netplan/99-luhm.yaml` (backbone) and generates `50-cloud-init.yaml`; the ladder is deployed around it, per the tutorial's persistence warning. |
| `python3` | Geoffrey's admin law is Python-mutated admin — the automation that fills CANON-FILL values and applies the ladder is Python (already in `bootstrap-ubuntu26.sh`). |
| `python3-netplan` *(name from packaging, not docs)* | The documented libnetplan Python bindings — lets the admin validate/render Netplan config programmatically instead of shelling out. Optional but aligned. |

### Explicitly NOT needed for this build

| Package | Why not |
|---|---|
| `network-manager` | Renderer is `networkd` everywhere in canon; no `modems:`, no desktop. |
| ModemManager | No `modems:` in any file; networkd doesn't support them anyway. |
| `wpasupplicant`, `iw` | No `wifis:` anywhere — the VMs are wired OCI NICs. |
| `rdnssd` | `dhcp6: false` in canon; no RDNSS. Revisit only if IPv6 SLAAC ever enters the config. |
| Open vSwitch | No `openvswitch:` mappings; plain VLAN + policy routing does the voice-lane job. |
| `wireguard-tools` / WireGuard | No `tunnels:` in this set. (The fleet-mesh tier may add WireGuard later — that will be its own canon change, not a silent install.) |
| `libssl3`, `libgnutls30`, `linux-image` | Crypto providers the security page lists — they arrive as dependencies of the packages above; never installed by name. |
| LXD, build-from-source set | Lab tooling / building Netplan itself — we take the distro package. |

### Deploy gap found while mapping (flagged, not fixed here)

`backbone/bootstrap-ubuntu26.sh` installs git/python3/ffmpeg/curl/rsync/jq/
openssh-server/ufw/fail2ban/unattended-upgrades + Node — it never names
`netplan.io`, `iproute2` or `systemd-resolved`. On a stock Ubuntu Server 26
image all three ship in the base install, so the ladder works — but the
bootstrap does not *assert* them. Sanest fix at deploy time: add one
verification line (`dpkg -s netplan.io iproute2`) to the bootstrap's checks
rather than an unconditional install.

### The one-line install (for the bootstrap, when Geoffrey says Cast)

```sh
sudo apt-get install -y netplan.io iproute2        # both ship with Ubuntu Server; this asserts them
# already present via base image + backbone bootstrap: systemd (networkd/resolved/busctl), cloud-init, python3
```

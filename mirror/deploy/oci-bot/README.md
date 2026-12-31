# OCI launch bot — version of record

Hourly loop that provisions the Always Free A1.Flex VM the moment the OCI config holds real values.

- `oci-launch-loop.sh` — the loop (stops at the wall while config has console placeholders)
- `cloud-init-ubuntu26.yaml` — first-boot config
- `hardening.sh` — post-launch hardening
- `config.template` — OCI CLI config shape; real values + private key stay in the goal workspace, never in this repo

Key fingerprint: 78:26:38:f8:92:fa:09:d3:9d:38:b9:03:ed:8e:c6:c8

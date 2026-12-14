# Evidence and Validation Artifacts

This directory intentionally contains **no raw operational screenshots or logs** at publication time.

## Evidence standard

A useful artifact documents:

1. **Claim** — what capability or security property is being demonstrated.
2. **Environment** — generic source/destination roles, not actual addresses.
3. **Test** — commands or user actions, with sensitive details masked.
4. **Expected outcome** — written before the test.
5. **Observed outcome** — pass/fail/inconclusive and timestamp.
6. **Limitations** — what the observation does **not** prove.
7. **Follow-up** — a remaining gap or improvement item.

### Suggested first artifacts

- `segmentation-test.md`: one authorized management connection plus one blocked unauthorized path.
- `wireless-vlan-test.md`: show expected SSID → zone assignment without revealing the SSID.
- `metrics-dashboard.md`: redacted Grafana CPU/memory/container charts.
- `dns-incident.md`: synthetic/redacted data illustrating intermittent resolver behavior.

## Redaction checklist

Mask all usernames, personal identifiers, real IP and MAC addresses, hostnames, SSIDs, client/device IDs, tokens, URLs to admin interfaces, account identifiers and full rule sets. Prefer mock or synthetic values, and verify screenshots manually before committing.

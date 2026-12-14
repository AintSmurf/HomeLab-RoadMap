# Operations and Change Management

The home lab supports running services. The guiding rule is **no unnecessary downtime or data loss for live workers, PostgreSQL or Home Assistant**.

## Before a change

1. Define one specific desired outcome and its success/failure criteria.
2. Identify affected services and clients, including DNS/DHCP and management access.
3. Back up affected configs privately; document a **proven** rollback method.
4. Retain a management fallback when changing switch PVIDs, VLAN filtering or firewall access.
5. Capture a baseline: critical service status, connectivity and a few observable metrics.

## During and immediately after

- Apply one bounded change at a time; avoid simultaneous router, switch, AP and host edits.
- Test the intended allowed path **and** a representative denied path.
- Confirm the DNS resolver and upstream HTTPS requests work where they should.
- Check Home Assistant device availability, Pi 5 application/container health and database connectivity.
- Review relevant firewall/host logs for actual failures rather than assuming a rule caused them.
- Restore the known-good state if critical functionality is lost.

## Diagnostic examples

```bash
# Generic read-only Linux host checks
ip route
resolvectl status
getent hosts example.com
docker ps --format 'table {{.Names}}\t{{.Status}}'
docker compose ps
```

```powershell
# Generic Windows checks
ipconfig /all
Test-NetConnection <approved-host> -Port <approved-port>
```

These are illustrative commands. Do not paste real endpoints, tokens, raw configuration exports or production log extracts into public issues.

## Network failure recovery lessons

- Management interfaces can become unreachable after a bridge PVID change; verify management VLAN membership before enabling filtering or modifying a bridge PVID.
- MAC-based switch management can provide a recovery route, but it must be tested in advance and depends on Layer 2 reachability.
- A blocked ping after a firewall change is not comprehensive proof of isolation; inspect the intended traffic type and applicable policy.
- DNS failures require distinguishing the upstream resolver, host resolver and container DNS behavior.

## Documentation workflow

**Private Plane:** exact interface names, addresses, firewall rules, rollback commands, config backups.  
**Public GitHub:** date, problem statement, principles, sanitized architecture, observed result, and learning.

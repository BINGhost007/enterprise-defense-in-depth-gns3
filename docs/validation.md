# Validation register

This register distinguishes direct text evidence from reported or screenshot-only results. No live tests were executed while preparing this repository.

| Test / control | Evidence status | Basis |
| --- | --- | --- |
| Shared GNS3 clients access one server | Reported | Setup notes describe both clients and authentication checks |
| Po1 healthy on both cores | CLI corroborated | Phase 4 notes record Po1(SU), LACP, both members (P) |
| Single member failure (each Po1 link) | Reported | Phase 1 notes describe surviving-link ARP captures |
| VTP synchronization / PVST root | Reported / image references | Phase 1 notes; original screenshots pending |
| Normal HSRP roles (five groups) | CLI corroborated | Phase 4 CORE-A active 110, CORE-B standby 100 |
| HSRP single/paired SVI failover | Pending evidence | Runbook defines tests; completion not established |
| CORE-A default / protected routes | CLI corroborated | Phase 4 route/config excerpts |
| CORE-B default and backup port up | CLI corroborated in later snapshot | Earlier snapshot showed missing default and shut port |
| All CORE-B protected routes | Pending | Final visible route output incomplete |
| pfSense guest NIC failover | Reported | Phase 3 notes describe backup member active and recovery |
| Cisco port shutdown triggers LAGG failover | Limitation / not established | Primary guest NIC remained active on shutdown |
| Internet/NAT, allowed/blocked policy flows | Screenshot references | Phase 4 notes; review originals before marking pass |
| HR/Finance ACL definitions on both cores | CLI corroborated | Phase 5 `show ip access-lists` output |
| DC1 promotion/DNS and DHCP authorization | Screenshot references | Phase 5 notes |
| HR/Finance scopes, leases and DNS/ACL tests | Screenshot references | 10 Dec Phase 5 notes |
| DC replication, GPO, NTFS, full integration | Pending confirmation | Later runbook gates or missing results |
| WAF, DB, Wazuh, deception service tests | Pending confirmation | Topology/roadmap does not establish operational services |

## Sanitized text evidence summary

The December Phase 4 CLI records show:

```text
CORE-A: VLAN20/30/40/50/190 Active, priority 110
CORE-B: VLAN20/30/40/50/190 Standby, priority 100
Both cores: Po1(SU) LACP Gi0/0(P) Gi1/2(P)
CORE-A: default route via 10.10.0.9
CORE-B: later default route via 10.10.0.9; Gi1/1 up/up
```

This is a condensed transcription, not a full terminal export. Phase 5 records the presence of named HR/Finance ACLs on both cores; the actual configuration exports are intentionally deferred.

See [evidence collection](../assets/evidence/README.md) for the next screenshot selection.

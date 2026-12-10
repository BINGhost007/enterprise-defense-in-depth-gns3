# Validation register

This register distinguishes direct text evidence from reported or screenshot-only results. No live tests were executed while preparing this repository.

| Test / control | Evidence status | Basis |
| --- | --- | --- |
| Shared GNS3 clients access one server | Reported | Setup notes describe both clients and authentication checks |
| Po1 healthy on both cores | CLI corroborated | Phase 4 notes record Po1(SU), LACP, both members (P) |
| Single member failure (each Po1 link) | Screenshot corroborated | ARP on each member; shutdown context from notes |
| VTP synchronization / PVST root | Partial screenshot evidence | CORE-A VTP server/VLAN table; peer sync and STP root not directly shown |
| Normal HSRP roles (five groups) | CLI corroborated | Phase 4 CORE-A active 110, CORE-B standby 100 |
| HSRP single/paired SVI failover | Pending evidence | Runbook defines tests; completion not established |
| CORE-A default / protected routes | CLI corroborated | Phase 4 route/config excerpts |
| CORE-B default and backup port up | CLI corroborated in later snapshot | Earlier snapshot showed missing default and shut port |
| All CORE-B protected routes | Pending | Final visible route output incomplete |
| pfSense guest NIC failover | Screenshot corroborated | 2 Dec em0 down, em1 active, SOC ping, em0 restored |
| Cisco port shutdown triggers LAGG failover | Limitation / not established | Primary guest NIC remained active on shutdown |
| Internet/NAT, allowed/blocked policy flows | Representative screenshot evidence | Transit/WAN captures, NAT settings, denied probes and ACL counters |
| HR/Finance ACL definitions on both cores | CLI corroborated | Phase 5 `show ip access-lists` output |
| DC1 promotion/DNS and DHCP authorization | Partial screenshot evidence | DC1 DNS SRV records; DHCP authorization not shown in selected images |
| HR/Finance scopes, leases and DNS/ACL tests | Screenshot corroborated | Four active scopes; HR/Finance leases, DNS, TCP/443 and mutual ICMP denial |
| HR/Finance AD group membership | Screenshot corroborated | Enabled lab accounts, department groups and HR/Finance membership queries; not cross-DC evidence |
| HR/Finance user GPOs | Configuration evidenced | Enabled OU links, Control Panel and password-protected screen saver settings |
| Pilot workstation baseline | Configuration evidenced | Enabled Pilot link, inactivity limit and Defender policy in report; firewall defaults visible in separate editor dialogs |
| Client GPO enforcement, domain join and secure channel | Pending confirmation | No client resultant-policy or behavioral test evidence in this update |
| DC replication, NTFS, full integration | Pending confirmation | Later runbook gates or missing results |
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

See [evidence collection](../assets/evidence/README.md) for reviewed screenshots and captions.

## Evidence boundaries

Finance DHCP succeeded on retry; HR showed intermittent ICMP timeouts. Neither the selected leases nor the DNS option list proves both relay paths, DC2 DNS availability or DHCP HA. The Cisco shutdown test remains failed/unresolved; manual guest NIC failover is a separate successful test. The capture pair shows source translation at the perimeter, not a full application-layer HTTPS test.

The 10 December GPO screenshots demonstrate configured settings, not effective policy or endpoint protection health. Matching AD/SYSVOL revisions in an individual report do not prove replication across both DCs.

# Architecture and failover

[Overview](../README.md) · [IP plan](addressing.md) · [Tests](../validation/README.md)

![Detailed logical architecture](../assets/architecture.svg)

[Original GNS3 topology — historical capture, 10 December 2026](../assets/gns3-topology.png). The logical view reflects the updated evidence through 13 December. Service switches and cable paths are simplified.

## Forwarding decisions

A client sends off-subnet traffic to its HSRP virtual address. The active core can route directly between department SVIs. A departmental ACL must therefore enforce lateral isolation before a packet ever reaches the firewalls.

For service networks, CORE-A points to FW2 at 10.10.0.9. Return traffic from FW2 uses the transit VIP at 10.10.0.12. FW2 forwards external traffic to FW1 at 10.10.0.1. FW1 has routes back through 10.10.0.2 and translates outbound sources at the WAN boundary.

## Three different redundancy mechanisms

| Mechanism | Scope | Evidence boundary |
|---|---|---|
| LACP Po1 | Gi0/0 and Gi1/2 between the cores | Member loss and fresh VLAN 20 ARP were observed. No throughput benchmark. |
| HSRPv2 | Groups 20, 30, 40, 50 and 190 | Final complementary states, CORE-A 110 and CORE-B 100. Full core shutdown remains untested. |
| FW2 failover LAGG | em0 to CORE-A, em1 to CORE-B | Controlled member change and client retest. No session continuity measurement. |

![Retest through the secondary interface](../assets/failover.svg)

## What failed and what changed

1. With em0 disabled, [em1 was selected](../report/src/figures/lagg.png), but [PC1 lost FW1](../report/src/figures/bad.png).
2. The VLAN assignment was correct. The [far-end port](../report/src/figures/shut.png) on CORE-B was administratively disabled.
3. Following coordinated reactivation, CORE-B learned the transit MAC on [Gi1/1](../report/src/figures/mac.png), while CORE-A learned it through [Po1](../report/src/figures/macA.png).
4. [PC1 reached the external test address](../report/src/figures/test.png). The SOC workstation also received five replies from PC1. Primary connectivity returned after em0 was restored.

This is a single-host simulation. The two core switches share the same physical failure domain. A guest interface shutdown, a suspended virtual cable and a remote switch shutdown do not necessarily cause the same virtual carrier state. Earlier Phase 3 evidence recorded failed reachability after a Cisco-side shutdown; automatic carrier-loss detection is not established. FW1 and FW2 have separate perimeter and internal roles, not an HA firewall pair.

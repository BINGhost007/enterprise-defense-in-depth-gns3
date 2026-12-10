# Phase 1 — Layer 2 core switching

Person 1 owned CORE-A and CORE-B for this phase. The runbook specifies VTP v2 (CORE-A server, CORE-B client), PVST+, department trunks and a two-member LACP Port-channel1.

| Item | Documented design |
| --- | --- |
| Project VLANs | 20, 30, 40, 50, 190 |
| STP preference | CORE-A 24576; CORE-B 28672 |
| Po1 members | Gi0/0 and Gi1/2 on both cores |
| Trunk | 802.1Q; native VLAN1; allowed 1,20,30,40,50,190 |

The personal notes report VTP database synchronization, Po1(SU) and both member ports bundled. During separate Gi0/0 and Gi1/2 shutdown tests, Po1 reportedly remained operational and Wireshark showed fresh VLAN20 ARP on the surviving link. Later Phase 4 CLI confirms Po1(SU), LACP, and both members (P) in healthy state. This demonstrates documented single-member link resilience, not throughput or a full node-outage test.

Selected captures now corroborate VLAN20 ARP on each inter-core member; the shutdown sequence is documented in the notes. VTP server state is visible; peer synchronization is still reported rather than directly shown. Access-switch outage tests and full core-node recovery are not marked verified here.

## Selected validation screenshots

- [Core a vlan vtp](../../assets/evidence/phase-01/core-a-vlan-vtp.png) — CORE-A VLAN table and VTP v2 server, revision 5; peer synchronization is not shown.
- [Arp surviving gi1 2](../../assets/evidence/phase-01/arp-surviving-gi1-2.png) — VLAN20 ARP on Gi1/2; notes identify Gi0/0 shutdown as the stimulus.
- [Arp surviving gi0 0](../../assets/evidence/phase-01/arp-surviving-gi0-0.png) — VLAN20 ARP on Gi0/0; notes identify Gi1/2 shutdown as the stimulus.

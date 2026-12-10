# Phase 1 — Layer 2 core switching

Person 1 owned CORE-A and CORE-B for this phase. The runbook specifies VTP v2 (CORE-A server, CORE-B client), PVST+, department trunks and a two-member LACP Port-channel1.

| Item | Documented design |
| --- | --- |
| Project VLANs | 20, 30, 40, 50, 190 |
| STP preference | CORE-A 24576; CORE-B 28672 |
| Po1 members | Gi0/0 and Gi1/2 on both cores |
| Trunk | 802.1Q; native VLAN1; allowed 1,20,30,40,50,190 |

The personal notes report VTP database synchronization, Po1(SU) and both member ports bundled. During separate Gi0/0 and Gi1/2 shutdown tests, Po1 reportedly remained operational and Wireshark showed fresh VLAN20 ARP on the surviving link. Later Phase 4 CLI confirms Po1(SU), LACP, and both members (P) in healthy state. This demonstrates documented single-member link resilience, not throughput or a full node-outage test.

Evidence images are referenced in the source Markdown, not included in the upload. Access-switch outage tests and full core-node recovery are not marked verified here.

# Phases 0–5

The numbering follows Person 1’s work log. The second operator counted platform preparation as phase 1. This crosswalk uses the equipment and service involved.

| Phase | Person 1 | Dependency or shared result | Report |
|---|---|---|---|
| 0 · Platform | Connected the remote client and created the shared project. Participated in service-node setup. | Person 2 hosted the VM. The first EtherSwitch port layout was superseded by the IOSvL2 access layout. | 8–18 |
| 1 · Switching | Configured VTP roles, trunks, STP and LACP on both cores. | Person 2 configured access switches. Individual member failures were exercised. | 19–29 |
| 2 · Routing | Configured five SVIs and HSRPv2 on CORE-A. | CORE-B supplied the standby peer. Client gateway checks preceded restrictive policy. | 30–36 |
| 3 · Internal firewall | Integrated Identity, APP10, LAGG and HR/Finance routes on FW2. | Person 2 handled SOC and DB80. Server gateway tests establish network reachability. | 37–47 |
| 4 · Perimeter | Configured WAN, DMZ, selected NAT and return routes, HR/Finance ingress controls and FW2 transit. | Joint recovery test exposed a disabled backup port. Connectivity returned after correction. | 48–64 |
| 5 · Identity | Built DC1 and the forest, configured DNS, DHCP, both departmental relays, workstation baseline, user policies and NTFS checks. | Person 2 handled DC2, domain join, NTP service, audit policy and Development/IT. | 65–92 |

The [expanded English report](../report/M352-M354-EN-Color.pdf) covers phases 0–5 on pages 8–92, the M354 review on pages 93–95 and the conclusion on page 96. The professional French edition remains available at [report/M352-M354-FR-Color.pdf](../report/M352-M354-FR-Color.pdf). The [validation index](../validation/README.md) records which results remain open.

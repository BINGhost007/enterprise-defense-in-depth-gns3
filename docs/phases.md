# Phases 0–5

The numbering follows Yahya DKIOUAK’s (Person 1) work log. The second operator counted platform preparation as phase 1. This crosswalk uses the equipment and service involved.

| Phase | Person 1 | Dependency or shared result | Report |
|---|---|---|---|
| 0 · Platform | Connected the remote client and created the shared project. Participated in service-node setup. | Person 2 hosted the VM. The first EtherSwitch port layout was superseded by the IOSvL2 access layout. | 6–10 |
| 1 · Switching | Configured VTP roles, trunks, STP and LACP on both cores. | Person 2 configured access switches. Individual member failures were exercised. | 11–13 |
| 2 · Routing | Configured five SVIs and HSRPv2 on CORE-A. | CORE-B supplied the standby peer. Client gateway checks preceded restrictive policy. | 14–15 |
| 3 · Internal firewall | Integrated Identity, APP10, LAGG and HR/Finance routes on FW2. | Person 2 handled SOC and DB80. Server gateway tests establish network reachability. | 16–19 |
| 4 · Perimeter | Configured WAN, DMZ, selected NAT and return routes, HR/Finance ingress controls and FW2 transit. | Joint recovery test exposed a disabled backup port. Connectivity returned after correction. | 20–24 |
| 5 · Identity | Built DC1 and the forest, configured DNS, DHCP, both departmental relays, workstation baseline, user policies and NTFS checks. | Person 2 handled DC2, domain join, NTP service, audit policy and Development/IT. | 25–32 |

The [report](../report/M352-M354-PROJECT.pdf) separates the technical review on pages 33–36 from the implementation phases. The [validation index](../validation/README.md) records which results remain open.

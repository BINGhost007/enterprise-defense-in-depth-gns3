# Architecture

The current GNS3 screenshot is a physical/topological snapshot, not an assertion that all nodes are operational.

![Logical architecture](../assets/topology/logical-architecture.svg)

[Original GNS3 topology](../assets/topology/gns3-topology.png) · The logical view groups service switches and department uplinks rather than reproducing every cable. Green labels indicate documented implementation evidence, amber denotes partial validation, gray dashed outlines denote pending services, and blue denotes network infrastructure.

<details>
<summary>Text-based topology (Mermaid)</summary>

```mermaid
flowchart TD
    WAN[GNS3 NAT / isolated lab WAN] --- FW1[FW1 OPNsense]
    FW1 --- DMZ[DMZ 100 / WAF host]
    FW1 --- DEC[Deception 110 / host]
    FW1 ---|Routed transit /30| FW2[FW2 pfSense]
    FW2 --- SVC[Application 10 and Database 80]
    FW2 --- ID[Identity 70 / DC1 and DC2]
    FW2 --- SOC[SOC 90 / Wazuh and analyst nodes]
    FW2 -.- ADM[Administration 60 / PAW placeholders]
    FW2 ---|Failover LAGG / VLAN 190| A[CORE-A]
    FW2 --- B[CORE-B]
    A ---|Po1 / LACP| B
    A --- USERS[Dual-homed department switches]
    B --- USERS
    USERS --- HR[HR 20]
    USERS --- FIN[Finance 30]
    USERS --- DEV[Dev Support 40]
    USERS --- IT[IT 50]
```

</details>

## Address plan — revised execution baseline

| Zone | Subnet | Gateway ownership |
| --- | --- | --- |
| APP 10 | 10.10.10.0/24 | FW2 .1 |
| HR 20 | 10.10.20.0/24 | HSRP .1 |
| Finance 30 | 10.10.30.0/24 | HSRP .1 |
| Dev/Support 40 | 10.10.40.0/24 | HSRP .1 |
| IT 50 | 10.10.50.0/24 | HSRP .1 |
| Administration 60 | Planned / demonstration only | Not operationally established |
| Identity 70 | 10.10.70.0/24 | FW2 .1 |
| Database 80 | 10.10.80.0/24 | FW2 .1 |
| SOC 90 | 10.10.90.0/24 | FW2 .1 |
| DMZ 100 | 10.10.100.0/24 | FW1 .1 |
| Deception 110 | 10.10.110.0/24 | FW1 .1 |
| Core transit 190 | 10.10.0.8/29 | FW2 .9, CORE-A .10, CORE-B .11, HSRP .12 |
| FW1–FW2 transit | 10.10.0.0/30 | FW1 .1, FW2 .2 |

Department core SVI addresses are .2 on CORE-A and .3 on CORE-B. FW2 is intended to route without source NAT, with outbound NAT handled at FW1 (in addition to GNS3's upstream NAT). Identity and SOC use dedicated links; APP and DB share a tagged service trunk. DMZ and deception labels represent distinct perimeter segments, not necessarily tagged subinterfaces.

## Design evolution

- The October baseline proposed VLAN4090 and a management VLAN99. Later NETBASE runbooks use VLAN190 and exclude VLAN99.
- Earlier notes describe PAgP as a design option. Phase 1 notes and later CLI outputs show two-member LACP Po1, which is the documented implementation.
- The original shared service-switch design was replaced by separate Identity, SOC and APP/DB switches in the later guides and topology.
- Administration VLAN60 and PAWs are visible in GNS3 but remain demonstration-only in the current execution scope.
- The Phase 5 notes record a move from `corp.example.test` / CORP to `payatlas.test` / PAYATLAS; actual domain settings still require screenshot confirmation.
- The current topology's WAN interface label differs from the Phase 4 runbook. Physical NIC-to-interface mappings must be reconciled against current appliance settings before publishing port-level details.

## Resilience boundaries

HSRP is gateway redundancy, LACP is inter-core link aggregation, and pfSense Failover LAGG is firewall-to-core link redundancy. These mechanisms are distinct. The two firewalls have different roles and do not form a firewall HA cluster. DHCP runs on DC1 in the current plan, so AD/DNS replication is not DHCP HA.

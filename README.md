# PayAtlas — Enterprise Network Security & Defense in Depth

**Enterprise network security and access control in GNS3** · ENSA Tétouan · GCSE3 · 2026–2027

**Yahya DKIOUAK — Person 1** · Collaborative academic project (M352 & M354)

**Status:** Work in progress · Evidence updated 13 December 2026

PayAtlas is a fictional company with four departments sharing an Active Directory domain. I built the core switching layer and worked on routing, firewall policy and identity controls with a second operator. This repository documents my contribution across phases 0–5 and identifies where the results depend on both operators.

[Read the French report](report/M352-M354-PROJECT.pdf) · [Explore the test matrix](validation/README.md) · [Review configuration excerpts](configs/README.md)

![Logical topology of PayAtlas](assets/architecture.svg)

[Original GNS3 topology (10 December 2026)](assets/gns3-topology.png) · [Failover retest diagram](assets/failover.svg)

The logical view simplifies physical links. The original GNS3 capture is historical, not a new live-state inspection.

## What the tests showed

- **A selected backup link can still drop traffic.** FW2 switched to em1 while the far-end switch port was shut. After the port was restored, MAC learning and client probes confirmed the secondary path. [Failure and retest](docs/architecture.md)
- **DNS success changed meaning during deployment.** Direct public DNS worked during initial egress checks. After domain rollout, the same path was denied while internal resolvers still returned external answers. [Policy decisions](docs/security.md)
- **Identity and network location were tested separately.** Two accounts on the same Windows workstation could use their own folders and were denied cross-department access. VPCS clients provided separate network tests. [Evidence index](validation/README.md)

## Engineering scope

| My work · Person 1 | Person 2 | Joint checks |
|---|---|---|
| Both cores at Layer 2, CORE-A SVIs and HSRP, FW2 failover, APP and Identity | Access switching, CORE-B routing, DB and SOC interfaces | Transit, MAC movement and end-to-end reachability |
| FW1 WAN and DMZ, HR and Finance ACLs, selected return routes and source NAT | FW1 transit and deception, Development and IT policy, remaining NAT | Egress and directional isolation |
| DC1, forest, DNS, DHCP service, HR and Finance, workstation baseline and NTFS | DC2, NTP service, domain join, audit policies, Development and IT | Replication, time hierarchy and workstation behavior |

## Technology stack

| Layer | Technologies |
|---|---|
| Lab | GNS3, Cisco IOSvL2, VPCS, Wireshark |
| Network | 802.1Q, VTP v2, PVST+, LACP, SVIs, HSRPv2, static routes, ingress ACLs |
| Firewalls | OPNsense, pfSense, failover LAGG, source NAT, stateful rules |
| Identity and endpoints | Windows Server, AD DS, DNS, DHCP, NTP, GPO, Windows Firewall, NTFS, PowerShell |
| Planned or incompletely verified services | WAF, PostgreSQL, Wazuh/SOC, deception, privileged administration |

## Repository guide

| Resource | Purpose |
|---|---|
| [Individual contributions](docs/contributions.md) | Personal responsibilities, shared results and scope boundaries |
| [Roadmap](docs/roadmap.md) | Remaining validation and future implementation |
| [Phase notes](docs/phases.md) | Implementation decisions and ownership by phase |
| [IP plan](docs/addressing.md) | Subnets, transit peers, gateways and DHCP |
| [Architecture](docs/architecture.md) | Forwarding paths and failover analysis |
| [Security policy](docs/security.md) | Enforcement points and outstanding risks |
| [Report source](report/src/README.md) | Modular XeLaTeX project, TikZ and cropped evidence |

**Scope boundary.** Automatic virtual carrier-loss detection remains unresolved; the successful guest-NIC retest does not prove automatic recovery from a remote switch shutdown. Full core loss, application delivery through the WAF, a database transaction, centralized SOC alert handling and disaster recovery remain unverified. The repository contains selected sanitized evidence from the December 2026 lab. It excludes live access details, appliance images, complete configurations, raw conversations and private source documents.

# PayAtlas — Enterprise Network Security & Defense in Depth

**Academic team project · ENSA Tétouan · 2026–2027**
**Status: In development — documentation checkpoint: 10 December 2026**

A collaborative GNS3 lab simulating a segmented enterprise network with redundant Cisco switching, layered OPNsense and pfSense firewalls, centralized Windows identity services and a roadmap for security auditing and SOC monitoring.

This repository presents the shared architecture and the individual workstream of **Yahya Dkiouak (Person 1)**. It is not a final deployment report or a production-ready security architecture.

## Architecture

![PayAtlas logical architecture](assets/topology/logical-architecture.svg)

[View the original GNS3 topology screenshot](assets/topology/gns3-topology.png).

The logical diagram groups service networks and simplifies individual cable paths. Its status labels distinguish implementation evidence from pending service validation. Automatic virtual carrier-loss detection remains unresolved; the two firewalls do not form an HA pair.

The topology includes two core switches, four departmental networks, two firewalls, isolated service zones, an identity network, a DMZ, a deception zone and a designated SOC network. Nodes shown in the topology are not necessarily running or fully configured. The administration zone is a demonstration placeholder.

See [architecture and design decisions](docs/architecture.md) for the logical layout and revised address plan.

## Individual contribution — Yahya Dkiouak

- Shared remote GNS3 environment over Tailscale: server connectivity, authenticated API access and collaboration setup.
- Cisco core switching: VLANs, VTP v2, PVST+, 802.1Q trunks and two-member LACP EtherChannel.
- CORE-A Layer 3 SVIs, HSRPv2 and routing; coordination with the CORE-B workstream.
- Internal pfSense firewall: Identity and APP interfaces, failover LAGG and static routes.
- Perimeter OPNsense and internal firewall policy: routing, outbound NAT, HR/Finance access policy and ingress ACLs on both cores.
- Windows identity workstream: DC1, DNS, HR/Finance directory structure, DHCP scopes, relay and access-policy refinement; HR/Finance user GPOs and a Pilot OU workstation security baseline configured. Client-side verification is ongoing.

The exact boundary between assignments, reported work and evidence is maintained in [individual contributions](docs/contributions.md).

## Implementation progress

| Workstream | Current documentation status |
| --- | --- |
| Shared lab preparation | Working environment reported in notes |
| Phase 1 — Core switching | LACP member failure tests reported; later CLI corroborates healthy bundle |
| Phase 2 — Core routing and HSRP | Normal HSRP roles corroborated by later CLI; failover evidence outstanding |
| Phase 3 — Internal firewall | Interface/routing work documented; virtual carrier-loss limitation identified |
| Phase 4 — Perimeter and baseline policy | Routing, NAT and ACL work recorded; selected NAT, ACL and guest-link recovery evidence reviewed |
| Phase 5 — Identity and DHCP | In progress; HR/Finance DHCP, DNS and ICMP isolation evidenced; directory membership and GPO configuration documented; client enforcement pending |
| Application, WAF, deception, auditing and SOC | Planned or topology placeholders; service-level verification not established |

## Technical documentation

| Document | Scope |
| --- | --- |
| [Project scope](docs/project-scope.md) | Academic requirements and boundaries |
| [Architecture](docs/architecture.md) | Network zones, design changes and routing |
| [Individual contributions](docs/contributions.md) | Person 1 responsibilities and team attribution |
| [Lab setup](docs/phases/00-lab-setup.md) | Shared GNS3, VM setup and troubleshooting |
| [Phase 1](docs/phases/01-core-switching.md) | VLANs, VTP, STP, LACP |
| [Phase 2](docs/phases/02-core-routing.md) | SVIs and HSRPv2 |
| [Phase 3](docs/phases/03-internal-firewall.md) | pfSense routing and LAGG |
| [Phase 4](docs/phases/04-perimeter-security.md) | OPNsense, NAT, filtering and ACLs |
| [Phase 5](docs/phases/05-identity-dhcp.md) | AD DS, DNS, DHCP and Group Policy |
| [Validation register](docs/validation.md) | Reported results, CLI evidence and pending tests |
| [Roadmap](docs/roadmap.md) | Next implementation and documentation checkpoints |

## Technology stack

GNS3 · Cisco IOSvL2 · OPNsense · pfSense · Windows Server · Active Directory · DNS · DHCP · Ubuntu Server · Tailscale · Wireshark. Wazuh, reverse proxy/WAF and PostgreSQL are part of the intended service architecture; completed service integration is not claimed.

## Team and publication

- Yahya Dkiouak — Person 1 workstream.
- Other team members and their responsibilities will be added with their agreement.

This repository intentionally excludes raw notes, passwords, private remote-access details, appliance images, configuration exports and full project backups. The lab is for authorized academic simulation. Team publication permission and screenshot review are required before public release.

## Selected validation evidence

- [Core switching — surviving VLAN20 ARP](assets/evidence/phase-01/arp-surviving-gi1-2.png)
- [Perimeter — source NAT](assets/evidence/phase-04/opnsense-source-nat.png)
- [Failover troubleshooting — backup member active](assets/evidence/phase-04/lagg-backup-active.png)
- [Identity — active HR and Finance leases](assets/evidence/phase-05/dc1-hr-fin-leases.png)

- [Identity — HR/Finance group membership](assets/evidence/phase-05/hr-fin-users-groups-membership.png)
- [Endpoint hardening — Pilot workstation GPO](assets/evidence/phase-05/ws-baseline-gpo-settings.png)

See the [evidence index](assets/evidence/README.md) for all reviewed captures and limitations.

# M352 & M354 PROJECT

**Enterprise network security and access control in GNS3** · PayAtlas lab · 2026

PayAtlas is a fictional company with four departments sharing an Active Directory domain. This repository documents the individual Person 1 contribution across internal phases 0–5, while identifying Person 2's complementary work and the joint checks needed to establish the final result.

## Reports

| Edition | Color | Black and white |
|---|---|---|
| French professional report · 40 pages | [Read the report](report/M352-M354-FR-Color.pdf) | [Print edition](report/M352-M354-FR-BW.pdf) |
| English technical reproduction guide · 102 pages | [Open the guide](report/M352-M354-EN-Color.pdf) | [Print edition](report/M352-M354-EN-BW.pdf) |

Start with the French overview for design decisions and measured results. For a rebuild, use the English procedure index on pages 3–4 and keep a separate copy of the [acceptance checklist](validation/reproduction.md).

[Individual contributions](docs/contributions.md) · [Validation matrix](validation/README.md) · [Configuration excerpts](configs/README.md) · [Guide navigation](docs/reproduction-report-plan.md)

![PayAtlas logical network architecture and contribution map](assets/architecture.svg)

[Color architecture SVG](assets/architecture.svg) · [Monochrome architecture SVG](assets/architecture-bw.svg) · [Color failover SVG](assets/failover.svg) · [Monochrome failover SVG](assets/failover-bw.svg)

The diagrams retain the complete logical design. **P1 / P2 / JOINT / OUTSIDE** badges identify responsibility; **Validated / Partial / Planned / Pending** describe project-wide status independently. Pending application or SOC work is not attributed to Person 1.

## What the tests showed

- **A selected backup link can still drop traffic.** FW2 selected em1 while the far-end CORE-B port was shut. After the port was restored, MAC learning and client probes confirmed the secondary path. Convergence time and preservation of an existing TCP session were not measured. [Failover analysis](docs/architecture.md)
- **DNS policy changed after domain deployment.** Direct public DNS worked during initial egress checks. After the domain rollout, direct port 53 requests were denied while the internal resolvers continued to return external answers. DoH/DoT coverage is not claimed. [Security policy](docs/security.md)
- **Identity and network location were tested separately.** HR and Finance identities used their own local folders and were denied cross-department access on CLIENT1. VPCS clients provided separate network tests; this does not establish Windows domain connectivity from every department VLAN. [Evidence index](validation/README.md)

## Engineering scope

| Person 1 | Person 2 | Joint checks |
|---|---|---|
| Both core switches at Layer 2, CORE-A SVIs/HSRP, FW2 failover LAGG, APP10 and Identity paths | Access switches, CORE-B Layer 3, DB80 and SOC interfaces | Transit reachability, MAC movement and selected failover checks |
| FW1 WAN/DMZ, FW2 transit-side work, selected routes/NAT, HR and Finance ACLs | FW1 transit/Deception, remaining routes/NAT, Dev/IT policy | Egress, directional isolation and secondary-path retest |
| DC1, forest/DNS, HR/Finance identities, DHCP scopes 20/30, workstation baseline, HR/Finance GPO/NTFS and DC1 exports | DC2, FW1 NTP service, domain join, audit policies and Dev/IT identity work | Replication, time hierarchy and selected workstation behavior |

## Repository guide

| Resource | Purpose |
|---|---|
| [Build all editions](report/README.md) | Shared LaTeX resources, evidence and SVG rendering |
| [Phase notes](docs/phases.md) | Implementation decisions and ownership by phase |
| [IP plan](docs/addressing.md) | Subnets, transit peers, gateways and DHCP |
| [Architecture](docs/architecture.md) | Forwarding paths, diagram variants and failover analysis |
| [Contributions](docs/contributions.md) | Person 1, Person 2 and joint work attribution |
| [Security policy](docs/security.md) | Enforcement points and outstanding risks |
| [Validation matrix](validation/README.md) | Observed tests and limitations |
| [Configuration excerpts](configs/README.md) | Sanitized, selected configuration fragments |

**Scope boundary.** Full CORE-A outage, application delivery through the WAF, a database transaction, centralized SOC alert handling and disaster recovery remain unverified. The repository contains selected sanitized evidence from the December 2026 lab. It excludes live access details, appliance images, complete private configurations, raw conversations and private source documents.

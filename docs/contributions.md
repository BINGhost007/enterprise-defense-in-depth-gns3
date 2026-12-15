# Individual contributions and shared dependencies

[Overview](../README.md) · [Architecture](architecture.md) · [Phases](phases.md)

The architecture diagrams retain the complete project design. Their **P1**, **P2**, **JOINT** and **OUTSIDE** badges describe responsibility, not implementation status. The status labels (Validated, Partial validation, Planned and Service pending) describe the maturity of the corresponding project-level component.

## Responsibility by phase

| Phase | Person 1 — this report | Person 2 | Joint work / dependency |
|---|---|---|---|
| 0 · Platform | Remote client access, creation of the shared project and participation in cabling and node preparation | GNS3 VM hosting, Windows-side access and shared-environment checks | Shared topology and service-node preparation; not every initial installation can be attributed individually |
| 1 · Switching | Layer 2 configuration on both core switches: VLANs, VTP, trunks, STP and LACP Po1 | Department and service access-switch implementation | Coordinated links and end-to-end switching checks |
| 2 · Routing | CORE-A SVIs, Layer 3 routing and HSRPv2 | CORE-B Layer 3 routing and standby peer | Five HSRP groups and client gateway checks |
| 3 · FW2 services | FW2 transit-side work, LAGG failover, APP10 and Identity interfaces, HR/Finance return routes | DB80 and SOC interfaces, CORE-B-side routes and Development/IT service paths | Transit reachability and controlled secondary-path tests |
| 4 · Perimeter | FW1 WAN and DMZ, FW2 transit-side work, selected return routes and NAT for networks 10/20/30/70, HR/Finance core ACLs and associated policy | FW1 transit-side work, Deception zone, CORE-B default path and Development/IT policy | Coordinated firewall and core policy checks; secondary-path retest |
| 5 · Identity | DC1, forest, DNS, HR/Finance accounts and policy, DHCP scopes 20/30, relays and related core ACLs, workstation baseline, user GPOs, local NTFS checks and DC1 exports | DC2, FW1 NTP service, domain join, audit policy and Development/IT accounts and scopes | Replication, time hierarchy and selected workstation behavior checks |

## How to read the diagrams

- **P1** identifies work performed by Person 1. For example, the DMZ badge refers to FW1 zone and perimeter-policy work; it does not claim that the WAF application service was deployed or validated.
- **P2** identifies work assigned to Person 2, including access switching, CORE-B Layer 3, DB80/SOC interfaces, Deception and the DC2/Development/IT workstream.
- **JOINT** identifies shared infrastructure or checks that depend on both operators. It does not mean every subcomponent was independently implemented by both.
- **OUTSIDE** identifies design placeholders or work not attributed to Person 1.

## Project-wide status retained for context

| Status | Meaning in this project | Attribution boundary |
|---|---|---|
| Validated | A specific observed test met its stated criterion | The test may be individual or joint; consult the validation matrix |
| Partial validation | Only part of the intended behavior was demonstrated, such as network reachability without an application transaction | Does not imply that Person 1 owns the unfinished service-level work |
| Planned | A design element or placeholder remains for a later implementation step | Admin VLAN 60 / PAW nodes remain demonstration placeholders and are outside Person 1's implementation |
| Service pending | A service-level outcome has not been demonstrated | WAF-to-WebAPP transaction, DB transaction and SOC event-to-alert workflow are not claimed as Person 1 deliverables |

A **P1** badge on APP10, Identity or FW1 refers to the network, firewall, routing or identity tasks listed above. It must not be read as ownership of a pending application, database or SOC service. The complete test-by-test evidence and limitations are recorded in the [validation matrix](../validation/README.md).

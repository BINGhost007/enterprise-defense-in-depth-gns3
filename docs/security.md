# Security policy

## Enforcement points

| Layer | Decision | Limit |
|---|---|---|
| Cisco ingress ACLs | Filter traffic entering each departmental SVI, including lateral routes. Permit required replies and service exceptions before broad denials. | Stateless. Direction matters. |
| FW2 · pfSense | Apply stateful controls between departments and services. Permit covered relay and domain flows. Preserve internal source addresses. | Does not see local inter-department routing. |
| FW1 · OPNsense | Apply DMZ and WAN rules, route return traffic and perform manual source NAT. | A translation rule alone grants no access. |
| Active Directory and CLIENT1 | Apply user policies, Windows Firewall defaults and group-based local NTFS permissions. | Local rights cannot establish remote SMB access. |

## Policy changes

Phase 4 tested public DNS as an egress diagnostic. Phase 5 clients received both domain controllers as DNS servers. The tested public resolver path failed after enforcement, then external lookup worked again with domain DNS. This does not settle encrypted DNS policy.

DC1 uses FW1 as its time source over UDP 123. Person 2 recorded DC2 and CLIENT1 synchronizing from DC1. The displayed event sample supports local logon review only. It does not demonstrate file auditing or centralized ingestion.

## Remaining decisions

- Decide whether all web requests must traverse the WAF. Require a correlated proxy and application request, then verify direct-path denial if mandatory.
- Demonstrate an application query to the database and a denied attempt from a normal workstation.
- Review temporary exceptions and prove the VLAN 60 administration path.
- Verify independent backups with an isolated restore, then record recovery time and data loss.
- Trace a controlled event from its source through the collector to an analyst decision.

[Detailed test records](../validation/README.md) · [Expanded English technical report](../report/M352-M354-EN-Color.pdf)

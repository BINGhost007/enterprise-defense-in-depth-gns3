# Phase 5 — Identity, DHCP and domain security

**In progress — latest notes dated 10 December 2026.**

Person 1 owns DC1, the AD forest and DNS workstream, shared OU structure, HR/Finance policy, DHCP role and HR/Finance scopes, and corresponding relay/ACL changes on both cores. Person 2 owns DC2 replication and DEV/IT policy work. Later joint work includes domain join, GPO validation, NTFS access testing and backups.

The personal notes document a revised lab domain name (`payatlas.test`, PAYATLAS) rather than the older `corp.example.test` plan. Screenshot references cover DC1 promotion, AD DNS zones and SRV records, SYSVOL/NETLOGON, DNS forwarding, domain account policies and DHCP authorization. These references are not substitutes for the original images.

## DHCP and ACL checkpoint (G4)

The plan places DHCP on DC1 (10.10.70.10). Department scopes use .100–.199 and HSRP gateways .1; the two DNS servers are intended to be 10.10.70.10 and .11. DC2 is not a DHCP failover server. Both cores are intended to relay DHCP for the department VLANs.

The 10 December notes contain actual `show ip access-lists` output for HR_INGRESS and FINANCE_INGRESS on both cores. These outputs show HSRP permits, DHCP broadcast/renewal/relay-return ACEs and the broader policy structure. The notes also reference active scopes, HR/Finance leases and DHCP/DNS/ACL tests. Original screenshots and fresh relay captures are required to confirm end-to-end lease delivery and both relay paths.

## Remaining identity work

Full DC replication and time checks, client DHCP readiness, domain join and secure channel, workstation/user GPO application, NTFS access boundaries, integrated positive/negative tests and backup validation remain to be confirmed. No final Phase 5 sign-off is claimed.

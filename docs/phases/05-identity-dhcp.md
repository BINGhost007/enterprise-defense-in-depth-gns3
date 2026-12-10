# Phase 5 — Identity, DHCP and domain security

**In progress — latest notes dated 10 December 2026.**

Person 1 owns DC1, the AD forest and DNS workstream, shared OU structure, HR/Finance policy, DHCP role and HR/Finance scopes, and corresponding relay/ACL changes on both cores. Person 2 owns DC2 replication and DEV/IT policy work. Later joint work includes domain join, GPO validation, NTFS access testing and backups.

The personal notes document a revised lab domain name (`payatlas.test`, PAYATLAS) rather than the older `corp.example.test` plan. Screenshot references cover DC1 promotion, AD DNS zones and SRV records, SYSVOL/NETLOGON, DNS forwarding, domain account policies and DHCP authorization. Reviewed screenshots confirm DC1 DNS SRV records and domain password policy; they do not establish full DC replication.

## DHCP and ACL checkpoint (G4)

The plan places DHCP on DC1 (10.10.70.10). Department scopes use .100–.199 and HSRP gateways .1; the two DNS servers are intended to be 10.10.70.10 and .11. DC2 is not a DHCP failover server. Both cores are intended to relay DHCP for the department VLANs.

The 10 December notes contain actual `show ip access-lists` output for HR_INGRESS and FINANCE_INGRESS on both cores. These outputs show HSRP permits, DHCP broadcast/renewal/relay-return ACEs and the broader policy structure. The notes also reference active scopes, HR/Finance leases and DHCP/DNS/ACL tests. Reviewed screenshots confirm active scopes and successful leases for HR and Finance. Both relay paths still require packet-level confirmation.

## Remaining identity work

Full DC replication and time checks, client DHCP readiness, domain join and secure channel, workstation/user GPO application, NTFS access boundaries, integrated positive/negative tests and backup validation remain to be confirmed. No final Phase 5 sign-off is claimed.

## Observed 10 December results

PC1 obtained 10.10.20.100/24 via 10.10.20.1; PC2 obtained 10.10.30.100/24 via 10.10.30.1 after an initial failed DHCP attempt. Both list DC1 as DHCP server, .70.10/.70.11 as DNS servers and payatlas.test as domain. DC1 shows both active leases. Both endpoints resolved DC1 and example.com, reached external TCP/443, and received administrative prohibitions when probing each other by ICMP. HR had intermittent ICMP timeouts. TCP/443 probes are not full HTTPS validation; DNS server redundancy, both relay paths, direct lease renewal and Windows client domain join remain unverified.

## Selected validation screenshots

- [Ad dns srv records](../../assets/evidence/phase-05/ad-dns-srv-records.png) — DNS Manager shows payatlas.test LDAP and Kerberos SRV records for DC1.
- [Hr fin identity firewall rules](../../assets/evidence/phase-05/hr-fin-identity-firewall-rules.png) — pfSense TRANSIT shows scoped DHCP relay/renewal and AD rules applied; counters not proof of use.
- [Domain password policy](../../assets/evidence/phase-05/domain-password-policy.png) — Domain policy output shows complexity, 14-character minimum and lockout threshold 10 / 15 minutes.
- [Dhcp dns options](../../assets/evidence/phase-05/dhcp-dns-options.png) — Scope option 006 lists both intended DNS servers.
- [Dhcp active scopes](../../assets/evidence/phase-05/dhcp-active-scopes.png) — All four department scopes active, eight-hour leases.
- [Finance dhcp lease](../../assets/evidence/phase-05/finance-dhcp-lease.png) — PC2 first attempt fails; retry obtains 10.10.30.100/24 and expected options.
- [Hr dhcp lease](../../assets/evidence/phase-05/hr-dhcp-lease.png) — PC1 obtains 10.10.20.100/24 and expected options.
- [Dc1 hr fin leases](../../assets/evidence/phase-05/dc1-hr-fin-leases.png) — DC1 shows active leases for PC1 and PC2.
- [Hr dns isolation tests](../../assets/evidence/phase-05/hr-dns-isolation-tests.png) — HR gateway/DC/DNS/external TCP tests and Finance ICMP denial; intermittent ICMP timeouts visible.
- [Finance dns isolation tests](../../assets/evidence/phase-05/finance-dns-isolation-tests.png) — Finance gateway/DC/DNS/external TCP tests and HR ICMP denial.

# Phase 5 — Identity, DHCP and domain security

**In progress — 10 December 2026, G3/G5 configuration evidence update.**

Person 1 owns DC1, the AD forest and DNS workstream, shared OU structure, HR/Finance policy, DHCP role and HR/Finance scopes, and corresponding relay/ACL changes on both cores. Person 2 owns DC2 replication and DEV/IT policy work. Later joint work includes domain join, GPO validation, NTFS access testing and backups.

The personal notes document a revised lab domain name (`payatlas.test`, PAYATLAS) rather than the older `corp.example.test` plan. Screenshot references cover DC1 promotion, AD DNS zones and SRV records, SYSVOL/NETLOGON, DNS forwarding, domain account policies and DHCP authorization. Reviewed screenshots confirm DC1 DNS SRV records and domain password policy; they do not establish full DC replication.

## DHCP and ACL checkpoint (G4)

The plan places DHCP on DC1 (10.10.70.10). Department scopes use .100–.199 and HSRP gateways .1; the two DNS servers are intended to be 10.10.70.10 and .11. DC2 is not a DHCP failover server. Both cores are intended to relay DHCP for the department VLANs.

The 10 December notes contain actual `show ip access-lists` output for HR_INGRESS and FINANCE_INGRESS on both cores. These outputs show HSRP permits, DHCP broadcast/renewal/relay-return ACEs and the broader policy structure. The notes also reference active scopes, HR/Finance leases and DHCP/DNS/ACL tests. Reviewed screenshots confirm active scopes and successful leases for HR and Finance. Both relay paths still require packet-level confirmation.

## AD accounts and group membership (G3)

PowerShell evidence lists four enabled lab users (`hr.test`, `fin.test`, `dev.test`, `it.test`) and four global security groups (`GG_HR`, `GG_Finance`, `GG_DevSupport`, `GG_IT`). The membership queries show `hr.test` in Domain Users and GG_HR, and `fin.test` in Domain Users and GG_Finance. DEV/IT objects are shared project context, not Person 1 individual achievements. The queries do not explicitly target both DCs; cross-DC replication is not established.

## Group Policy configuration (G5)

| GPO | Enabled link | Scope |
| --- | --- | --- |
| P5-HR-User | LAB/Users/HR | User policy |
| P5-Finance-User | LAB/Users/Finance | User policy |
| P5-WS-Baseline | LAB/Workstations/Pilot | Computer policy |

All three reports show Authenticated Users security filtering and Enforced = No. The OU links determine the intended scope; Enforced = No does not mean the policy is disabled. Both user policies prohibit Control Panel/PC settings access and enable a password-protected screen saver with a 600-second timeout.

The workstation baseline report shows Interactive logon: Machine inactivity limit = 600 seconds, and Turn off Microsoft Defender Antivirus = Disabled (the policy does not request Defender shutdown). Separate firewall editor screenshots show Domain, Private and Public profiles set to On, default inbound Block and outbound Allow. The supplied settings report does not enumerate those firewall profile values, so editor screenshots document selected settings rather than proving effective firewall policy on a client. The Pilot link does not demonstrate deployment to all workstation OUs.

Client domain join, secure channel, resultant policy, actual lock behavior, Control Panel restrictions and active firewall/antivirus health are not established by these server-side screenshots. No cross-DC GPO replication result or G5 sign-off is claimed.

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

## Additional G3/G5 configuration screenshots

- [Hr fin users groups membership](../../assets/evidence/phase-05/hr-fin-users-groups-membership.png) — PowerShell lists four enabled test accounts and four global security groups; hr.test and fin.test have their respective department memberships plus Domain Users.
- [Hr user gpo link](../../assets/evidence/phase-05/hr-user-gpo-link.png) — P5-HR-User enabled and linked to LAB/Users/HR; Authenticated Users filtering, Enforced No.
- [Hr user gpo settings](../../assets/evidence/phase-05/hr-user-gpo-settings.png) — Control Panel restriction and password-protected screen saver enabled; timeout 600 seconds.
- [Finance user gpo link](../../assets/evidence/phase-05/finance-user-gpo-link.png) — P5-Finance-User enabled and linked to LAB/Users/Finance; Authenticated Users filtering, Enforced No.
- [Finance user gpo settings](../../assets/evidence/phase-05/finance-user-gpo-settings.png) — Same user policy settings as HR: Control Panel restriction and password-protected screen saver, 600 seconds.
- [Ws firewall domain](../../assets/evidence/phase-05/ws-firewall-domain.png) — Domain profile editor: firewall On, inbound Block, outbound Allow.
- [Ws firewall private](../../assets/evidence/phase-05/ws-firewall-private.png) — Private profile editor: firewall On, inbound Block, outbound Allow.
- [Ws firewall public](../../assets/evidence/phase-05/ws-firewall-public.png) — Public profile editor: firewall On, inbound Block, outbound Allow.
- [Ws baseline gpo link](../../assets/evidence/phase-05/ws-baseline-gpo-link.png) — P5-WS-Baseline enabled and linked to LAB/Workstations/Pilot; Authenticated Users filtering, Enforced No.
- [Ws baseline gpo settings](../../assets/evidence/phase-05/ws-baseline-gpo-settings.png) — GPO settings report shows machine inactivity limit 600 seconds and Turn off Microsoft Defender Antivirus Disabled; no client enforcement shown.

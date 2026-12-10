# Reviewed validation evidence

39 selected screenshots from 51 supplied images, dated 4 November–10 December 2026 (29 previously reviewed plus 10 of 14 new G3/G5 captures). Captions distinguish directly visible output from context recorded in personal notes. Selected screenshots are re-encoded without original metadata; opaque masks or crops remove device identifiers, VTP digest, MACs, client IDs, local console details, GUID and raw packet bytes where present. Lab addresses and host labels are retained for reproducibility. Not a full security audit or final team acceptance.

| Phase | Screenshot | Observed result / boundary |
| --- | --- | --- |
| 01 | [core-a-vlan-vtp](phase-01/core-a-vlan-vtp.png) | CORE-A VLAN table and VTP v2 server, revision 5; peer synchronization is not shown. |
| 01 | [arp-surviving-gi1-2](phase-01/arp-surviving-gi1-2.png) | VLAN20 ARP on Gi1/2; notes identify Gi0/0 shutdown as the stimulus. |
| 01 | [arp-surviving-gi0-0](phase-01/arp-surviving-gi0-0.png) | VLAN20 ARP on Gi0/0; notes identify Gi1/2 shutdown as the stimulus. |
| 02 | [core-a-connected-routes](phase-02/core-a-connected-routes.png) | CORE-A connected routes for four departments and VLAN190. |
| 02 | [hr-gateway-pings](phase-02/hr-gateway-pings.png) | PC1 reaches VIP .1 and both core SVI addresses .2/.3. |
| 03 | [pfsense-transit-ping](phase-03/pfsense-transit-ping.png) | FW2 transit .9 reaches HSRP VIP .12: four replies. |
| 03 | [cisco-shutdown-ping-failure](phase-03/cisco-shutdown-ping-failure.png) | Transit ping after Cisco shutdown: 100% loss; notes report missing carrier propagation. |
| 04 | [pre-nat-transit-capture](phase-04/pre-nat-transit-capture.png) | TCP/443 traffic between 10.10.50.250 and 1.1.1.1 on FW2–FW1 transit. |
| 04 | [wan-nat-capture](phase-04/wan-nat-capture.png) | WAN-side TCP/443 capture with translated lab WAN source; compare preceding transit capture. |
| 04 | [hr-denied-paths](phase-04/hr-denied-paths.png) | HR probes to DB/SOC/deception and lab WAN addresses receive administrative prohibitions. |
| 04 | [department-acl-counters](phase-04/department-acl-counters.png) | CORE-A HR and Finance deny counters show matches. |
| 04 | [backup-core-port-shutdown](phase-04/backup-core-port-shutdown.png) | CORE-B Gi1/1 configuration shows shutdown. |
| 04 | [backup-core-port-restored](phase-04/backup-core-port-restored.png) | CORE-B Gi1/1 brought up; line protocol up. |
| 04 | [lagg-backup-active](phase-04/lagg-backup-active.png) | Manual guest em0 down selects em1 as active. |
| 04 | [soc-hr-backup-ping](phase-04/soc-hr-backup-ping.png) | SOC-side ping to PC1 succeeds 5/5 during the guest-interface test according to notes. |
| 04 | [lagg-primary-restored](phase-04/lagg-primary-restored.png) | Manual guest em0 up restores em0 as active. |
| 04 | [hr-external-connectivity](phase-04/hr-external-connectivity.png) | PC1 reaches FW1, external IP and TCP/443 after restoration; not an HTTPS application test. |
| 04 | [opnsense-source-nat](phase-04/opnsense-source-nat.png) | OPNsense GUI shows eight manual WAN source NAT entries. |
| 04 | [pfsense-nat-disabled](phase-04/pfsense-nat-disabled.png) | pfSense GUI shows outbound NAT disabled. |
| 05 | [ad-dns-srv-records](phase-05/ad-dns-srv-records.png) | DNS Manager shows payatlas.test LDAP and Kerberos SRV records for DC1. |
| 05 | [hr-fin-identity-firewall-rules](phase-05/hr-fin-identity-firewall-rules.png) | pfSense TRANSIT shows scoped DHCP relay/renewal and AD rules applied; counters not proof of use. |
| 05 | [domain-password-policy](phase-05/domain-password-policy.png) | Domain policy output shows complexity, 14-character minimum and lockout threshold 10 / 15 minutes. |
| 05 | [dhcp-dns-options](phase-05/dhcp-dns-options.png) | Scope option 006 lists both intended DNS servers. |
| 05 | [dhcp-active-scopes](phase-05/dhcp-active-scopes.png) | All four department scopes active, eight-hour leases. |
| 05 | [finance-dhcp-lease](phase-05/finance-dhcp-lease.png) | PC2 first attempt fails; retry obtains 10.10.30.100/24 and expected options. |
| 05 | [hr-dhcp-lease](phase-05/hr-dhcp-lease.png) | PC1 obtains 10.10.20.100/24 and expected options. |
| 05 | [dc1-hr-fin-leases](phase-05/dc1-hr-fin-leases.png) | DC1 shows active leases for PC1 and PC2. |
| 05 | [hr-dns-isolation-tests](phase-05/hr-dns-isolation-tests.png) | HR gateway/DC/DNS/external TCP tests and Finance ICMP denial; intermittent ICMP timeouts visible. |
| 05 | [finance-dns-isolation-tests](phase-05/finance-dns-isolation-tests.png) | Finance gateway/DC/DNS/external TCP tests and HR ICMP denial. |
| 05 | [hr-fin-users-groups-membership](phase-05/hr-fin-users-groups-membership.png) | PowerShell lists four enabled test accounts and four global security groups; hr.test and fin.test have their respective department memberships plus Domain Users. |
| 05 | [hr-user-gpo-link](phase-05/hr-user-gpo-link.png) | P5-HR-User enabled and linked to LAB/Users/HR; Authenticated Users filtering, Enforced No. |
| 05 | [hr-user-gpo-settings](phase-05/hr-user-gpo-settings.png) | Control Panel restriction and password-protected screen saver enabled; timeout 600 seconds. |
| 05 | [finance-user-gpo-link](phase-05/finance-user-gpo-link.png) | P5-Finance-User enabled and linked to LAB/Users/Finance; Authenticated Users filtering, Enforced No. |
| 05 | [finance-user-gpo-settings](phase-05/finance-user-gpo-settings.png) | Same user policy settings as HR: Control Panel restriction and password-protected screen saver, 600 seconds. |
| 05 | [ws-firewall-domain](phase-05/ws-firewall-domain.png) | Domain profile editor: firewall On, inbound Block, outbound Allow. |
| 05 | [ws-firewall-private](phase-05/ws-firewall-private.png) | Private profile editor: firewall On, inbound Block, outbound Allow. |
| 05 | [ws-firewall-public](phase-05/ws-firewall-public.png) | Public profile editor: firewall On, inbound Block, outbound Allow. |
| 05 | [ws-baseline-gpo-link](phase-05/ws-baseline-gpo-link.png) | P5-WS-Baseline enabled and linked to LAB/Workstations/Pilot; Authenticated Users filtering, Enforced No. |
| 05 | [ws-baseline-gpo-settings](phase-05/ws-baseline-gpo-settings.png) | GPO settings report shows machine inactivity limit 600 seconds and Turn off Microsoft Defender Antivirus Disabled; no client enforcement shown. |

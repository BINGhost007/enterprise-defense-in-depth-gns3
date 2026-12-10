# Phase 4 — Perimeter and baseline policies

Person 1 assignment: FW1 WAN and DMZ, FW2 upstream, source-preserving internal routing, selected FW1 return routes/NAT, CORE-A default route and HR/Finance ACLs on both cores. Person 2 handles complementary networks and firewall responsibilities.

## Documented policy design

- FW1 OPNsense handles outbound NAT; FW2 pfSense routes and filters without outbound NAT.
- Specific approved service rules precede logged private/special-purpose destination blocks, restricted external access and default deny.
- HR and Finance ingress ACLs are applied by design to both HSRP cores so either active gateway enforces the same policy.
- SOC management access is explicitly scoped; diagnostic rules are temporary. WAF/APP/DB and Wazuh permits are not proof of operational services.

## Evidence and limitations

Personal notes reference NAT, DNS/TCP Internet tests, allowed/blocked paths, fresh firewall management logins and pre/post-NAT captures. Reviewed screenshots now show representative source NAT, ACL matches and denied paths. Fresh GUI login and all service-specific tests are not established by this selection.

Direct CLI records show CORE-A normal HSRP roles, a healthy two-member LACP bundle and default route via 10.10.0.9. An earlier CORE-B snapshot shows no default route and Gi1/1 administratively down. Later CLI shows its default route via 10.10.0.9, Gi1/1 up and healthy Po1/HSRP standby. The last visible CORE-B route output is incomplete; verify all protected-network routes and current failover behavior before marking this phase fully accepted.

## Selected validation screenshots

- [Pre nat transit capture](../../assets/evidence/phase-04/pre-nat-transit-capture.png) — TCP/443 traffic between 10.10.50.250 and 1.1.1.1 on FW2–FW1 transit.
- [Wan nat capture](../../assets/evidence/phase-04/wan-nat-capture.png) — WAN-side TCP/443 capture with translated lab WAN source; compare preceding transit capture.
- [Hr denied paths](../../assets/evidence/phase-04/hr-denied-paths.png) — HR probes to DB/SOC/deception and lab WAN addresses receive administrative prohibitions.
- [Department acl counters](../../assets/evidence/phase-04/department-acl-counters.png) — CORE-A HR and Finance deny counters show matches.
- [Backup core port shutdown](../../assets/evidence/phase-04/backup-core-port-shutdown.png) — CORE-B Gi1/1 configuration shows shutdown.
- [Backup core port restored](../../assets/evidence/phase-04/backup-core-port-restored.png) — CORE-B Gi1/1 brought up; line protocol up.
- [Lagg backup active](../../assets/evidence/phase-04/lagg-backup-active.png) — Manual guest em0 down selects em1 as active.
- [Soc hr backup ping](../../assets/evidence/phase-04/soc-hr-backup-ping.png) — SOC-side ping to PC1 succeeds 5/5 during the guest-interface test according to notes.
- [Lagg primary restored](../../assets/evidence/phase-04/lagg-primary-restored.png) — Manual guest em0 up restores em0 as active.
- [Hr external connectivity](../../assets/evidence/phase-04/hr-external-connectivity.png) — PC1 reaches FW1, external IP and TCP/443 after restoration; not an HTTPS application test.
- [Opnsense source nat](../../assets/evidence/phase-04/opnsense-source-nat.png) — OPNsense GUI shows eight manual WAN source NAT entries.
- [Pfsense nat disabled](../../assets/evidence/phase-04/pfsense-nat-disabled.png) — pfSense GUI shows outbound NAT disabled.

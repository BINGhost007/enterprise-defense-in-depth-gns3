# Phase 4 — Perimeter and baseline policies

Person 1 assignment: FW1 WAN and DMZ, FW2 upstream, source-preserving internal routing, selected FW1 return routes/NAT, CORE-A default route and HR/Finance ACLs on both cores. Person 2 handles complementary networks and firewall responsibilities.

## Documented policy design

- FW1 OPNsense handles outbound NAT; FW2 pfSense routes and filters without outbound NAT.
- Specific approved service rules precede logged private/special-purpose destination blocks, restricted external access and default deny.
- HR and Finance ingress ACLs are applied by design to both HSRP cores so either active gateway enforces the same policy.
- SOC management access is explicitly scoped; diagnostic rules are temporary. WAF/APP/DB and Wazuh permits are not proof of operational services.

## Evidence and limitations

Personal notes reference NAT, DNS/TCP Internet tests, allowed/blocked paths, fresh firewall management logins and pre/post-NAT captures. The original images are not available in the uploaded archive, so results are not independently verified here.

Direct CLI records show CORE-A normal HSRP roles, a healthy two-member LACP bundle and default route via 10.10.0.9. An earlier CORE-B snapshot shows no default route and Gi1/1 administratively down. Later CLI shows its default route via 10.10.0.9, Gi1/1 up and healthy Po1/HSRP standby. The last visible CORE-B route output is incomplete; verify all protected-network routes and current failover behavior before marking this phase fully accepted.

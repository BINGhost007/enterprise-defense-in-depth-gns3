# Phase 2 — Core routing and HSRPv2

Person 1 configured CORE-A SVIs for VLANs20/30/40/50/190, IP routing and preferred HSRPv2 active priority 110. Person 2 owns the complementary CORE-B configuration (priority 100). Department virtual gateways use .1; transit virtual IP is 10.10.0.12.

Selected screenshots show CORE-A connected routes and PC1 reaching its virtual gateway and both core SVI addresses. Later Phase 4 CLI directly records CORE-A Active and CORE-B Standby for all five groups. It also records the expected connected routes on CORE-A.

The runbook differentiates single-SVI gateway takeover from paired-SVI inter-VLAN routed failover. The supplied Phase 2 notes do not establish either failure test result. Do not infer end-to-end failover from normal HSRP state.

## Selected validation screenshots

- [Core a connected routes](../../assets/evidence/phase-02/core-a-connected-routes.png) — CORE-A connected routes for four departments and VLAN190.
- [Hr gateway pings](../../assets/evidence/phase-02/hr-gateway-pings.png) — PC1 reaches VIP .1 and both core SVI addresses .2/.3.

# Phase 2 — Core routing and HSRPv2

Person 1 configured CORE-A SVIs for VLANs20/30/40/50/190, IP routing and preferred HSRPv2 active priority 110. Person 2 owns the complementary CORE-B configuration (priority 100). Department virtual gateways use .1; transit virtual IP is 10.10.0.12.

The Phase 2 notes reference SVI, HSRP, connected-route and PC1/PC2 gateway ping screenshots. Later Phase 4 CLI directly records CORE-A Active and CORE-B Standby for all five groups. It also records the expected connected routes on CORE-A.

The runbook differentiates single-SVI gateway takeover from paired-SVI inter-VLAN routed failover. The supplied Phase 2 notes do not establish either failure test result. Do not infer end-to-end failover from normal HSRP state.

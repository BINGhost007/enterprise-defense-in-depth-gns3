# Phase 3 — pfSense interfaces and routing

Person 1 was assigned the Identity70 and APP10 interfaces, Failover LAGG, CORE-A protected-network routes, HR/Finance return routes and narrow diagnostic firewall rules. The notes record interface configuration and tests through screenshot references, including Identity DC1 gateway ping and APP host gateway ping/tag proof.

## LAGG troubleshooting

The notes explicitly record that shutting CORE-A Gi1/1 did not cause the pfSense primary guest NIC to report carrier loss. A later guest-NIC-down test reportedly selected the backup member and restored the primary afterward. Additional GNS3 link-suspension and failed Cisco-port-shutdown tests are referenced. These are different failure stimuli and must not be conflated.

**Limitation:** automatic firewall-to-core failover on Cisco port shutdown is not established. Retest carrier propagation, backup path reachability and fresh traffic before claiming full resilience. Phase 4 adds additional troubleshooting evidence references, but the original images are unavailable in this package.

Temporary Phase 3 diagnostic rules are not the final security policy.

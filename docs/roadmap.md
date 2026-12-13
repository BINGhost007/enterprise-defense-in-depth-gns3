# Roadmap

Evidence checkpoint: 13 December 2026. Phases 0–5 are documented; this is not a claim that every acceptance test has passed.

| Next verification | Closure criterion |
|---|---|
| Core and firewall resilience | Timed full-core loss and automatic carrier-loss behavior; distinguish HSRP, LACP and LAGG |
| Application and WAF | Correlated proxy/backend transaction; decide and test whether direct access must be denied |
| Database | Successful application transaction and denied ordinary-client access |
| Department and endpoint coverage | Extend test coverage beyond sampled HR/Finance identities and flows; verify effective workstation settings |
| Administration VLAN 60 | Demonstrate authorized and denied administrative paths |
| SOC and deception | Trace an authorized lab event from source through collector to triage; document deception isolation |
| Recovery | Independent system-state backup and isolated restore, with recovery objectives measured |
| Policy cleanup | Review temporary exceptions, repeat allowed/denied flows and retain evidence |

Update [validation](../validation/README.md) only when evidence is available. Keep raw configurations, sensitive exports and original source notes outside the repository. Obtain agreement from teammates before public release.

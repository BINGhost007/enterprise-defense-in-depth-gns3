# Reproduction record

Copy this sheet for a new isolated run. The [historical results](README.md) are separate. Record date, operator, image versions, configuration revision and the rollback point privately. For each check record pass, fail, blocked or out of scope, with a timestamp and a redacted artifact. Never infer a pass from an empty field.

| Check | Required observation | Evidence to retain |
|---|---|---|
| 0.01–06 | Both clients see the same saved project. Match adapter roles before starting the topology. | Redacted node and link inventory |
| 1.01–07 | Verify VLANs, root and trunks. With one Po1 member down, trigger fresh ARP. Restore both members. | Bundled state before, during and after plus frame summary |
| 2.01–04 | Confirm five HSRP groups on both peers. Compare physical and virtual gateway replies. | Paired role tables and client addresses |
| 2.05 | Treat complete core loss as a separate coordinated exercise. | If performed, timed service probes and recovery state |
| 3.01–07 | Verify em5 tags, em3, lagg0, next hops and the APP gateway. Retire temporary diagnostic passes. | Interface and route summaries |
| 4.01–04 | Confirm return routes, WAN translation only and destination exclusions. | Redacted inside and translated tuples |
| 4.05–10 | Pair a permitted request with a denied lateral attempt. Locate the first matching control. | Before and after ACL counters or matching log |
| 4.11 | Verify far-end Gi1/1, exercise em1, test fresh traffic, restore em0. | Active member, learned MAC, ICMP and HTTPS result |
| 5.01–06 | Confirm discovery, DNS forwarding, recent NTP sync, replication and shares. | Per-controller answers and summary |
| 5.07–09 | Compare OU placement, policy and ordinary group tokens. | Scope and group membership without real identities |
| 5.10–14 | Renew both scopes. Resolve externally via internal DNS, deny direct DNS, restore DHCP. | Lease options, denied query and recovered lookup |
| 5.15–17 | Check pilot computer policy and both users. Verify own read/write and denied cross-access. | Applied policies and four permission outcomes |
| 5.18–19 | Inspect local event sampling and archive contents. | Redacted counts and inventory only |

## Close the window

- [ ] Confirm link restoration, intended gateway roles, DHCP resolver settings and removal of temporary exceptions.
- [ ] Record any missing prerequisite and its owner. Preserve failed attempts when a correction changes the result.
- [ ] Track application delivery, SOC correlation and isolated recovery under their own acceptance criteria. A local event, gateway response or archive alone is insufficient.
- [ ] Remove credentials, private endpoints, host identifiers and unrelated activity from any evidence selected for publication.

# Validation matrix

**Validated** means the observed result met the stated criterion. **Tested — failed** preserves an unsuccessful run. **Configured** means the setting is present without a matching service transaction. **Open** means the target outcome has insufficient evidence. **Outside scope** identifies work not performed in this review.

Evidence links reuse the exact cropped images embedded in the [report](../report/M352-M354-PROJECT.pdf). Page references refer to that PDF. Synthetic test account names remain visible. Blue masks remove unique identifiers.

| ID | Check and criterion | Finding | Status | Evidence |
|---|---|---|---|---|
| P0-01 | Both operators open the same server project | Shared project confirmed | Validated · joint | p. 7, original access details withheld |
| P1-01 | Remove a Po1 member and check forwarding | Po1 remained up, VLAN 20 ARP visible | Validated | [Po1](../report/src/figures/down.png) · [ARP](../report/src/figures/arp2.png) |
| P2-01 | Confirm five complementary HSRP groups | CORE-A active, CORE-B standby | Validated · joint | [A](../report/src/figures/hsA.png) · [B](../report/src/figures/hsB.png) |
| P2-02 | Maintain a session through complete core loss | No timed takeover record | Open | p. 15 |
| P3-01 | WebAPP reaches its own gateway | Four replies | Validated | [Gateway](../report/src/figures/app.png) |
| P3-02 | FW2 reaches DB host | Four replies reported by Person 2 | Validated · network only | p. 19 |
| P4-01 | Verify source translation placement | Manual WAN rules on FW1, outbound NAT off on FW2 | Configured | [FW1](../report/src/figures/nat.png) · [FW2](../report/src/figures/off.png) |
| P4-02 | Reject HR traffic to the DB gateway | Client rejection and matching HR ingress log | Validated | [Client](../report/src/figures/deny.png) · [Core](../report/src/figures/logs.png) |
| P4-03 | Keep PC1 connected with em1 selected | No replies from FW1, Gi1/1 shut | Tested — failed | [PC1](../report/src/figures/bad.png) · [Port](../report/src/figures/shut.png) |
| P4-04 | Repeat after port restoration | Secondary MAC path, ICMP and TCP 443 succeeded | Validated · joint | [Diagnosis](../docs/architecture.md) · [Retest](../report/src/figures/test.png) |
| P5-01 | Verify AD replication summary | Zero failed operations on displayed rows | Validated · joint | [DC1](../report/src/figures/repl.png) |
| P5-02 | Verify DC1 time source | FW1 selected, stratum 3 | Validated | [W32Time](../report/src/figures/ntp.png) |
| P5-03 | Verify separate HR and Finance DHCP leases | PC1 and PC2 received .100 in their respective subnets | Validated | [Leases](../report/src/figures/lease.png) |
| P5-04 | Reject direct public DNS and restore internal lookup | Direct path failed, domain DNS restored resolution | Validated | [Denied](../report/src/figures/dns.png) · [Restored](../report/src/figures/ok.png) |
| P5-05 | Confirm user policy and restriction | Applied HR policy and restricted Finance control panel | Validated | [HR](../report/src/figures/gpo.png) · [Finance](../report/src/figures/block.png) |
| P5-06 | Read own file and deny cross-department access | Both identities received explicit denials on the other folder | Validated · local NTFS | [HR](../report/src/figures/refus-rh.png) · [Finance](../report/src/figures/refus-fin.png) |
| P5-07 | Inspect local Security events | 15 successes in the selected sample | Validated · local only | [Sample](../report/src/figures/events.png) |
| R-01 | Correlate a WAF request with WebAPP and a DB transaction | No complete transaction recorded | Open | p. 35 |
| R-02 | Recover DC1 from an independent copy | Configuration exports recorded, restore exercise outside this review | Outside scope | [Inventory](../report/src/figures/export.png) |
| R-03 | Follow an event through SOC triage | No correlated collector and console evidence | Open | p. 34 |

The selected evidence documents historical lab runs. No tests were replayed on live equipment while preparing the repository.

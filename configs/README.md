# Configuration evidence

These are partial transcriptions of the running lab, with prompts and unrelated output removed. Do not load them as a device baseline. The final full device rule sets, credentials, firewall exports and machine images are intentionally excluded.

| File | Provenance | Verification and limits |
|---|---|---|
| [CORE-A interfaces](core-a-svi.ios) | O5 p. 30, two running interface views | Checked both SVI addresses, ingress ACL names, helper, HSRPv2 group, priority and preemption delay against the screenshot. Requires the referenced ACLs. |
| [CORE-A static routes](core-a-routes.ios) | O4 p. 43, filtered running configuration | Extracted five route lines. Checked next hop against the transit plan. |
| [Logon sample](LogonSample.ps1) | O5 p. 50, Windows Security log query | Transcribed and compared to the console. The [recorded output](../report/src/figures/events.png) is from the original lab. No fresh Windows execution is claimed. |

The query requires permission to read the local Security log. It filters the most recent 300 matching events to four synthetic test accounts, then displays up to 15 rows. A 4624 entry records successful logon activity. File access needs separate evidence. Do not commit raw logs or substitute real identities into the published copy.

## Historical ACL evidence

[HR](hr-s04.txt) and [Finance](finance-s04.txt) preserve the 63 entries per list recorded on CORE-A at S04, with wrapped lines joined and hit counters removed. Corresponding entries agree after substitution of the department subnet. **Do not deploy these snapshots as final policy.** Both still allow public DNS at 3000 and 3100. Procedure 5.14 covers the later restriction. The tested S06 behavior does not establish a full final running configuration.

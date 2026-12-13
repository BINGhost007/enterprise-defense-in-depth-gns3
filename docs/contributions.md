# Individual contributions

**Yahya DKIOUAK — Person 1.** This repository documents my individual work within a collaborative academic project. The overall topology and joint results are not solely my work.

| Phase | My contribution | Shared work / Person 2 |
|---|---|---|
| 0 | Remote GNS3 client, shared project and service-node preparation | Person 2 hosted the VM; joint topology setup |
| 1 | VTP, VLANs, trunks, PVST+ and LACP on both cores | Access switching and joint member-link tests |
| 2 | CORE-A SVIs, HSRPv2 and gateway testing | CORE-B routing and complementary HSRP states |
| 3 | Identity and APP interfaces, FW2 failover LAGG, CORE-A routes, HR/Finance return routes | SOC/DB interfaces, CORE-B routes and shared connectivity checks |
| 4 | FW1 WAN/DMZ, FW2 transit, assigned return routes and source NAT, HR/Finance ACLs on both cores | FW1 transit/deception, DEV/IT controls, joint backup-path diagnosis and retest |
| 5 | DC1 forest, AD DS/DNS, DHCP service and HR/Finance scopes, relays/ACLs, HR/Finance user GPOs, workstation baseline and NTFS tests | DC2, NTP service, client domain join, audit GPOs and DEV/IT work; joint replication and workstation checks |

See [phase notes](phases.md), [test matrix](../validation/README.md) and the [individual French report](../report/M352-M354-PROJECT.pdf) for evidence and limitations. Additional team member names and publication approval are to be confirmed. WAF/database transactions, centralized SOC handling, full core failure and restore tests remain open.

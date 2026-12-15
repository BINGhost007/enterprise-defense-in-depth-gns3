# IP addressing

All addresses below belong to the simulated network. Host administration, WAN leases and remote access details are excluded.

| Segment | CIDR | Gateway or endpoint |
|---|---|---|
| HR 20 | 10.10.20.0/24 | 10.10.20.1 · PC1 10.10.20.100 |
| Finance 30 | 10.10.30.0/24 | 10.10.30.1 · PC2 10.10.30.100 |
| Development 40 | 10.10.40.0/24 | 10.10.40.1 |
| IT 50 | 10.10.50.0/24 | 10.10.50.1 · CLIENT1 10.10.50.100 |
| Application 10 | 10.10.10.0/24 | FW2 em5.10 · 10.10.10.1 |
| Identity 70 | 10.10.70.0/24 | FW2 em3 · 10.10.70.1 |
| Database 80 | 10.10.80.0/24 | FW2 em5.80 · 10.10.80.1 |
| SOC 90 | 10.10.90.0/24 | FW2 em4 · 10.10.90.1 |
| DMZ 100 | 10.10.100.0/24 | FW1 em1 · 10.10.100.1 · WAF target 10.10.100.10 |
| Deception 110 | 10.10.110.0/24 | FW1 em2 · 10.10.110.1 |
| Administration 60 | Demonstration only | PAW placeholders, enforcement unverified |
| Infrastructure 99 | Original design | No active subnet inferred |
| Transit 190 | 10.10.0.8/29 | FW2 .9 · CORE-A .10 · CORE-B .11 · VIP .12 |
| Firewall transit | 10.10.0.0/30 | FW1 em0 .1 · FW2 em2 .2 |

Department SVIs use .2 on CORE-A and .3 on CORE-B. HR and Finance lease .100 through .199. PC1 and PC2 used static .250 addresses during the earlier routing tests. The domain suffix is payatlas.test. DC1 (10.10.70.10) provides DHCP. DNS clients receive DC1 and DC2 (10.10.70.11).

The final FW1 route view places WAN on em3, DMZ on em1 and deception on em2. This supersedes an earlier interface table. Administration VLAN 60 was a demonstration segment. Its end-to-end enforcement is outside the verified plan.

[Routing evidence](../configs/core-a-routes.ios) · [Expanded English report, pp. 11–12](../report/M352-M354-EN-Color.pdf)

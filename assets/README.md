# Architecture diagrams

The diagrams retain the logical network design while adding an independent responsibility overlay.

| Diagram | Color | Monochrome |
|---|---|---|
| Logical architecture and contribution map | [architecture.svg](architecture.svg) | [architecture-bw.svg](architecture-bw.svg) |
| FW2 secondary-path validation | [failover.svg](failover.svg) | [failover-bw.svg](failover-bw.svg) |

## Legend

- **P1** — Person 1 contribution.
- **P2** — Person 2 contribution.
- **JOINT** — shared implementation or validation.
- **OUTSIDE** — planned or demonstration-only work outside Person 1's assigned scope.

Project status is a separate dimension: **Validated**, **Partial validation**, **Planned**, and **Service pending**. A status label does not assign the associated unfinished service to Person 1.

The original diagrams are preserved in [`originals/`](originals/) for comparison. The left label identifies the owner. The right label qualifies the observed state. Dashes identify the backup member, dots indicate planned connections and the double line marks Po1. Edit text and paths in each SVG, then [rebuild the reports](../report/README.md).

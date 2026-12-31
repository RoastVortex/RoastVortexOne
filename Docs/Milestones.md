# RoastVortex One — Project Milestones & Field Timeline

Hardware design, release and field-use milestones for **RoastVortex One**.

Design dates and commit references are taken from the main **RoastVortex** git
history (`apps/one`); field dates are from the build and roasting
log.

---

## 1. Design & Release (`RoastVortex` Git History)

| Date           | Milestone                                                                                                            | Git Reference                                                    |
| :------------- | :------------------------------------------------------------------------------------------------------------------- | :--------------------------------------------------------------- |
| **2026-10-29** | First RoastVortex One PCB iteration, second iteration, wiring guides, PCBWay prep and final BOM, requirements engineering | `4c7b3d0`, `83690eb`, `7b12321`, `a5347a6`, `7be9603`, `740ff98` |
| **2026-10-30** | Silkscreen and mechanical/impeller adjustments                                                                       | `a6b4b92`                                                        |
| **2026-11-01** | Power-stage budget documented (`POWER_BUDGET.md`)                                                                    | `5318743`                                                        |
| **2026-11-04** | PCB layout iteration updates                                                                                         | `5929d6a`, `e9a9898`, `00c9211`                                  |
| **2026-11-05** | **PCB 1.0 finalized**, release board ready, files complete for JLCPCB                                                | `58c858b`, `8e4c2c6`, `5eca83e`, `991e3c5`                       |
| **2026-11-06** | JLCPCB final changes and PCB tooling updates                                                                         | `bc04d38`, `d2d0e04`, `40bb8f6`, `fac3f9f`                       |
| **2026-11-08** | Follow-up hardware/doc improvements from review                                                                      | `f21a97a`                                                        |
| **2026-11-09** | Board bring-up/initialization procedure and documentation improvements                                               | `c65280d`, `02f89a4`                                             |

---

## 2. Build & Field Milestones

| Date           | Milestone                         | Notes                                          |
| :------------- | :-------------------------------- | :--------------------------------------------- |
| **2026-11-05** | **Board order placed**            | Same day as final PCB 1.0 release              |
| **2026-11-20** | **Boards arrived**                | ~15 days after ordering                        |
| **2026-12-06** | **First roast on RoastVortex One**     | Initial hardware bring-up roast                |
| **2026-12-07** | **First successful roast**        | Full roast completed successfully              |
| **2026-12-22** | **Over a dozen roasts completed** | Board has been holding up well in repeated use |

---

## 3. Current Status (as of 2026-12-22)

- `v1.0` hardware is manufactured, assembled and in regular service.
- Over a dozen roasts have been completed on the board with no reported
  hardware failures.
- This standalone hardware documentation project was created alongside the main
  RoastVortex project on **2026-12-22**.

See [`Revision-History-and-Known-Issues.md`](./Revision-History-and-Known-Issues.md)
for `v1.0` known issues and `v1.1+` improvement ideas.

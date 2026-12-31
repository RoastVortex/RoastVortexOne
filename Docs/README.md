# RoastVortex One — Documentation Index

Hardware documentation, pinouts, ordering guides, safety notes, verification
and enclosure instructions for the **RoastVortex One** all-in-one `24 V` SMD
ESP32-S3 coffee roaster controller PCB (KiCad 10 open hardware).

| Document                                                                         | Audience                     | Contents                                                                                                                   |
| :------------------------------------------------------------------------------- | :--------------------------- | :------------------------------------------------------------------------------------------------------------------------- |
| [`Hardware-Manual.md`](./Hardware-Manual.md)                                     | Owners & tinkerers           | Overview, specs, board layout, powering, wiring guides, jumpers, test points, mechanical integration, safety, known issues |
| [`Hardware-Manual.pdf`](./RoastVortexOne-Manual.pdf)                                 | Owners & tinkerers           | Printable PDF edition of the hardware manual                                                                               |
| [`Safety.md`](./Safety.md)                                                       | Owners & builders            | Electrical/thermal limits, heater isolation, on-board protection limits, certification & liability                         |
| [`Enclosure.md`](./Enclosure.md)                                                 | Makers / 3D printers         | Printable support-free snap-fit case: dimensions, port access, print settings, bridge/collision verification               |
| [`Pinout.md`](./Pinout.md)                                                       | Owners & firmware developers | Complete connector pinouts, test points, jumpers, LEDs, ESP32-S3 GPIO map, key IC pin assignments, power rails             |
| [`RoastVortexOne-Schematic.pdf`](./RoastVortexOne-Schematic.pdf)                         | Everyone                     | Full electrical schematic (PDF)                                                                                            |
| [`Bring-Up-and-Testing.md`](./Bring-Up-and-Testing.md)                           | Builders & testers           | Staged incoming inspection, USB-only, `24 V` logic, ADS1220, actuators, peripherals, thermal soak, safety and acceptance   |
| [`Power-Budget.md`](./Power-Budget.md)                                           | Designers & builders         | Rail-by-rail power tree, consumer current/power budget and thermal notes                                                   |
| [`Manufacturing.md`](./Manufacturing.md)                                         | Builders / manufacturers     | Manufacturing overview, file inventory, fab/assembly settings and links to full order guides                               |
| [`PCBWay-Order-Guide.md`](./PCBWay-Order-Guide.md)                               | Builders / manufacturers     | Step-by-step PCBWay fabrication and turnkey PCBA order form settings                                                       |
| [`JLCPCB-Order-Guide.md`](./JLCPCB-Order-Guide.md)                               | Builders / manufacturers     | Step-by-step JLCPCB fabrication and Economic PCBA order form settings                                                      |
| [`Loose-Parts.md`](./Loose-Parts.md)                                             | Builders / manufacturers     | Mating JST housings, crimps, speakers, display and off-board peripherals                                                   |
| [`Requirements.md`](./Requirements.md)                                           | Designers & reviewers        | Full engineering requirements specification (electrical, mechanical, DFM, verification)                                    |
| [`Revision-History-and-Known-Issues.md`](./Revision-History-and-Known-Issues.md) | Everyone                     | `v1.0` known issues/errata, accepted DFM baseline and `v1.1+` improvement ideas                                            |
| [`Milestones.md`](./Milestones.md)                                               | Everyone                     | Design/release and field-use timeline with `RoastVortex` git references                                                  |
| [`Verification.md`](./Verification.md)                                           | Designers / reviewers        | Reproducible DRC/DFM gates, board geometry checks and release checksum verification                                        |
| [`../CONTRIBUTING.md`](../CONTRIBUTING.md)                                       | Contributors                 | `v1.0` freeze, tooling/DFM protocol, PR checklist and licensing                                                            |

---

## Source, Manufacturing & Mechanical Files

- [`../Source/`](../Source/) — KiCad 10 project (`RoastVortexOne.kicad_pro`,
  `.kicad_sch`, `.kicad_pcb`), symbol library, 3D models, PCBA overrides and
  DFM baseline.
- [`../Gerbers/`](../Gerbers/) — PCBWay/JLCPCB BOMs, centroid/CPL files, loose
  parts BOM, manufacturing regeneration instructions and release checksums
  ([`../SHA256SUMS`](../SHA256SUMS)).
- [`../CAD/`](../CAD/) — Mechanical dimensions, mounting pattern, connector
  orientations, STEP/DXF export instructions and [`enclosure/`](../CAD/enclosure/)
  snap-fit case CAD/STLs/renders.
- [`../Images/`](../Images/) — Top/bottom/isometric PCB renders, subsystem map,
  wiring diagrams, schematic SVG and enclosure previews (see
  [`../Images/README.md`](../Images/README.md)).

---

## Quick Links

- [Main repository README](../README.md)
- [Contributing](../CONTRIBUTING.md)
- [Third-Party Notices](../THIRD_PARTY_NOTICES.md)
- [License (CERN-OHL-S-2.0)](../LICENSE)

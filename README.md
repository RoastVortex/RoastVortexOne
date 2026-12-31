<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./branding/roastvortex-lockup-on-dark.svg">
    <img src="./branding/roastvortex-lockup-on-light.svg" alt="RoastVortex" width="420">
  </picture>
</p>

# RoastVortex One — ESP32-S3 24 V Coffee Roaster Controller PCB (KiCad 10, Open Hardware)

[![License: CERN-OHL-S-2.0](https://img.shields.io/badge/license-CERN--OHL--S--2.0-blue.svg)](./LICENSE)
[![KiCad 10](https://img.shields.io/badge/KiCad-10-blue.svg)](./Source/RoastVortexOne.kicad_pro)
[![Hardware: v1.0 frozen](https://img.shields.io/badge/hardware-v1.0%20frozen-informational.svg)](./Docs/Revision-History-and-Known-Issues.md)
[![Docs: Hardware Manual](https://img.shields.io/badge/docs-Hardware%20Manual-success.svg)](./Docs/Hardware-Manual.md)

![RoastVortex One ESP32-S3 24 V coffee roaster controller PCB — populated top view](./Images/pcb-top.png)

**RoastVortex One** is a compact, open-hardware **ESP32-S3 coffee roaster controller board**
(`66.0 × 62.0 mm`, `24 VDC`) for hot-air and fluid-bed coffee roasters, including
popcorn-maker conversions. It integrates Wi-Fi/Bluetooth (`ESP32-S3-WROOM-1-N16R8`),
power regulation, dual 24-bit K-type thermocouple measurement (`TI ADS1220IPWR`),
heater SSR drive, brushed/brushless blower control, digital I²S audio,
display/touch connectors, RGB output, USB-C and CAN onto a single rugged,
single-sided SMD PCB.

This repository is the standalone **hardware project**: KiCad 10 source, schematics,
renders, pinouts, manufacturing files (BOM/CPL, Gerbers), bring-up procedures,
safety notes, verification gates and a printable snap-fit enclosure. Firmware,
roast profiles and the web UI are maintained separately in the main RoastVortex
project.

## Quick Links

- [Hardware Manual](./Docs/Hardware-Manual.md) ([PDF](./Docs/RoastVortexOne-Manual.pdf)) — layout, wiring, jumpers, test points, safety
- [Pinout & ESP32-S3 GPIO Reference](./Docs/Pinout.md) — connectors, GPIO map, IC pinouts, power rails
- [Ordering Guides](./Docs/Manufacturing.md) — [PCBWay](./Docs/PCBWay-Order-Guide.md) and [JLCPCB](./Docs/JLCPCB-Order-Guide.md) turnkey PCBA settings
- [Enclosure & Printable Snap-Fit Case](./Docs/Enclosure.md) — OpenSCAD/BOSL2 source, STLs and print settings
- [Safety & Electrical Limits](./Docs/Safety.md) — SELV input, external heater SSR, protection limits
- [Bring-Up & Validation](./Docs/Bring-Up-and-Testing.md) — staged first-power-on and acceptance checklist
- [Verification, DRC & Checksums](./Docs/Verification.md) — reproducible release gates
- [Contributing](./CONTRIBUTING.md) · [Third-Party Notices](./THIRD_PARTY_NOTICES.md) · [License](./LICENSE)

---

## Features

- **ESP32-S3-WROOM-1-N16R8** (`16 MB` flash, `8 MB` octal PSRAM, Wi-Fi + BLE)
  with native USB-C (`J1`) and a protected USB 2.0 interface.
- **`24 VDC` input** (`12–28 VDC` range) with bidirectional `SMBJ28CA` TVS
  clamp, resettable PTC fuses (`F1` logic, `F2` fan branch) and reverse-polarity
  protection.
- **On-board power rails:** `TI LMR51430XDDCR` `3 A` synchronous buck
  (`24 V → 5.08 V`), `AZ1117CH-3.3TRG1` `1 A` LDO (`5 V → 3.3 V`), and a
  filtered `+3V3_A` analog rail for the thermocouple ADC. 100% ceramic MLCCs.
- **Dual K-type thermocouples:** `TI ADS1220IPWR` 24-bit ADC for Beans (`BT`,
  `J3`) and Exhaust (`ET`, `J4`) with ESD protection, RC filters, independent
  bias resistors and cold-junction compensation support.
- **Heater SSR output (`J10`):** `5 V` CMOS-buffered PWM from `GPIO 8`, with
  `D8` status LED. Mains switching is external.
- **Blower control:** on-board `AOD4184A` low-side MOSFET + `SS34` flyback for
  a brushed `24 V` blower (`J11` Pins 3–4), plus a `5 V` buffered ESC PWM and
  `3.3 V` tach input header (`J16`) for brushless ESCs.
- **Audio:** `NS4168` `2.5 W` digital I²S Class-D amplifier and `JST-PH`
  speaker header (`LS1`).
- **UI & expansion:** `80 MHz` SPI display header (`J13`), capacitive
  touch/I²C header (`J15`), `5 V` addressable RGB header (`J14`), auxiliary
  `3.3 V` I²C (`J12`), and `1 Mbps` CAN bus (`J17`, `SN65HVD230DR`) with
  switchable `120 Ω` termination (`JP2`).
- **Diagnostics:** six bare SMD test points (`TP1`–`TP6`), four status LEDs
  (`D6`–`D9`), `RST`/`BOOT` buttons (`SW1`/`SW2`).
- **Printable enclosure:** optional support-free two-piece snap-fit travel/bench
  case in OpenSCAD + BOSL2 (`CAD/enclosure/`, [docs](./Docs/Enclosure.md)).

---

## Board Specifications at a Glance

| Parameter      | Value                                                                              |
| :------------- | :--------------------------------------------------------------------------------- |
| **Revision**   | `v1.0`                                                                             |
| **PCB**        | `66.0 × 62.0 mm`, `2` layers, `1.6 mm` FR-4, `1 oz` Cu, `R = 2.0 mm` corners       |
| **Assembly**   | Single-sided top; `97` populated parts (`86` SMD + `11` THT)                       |
| **Mounting**   | `4×` `Ø3.2 mm` NPTH `M3`, `59.0 × 55.0 mm` centers (`3.5 mm` inset)                |
| **Input**      | `24 VDC` nominal (`12–28 VDC`), `Mean Well LRS-75-24` recommended                  |
| **Rails**      | `+5 V` (`3 A` buck), `+3.3 V` (`1 A` LDO), filtered `+3.3 V` analog                |
| **Sensors**    | `2×` K-type differential thermocouple (`J3` BT, `J4` ET)                           |
| **Outputs**    | Heater SSR (`J10`), brushed fan (`J11`), ESC PWM/tach (`J16`), I²S speaker (`LS1`) |
| **Interfaces** | USB-C, SPI display, touch/I²C, RGB, aux I²C, CAN                                   |
| **Firmware**   | Maintained separately in the main RoastVortex project                            |

---

## Documentation

| Document                                                                           | Description                                                                                           |
| :--------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------- |
| [Hardware Manual](./Docs/Hardware-Manual.md) / [PDF](./Docs/RoastVortexOne-Manual.pdf) | Owner & tinkerer manual: layout, wiring, jumpers, test points, safety, mechanical integration         |
| [Safety & Electrical Limits](./Docs/Safety.md)                                     | Supply limits, heater switching, on-board protection limits, thermal notes, certification & liability |
| [Enclosure & Snap-Fit Case](./Docs/Enclosure.md)                                   | Printable `100%` support-free case: dimensions, port access, print settings, verification             |
| [Pinout Reference](./Docs/Pinout.md)                                               | Complete connector pinouts, GPIO map, IC pinouts, test points, jumpers, LEDs                          |
| [Schematic PDF](./Docs/RoastVortexOne-Schematic.pdf)                                   | Full electrical schematic                                                                             |
| [Bring-Up & Testing](./Docs/Bring-Up-and-Testing.md)                               | Staged hardware bring-up and acceptance checklist                                                     |
| [Power Budget](./Docs/Power-Budget.md)                                             | Rail-by-rail current/power and thermal budget                                                         |
| [Manufacturing Guide](./Docs/Manufacturing.md)                                     | Fab/assembly overview and file inventory                                                              |
| [PCBWay Order Guide](./Docs/PCBWay-Order-Guide.md)                                 | Step-by-step PCBWay fabrication & turnkey PCBA settings                                               |
| [JLCPCB Order Guide](./Docs/JLCPCB-Order-Guide.md)                                 | Step-by-step JLCPCB fabrication & Economic PCBA settings                                              |
| [Loose Parts](./Docs/Loose-Parts.md)                                               | Mating housings, crimps, speakers, display and peripherals                                            |
| [Requirements](./Docs/Requirements.md)                                             | Engineering requirements specification                                                                |
| [Revision History & Known Issues](./Docs/Revision-History-and-Known-Issues.md)     | `v1.0` errata/known issues and `v1.1+` improvement ideas                                              |
| [Project Milestones](./Docs/Milestones.md)                                         | Design, release and field-use timeline with git references                                            |
| [Verification](./Docs/Verification.md)                                             | Reproducible DRC, DFM baseline and release checksum gates                                             |
| [Contributing](./CONTRIBUTING.md)                                                  | `v1.0` freeze, PR checklist, fabrication sign-off and licensing                                       |

---

## Project Milestones

- **2026-10-29:** First RoastVortex One PCB iteration and requirements engineering
- **2026-11-05:** PCB 1.0 finalized and board order placed
- **2026-11-20:** Boards arrived
- **2026-12-06:** First roast on RoastVortex One
- **2026-12-07:** First successful roast
- **2026-12-22:** Over a dozen roasts completed — board holding up well

Full timeline with git commit references: [`Docs/Milestones.md`](./Docs/Milestones.md).

---

## Repository Layout

```text
.
├── Source/      # KiCad 10 project, symbol library, 3D models, PCBA/DFM configs
├── Gerbers/     # BOMs, POS/CPL, loose-parts BOM, Gerber export instructions
├── Docs/        # Hardware manual, pinouts, order guides, PDFs, requirements
├── Images/      # PCB renders, subsystem map, wiring diagrams, schematic SVG
├── CAD/         # Mechanical dimensions, enclosure CAD (`enclosure/`) and STEP/DXF exports
└── scripts/     # Manufacturing export and centroid/CPL generation scripts
```

---

## Ordering, Fabrication & Making Your Own

1. Review the [Manufacturing Guide](./Docs/Manufacturing.md) and the order
   guide for your fabricator ([PCBWay](./Docs/PCBWay-Order-Guide.md) or
   [JLCPCB](./Docs/JLCPCB-Order-Guide.md)).
2. Open [`Source/RoastVortexOne.kicad_pro`](./Source/RoastVortexOne.kicad_pro) in
   **KiCad 10** or run `./scripts/export-manufacturing.sh` to regenerate the
   Gerber/drill archive, PDFs and STEP/DXF.
3. Order the bare board and top-side assembly using the BOM/CPL files in
   [`Gerbers/`](./Gerbers/).
4. Order loose mating connectors/speaker/display from
   [`Docs/Loose-Parts.md`](./Docs/Loose-Parts.md).
5. Bring up the board following
   [`Docs/Bring-Up-and-Testing.md`](./Docs/Bring-Up-and-Testing.md).
6. Optionally print the snap-fit enclosure from [`CAD/enclosure/`](./CAD/enclosure/)
   (see [`Docs/Enclosure.md`](./Docs/Enclosure.md)).

---

## Firmware

Firmware, roast-control logic, profiles and the web UI are **not** part of this
repository; they are maintained in the main RoastVortex project. The pin map
in [`Docs/Pinout.md`](./Docs/Pinout.md) is the authoritative hardware reference
for firmware configuration.

---

## FAQ

### What does the RoastVortex One board control?

It reads two K-type thermocouples (beans `BT` and exhaust `ET`), drives an
external heater SSR, controls either a brushed `24 V` blower via an on-board
low-side MOSFET or a brushless ESC via `5 V` PWM/tach, and provides I²S audio,
SPI display/touch, SK6812 RGB, auxiliary I²C and CAN.

### Does RoastVortex One switch a 110–240 VAC heater directly?

No. The PCB is `24 VDC` SELV/PELV only. `J10` outputs a `5 V` logic-level SSR
drive for an external, fused, earth-bonded SSR or contactor. See
[Safety & Electrical Limits](./Docs/Safety.md).

### Can it drive both brushed DC and brushless blower motors?

Yes. `J11` pins 3–4 provide the low-side MOSFET and flyback path for a brushed
`24 V` blower (`F2` PTC protected); `J16` provides `5 V` ESC PWM, `3.3 V`
tachometer input and optional ESC supply via `JP1`.

### Which temperature sensors are supported?

Two K-type thermocouples via the on-board `TI ADS1220IPWR` 24-bit ADC (beans
`J3`/`BT` and exhaust `J4`/`ET`), with cold-junction compensation, bias network,
RC filtering, ESD protection and open/short fault detection.

### Can I order an assembled RoastVortex One board?

Yes. The repository includes complete [PCBWay](./Docs/PCBWay-Order-Guide.md)
turnkey and [JLCPCB](./Docs/JLCPCB-Order-Guide.md) Economic/Standard PCBA order
guides plus BOM, CPL/POS and Gerber files in [`Gerbers/`](./Gerbers/). No vendor
or author affiliation is implied.

### Is RoastVortex One compatible with RoastVortex / RoastVortex Studio?

The hardware pinout is the authoritative reference for the separate
RoastVortex firmware. The pin map is in [`Docs/Pinout.md`](./Docs/Pinout.md)
and the RoastVortex Core firmware target lives in the main RoastVortex project.

### Is there a printable enclosure?

Yes — a 100% support-free, two-piece snap-fit travel/bench case is in
[`CAD/enclosure/`](./CAD/enclosure/) with STLs, OpenSCAD source, `f3d` renders,
bridge audit and 3D PCB collision check. See
[`Docs/Enclosure.md`](./Docs/Enclosure.md).

### Can I sell boards or kits based on this design?

Yes — RoastVortex One is licensed under
[`CERN-OHL-S-2.0`](./LICENSE), which permits commercial manufacture and sale
subject to its strongly reciprocal Complete Source and notice obligations. See
[`LICENSE`](./LICENSE) and [`CONTRIBUTING.md`](./CONTRIBUTING.md).

---

## Credits

RoastVortex One builds on the original **[Yaeger](https://github.com/tadelv/yaeger)** project and its community. Thank you to everyone involved:

- **[@tadelv](https://github.com/tadelv)** — original Yaeger project, firmware and hardware concept
- **[@matthew73210](https://github.com/matthew73210)** — build/flashing tooling and web UI/profiler contributions
- **[@dlisec](https://github.com/dlisec)** — original KiCad PCB designs, schematic and BOM

---

## License

This hardware design (schematics, PCB layout, fabrication data, documentation,
enclosure CAD and repository scripts) is licensed under the
[CERN Open Hardware Licence Version 2 — Strongly Reciprocal](https://ohwr.org/cern_ohl_s_v2.txt)
(`CERN-OHL-S-2.0`). See [`LICENSE`](./LICENSE), [`CONTRIBUTING.md`](./CONTRIBUTING.md)
and [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md).

---

## Safety, Known Issues & Notes

- This project does not come with any warranty. If you build or use a board
  manufactured from these files, you do so at your own risk.
- The heater SSR switches mains voltage externally. Follow local electrical
  safety regulations and use an isolated, fused, RCD/GFCI-protected setup.
- Read [`Docs/Safety.md`](./Docs/Safety.md) before powering or wiring the
  board.
- `v1.0` known issues (including the `SN65HVD230DR` CAN fault-tolerance
  limitation) are documented in
  [`Docs/Revision-History-and-Known-Issues.md`](./Docs/Revision-History-and-Known-Issues.md).

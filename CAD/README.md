# CAD / Mechanical Reference

This folder documents the mechanical envelope of **RoastVortex One**. A STEP
model and board-outline DXF can be generated from the KiCad source with
[`../scripts/export-manufacturing.sh`](../scripts/export-manufacturing.sh)
(requires KiCad 10).

## Board Envelope

| Parameter          | Value                                                                                          |
| :----------------- | :--------------------------------------------------------------------------------------------- |
| Board size         | `66.0 × 62.0 mm` (`40.92 cm²`)                                                                 |
| Board thickness    | `1.6 mm`                                                                                       |
| Corner radius      | `R = 2.0 mm` on `Edge.Cuts`                                                                    |
| Mounting holes     | `4×` `Ø3.2 mm` non-plated (`M3`), `3.5 mm` inset from edges                                    |
| Mounting pattern   | `59.0 × 55.0 mm` centers (`H1`–`H4`)                                                           |
| Screw-head keepout | `Ø6.4 mm` (`r = 3.25 mm`) around each mounting hole                                            |
| Top-side fiducials | `FID1` `(206.7, 79.35)`, `FID2` `(163.3, 34.8)`, `FID3` `(155.5, 78.5)` mm (board coordinates) |

### Mounting Hole Coordinates (KiCad board coordinates, mm)

| Ref  |       X |      Y | Location     |
| :--- | ------: | -----: | :----------- |
| `H1` | `157.5` | `28.5` | Top-left     |
| `H2` | `216.5` | `28.5` | Top-right    |
| `H3` | `157.5` | `83.5` | Bottom-left  |
| `H4` | `216.5` | `83.5` | Bottom-right |

## Connector Edge Orientation (Top View)

| Edge       | Connectors / Features                                    | Mating / Opening Direction                                           |
| :--------- | :------------------------------------------------------- | :------------------------------------------------------------------- |
| **Top**    | `J1` USB-C, `U1` antenna, `J14` SK6812 RGB               | `J1` mouth **up**; `J14` faces **up**; keep antenna area clear       |
| **Left**   | `LS1` speaker, `J12` I2C AUX, `J3` BT, `J4` ET           | All face **left**; `J3` above `J4`                                   |
| **Bottom** | `J10` SSR, `J16` ESC/TACH, `J11` 24V & FAN               | All face **down**; left → right: `J10`, `J16`, `J11`                 |
| **Right**  | `J15` Touch/I2C, `J17` CAN (vertical), `J13` SPI Display | `J15`/`J13` face **right**; `J17` is vertical top-entry between them |

## Clearances

- **RF antenna:** Keep the top-edge area around and under `U1`'s PCB antenna
  free of metal, copper and enclosure shielding.
- **Speaker magnet:** Keep the speaker `≥ 10–15 mm` from `L1` (buck inductor)
  and `U3`/thermocouple traces.
- **Power input / heater:** The board itself carries only `24 VDC`; the mains
  heater circuit is external and must be isolated, fused and grounded per
  local electrical codes.

## Enclosure (3D-Printable Snap-Fit Case)

The optional protective travel/bench case lives in [`enclosure/`](./enclosure/)
(`roastvortex_one_case.scad`, printable STLs, `make.sh`, `bridge_audit.py` and the
standalone `cad_collision_check.py`). It is modelled in OpenSCAD + BOSL2 in the
same KiCad 3D board coordinate frame; see [`../Docs/Enclosure.md`](../Docs/Enclosure.md)
for dimensions, port openings, print settings and verification.

```bash
# Requires OpenSCAD + BOSL2 (OPENSCADPATH), KiCad 10 kicad-cli, f3d, node and python3
./CAD/enclosure/make.sh
# regenerates CAD/enclosure/*.stl and Images/case-*.png, and runs bridge + 3D collision audits
```

## Generating STEP / DXF

```bash
./scripts/export-manufacturing.sh
# creates:
#   CAD/RoastVortexOne.step
#   CAD/RoastVortexOne-outline.dxf
```

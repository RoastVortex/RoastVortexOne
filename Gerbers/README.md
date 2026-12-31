# Gerbers & Manufacturing Files

This folder holds the pre-generated manufacturing data for **RoastVortex One**
and instructions for regenerating the Gerber/drill archive from the KiCad 10
source in [`../Source/`](../Source/).

## Included Files

| File                             | Description                                                                             |
| :------------------------------- | :-------------------------------------------------------------------------------------- |
| `RoastVortexOne-pcbway-bom.csv`      | Grouped 54-line PCBWay BOM (51 populated + 2 loose + 1 DNP line) with LCSC part numbers |
| `RoastVortexOne-jlcpcb-bom.csv`      | 51-line JLCPCB BOM (`Comment`, `Designator`, `Footprint`, `LCSC Part #`)                |
| `RoastVortexOne-pos.csv`             | SMD-only top-side centroid (`Ref,Val,Package,PosX,PosY,Rot,Side`, mm)                   |
| `RoastVortexOne-pos-all.csv`         | All 97 populated parts (SMD + THT) top-side centroid                                    |
| `RoastVortexOne-jlcpcb-cpl.csv`      | JLCPCB 7-column CPL with board-specific `mid_x`/`mid_y`/`rotation` overrides            |
| `RoastVortexOne-loose-parts-bom.csv` | Loose mating JST housings, crimps, speakers, spare terminals                            |
| `RoastVortexOne-gerbers.zip`         | Generated Gerber + Excellon drill archive (see below)                                   |
| `RoastVortexOne-drl.rpt`             | Generated drill report                                                                  |

> **Gerber archive:** `RoastVortexOne-gerbers.zip` is generated directly from
> `Source/RoastVortexOne.kicad_pcb` by [`../scripts/export-manufacturing.sh`](../scripts/export-manufacturing.sh)
> using KiCad 10 (`kicad-cli`). If the archive is not present in your checkout,
> run that script (or export Gerbers from the KiCad GUI) to create it before
> ordering.

## Regenerating

```bash
# From repository root (requires KiCad 10 kicad-cli):
./scripts/export-manufacturing.sh

# Regenerate only the centroid / CPL / loose-parts CSVs (no KiCad required):
python3 scripts/export-pos.py
```

The Gerber script exports the 9 layers required by PCBWay/JLCPCB
(`F.Cu`, `B.Cu`, `F.Paste`, `B.Paste`, `F.SilkS`, `B.SilkS`, `F.Mask`, `B.Mask`,
`Edge.Cuts`), separate `PTH` and `NPTH` Excellon drill files, and packages them
into `RoastVortexOne-gerbers.zip`.

## Release Checksums

The release artifacts across `Gerbers/`, `Docs/` PDFs and `CAD/` STEP/DXF are
listed in [`../SHA256SUMS`](../SHA256SUMS). Verify them from the repository root:

```bash
shasum -a 256 -c SHA256SUMS
```

## Fabrication & Assembly

See [`../Docs/Manufacturing.md`](../Docs/Manufacturing.md) for the recommended
fabrication settings and links to the complete
[PCBWay](../Docs/PCBWay-Order-Guide.md) and
[JLCPCB](../Docs/JLCPCB-Order-Guide.md) order guides, and
[`Docs/Verification.md`](../Docs/Verification.md) for DRC/DFM and checksum gates.

## Notes

- All populated components are on the **top** side (`86` SMD + `11` THT =
  `97` parts). `JP1`, `JP2`, `TP1`–`TP6`, `FID1`–`FID3`, `H1`–`H4` are PCB
  features and must **not** be populated.
- `JP1` and `JP2` are open solder jumpers by default.
- The bottom silkscreen contains both `WWYY-XXXXXX` (PCBWay) and
  `JLCJLCJLCJLC` (JLCPCB) serial placeholders.
- Verify component rotations in the fabricator's DFM preview against
  [`../Images/pcb-top.png`](../Images/pcb-top.png) before placing the order.

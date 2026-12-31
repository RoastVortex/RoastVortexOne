# Source — KiCad 10 Project

Open [`RoastVortexOne.kicad_pro`](./RoastVortexOne.kicad_pro) in **KiCad 10** to inspect
or modify the board.

## Files

| File | Purpose |
| :--- | :--- |
| `RoastVortexOne.kicad_pro` | KiCad project settings |
| `RoastVortexOne.kicad_sch` | Schematic (KiCad 8+ format, opens in KiCad 10) |
| `RoastVortexOne.kicad_pcb` | 2-layer PCB layout (`66.0 × 62.0 mm`) |
| `RoastVortexOne.kicad_prl` | Local project settings |
| `bean.kicad_sym` | Project symbol library |
| `3dmodels/` | Custom 3D models referenced by footprints |
| `RoastVortexOne.pcba.json` | Board-specific PCBA overrides: excluded refs, JLCPCB rotation offsets, `mid_x`/`mid_y`/rotation overrides, loose-parts BOM |
| `RoastVortexOne.dfm.json` | Accepted DFM waiver baseline (`58` findings) for `v1.0` |

## Verify & Export

```bash
# DRC + schematic parity (from this folder, with KiCad 10 kicad-cli):
kicad-cli pcb drc --schematic-parity --severity-error --exit-code-violations \
  RoastVortexOne.kicad_pcb

# From repository root: regenerate Gerbers, drill, PDFs, STEP/DXF and CSVs:
./scripts/export-manufacturing.sh

# Regenerate only centroid/CPL/loose-parts CSVs:
python3 scripts/export-pos.py
```

## Notes

- `U1` footprint is `RF_Module:ESP32-S3-WROOM-1`; the antenna area on the top
  edge must remain free of copper, traces, vias and components.
- Do not alter `Source/RoastVortexOne.kicad_pcb` or `RoastVortexOne.kicad_sch` for
  production `v1.0` boards without generating a new revision; `v1.1` ideas are
  recorded in [`../Docs/Revision-History-and-Known-Issues.md`](../Docs/Revision-History-and-Known-Issues.md).
- The firmware for this board is maintained separately in the main RoastVortex
  project; see [`../Docs/Pinout.md`](../Docs/Pinout.md) for the hardware pin
  map.

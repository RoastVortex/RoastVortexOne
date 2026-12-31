# Contributing — `RoastVortex One`

Thanks for helping! This board is community open hardware released under the
**CERN Open Hardware Licence Version 2 — Strongly Reciprocal**
(`CERN-OHL-S-2.0`, see [`LICENSE`](./LICENSE)). Please read the constraints
below before opening a pull request.

## 1. `v1.0` is frozen

`RoastVortex One` (`Source/RoastVortexOne.kicad_pcb`,
`Source/RoastVortexOne.kicad_sch`) is in physical production. **Do not change those
files, regenerate their renders/STLs, or re-export fabrication data in a pull
request.** Propose hardware changes for `v1.1+` in
[`Docs/Revision-History-and-Known-Issues.md`](./Docs/Revision-History-and-Known-Issues.md)
instead, ideally with a measurement, a failure mode or a cost/benefit note.

## 2. Tooling and DFM protocol

- Use **KiCad 10** and the scripts in this repository:
  - [`scripts/export-manufacturing.sh`](./scripts/export-manufacturing.sh) —
    Gerbers/drill, PDFs, STEP/DXF and centroid/CPL/loose-parts CSVs.
  - [`scripts/export-pos.py`](./scripts/export-pos.py) — position/CPL CSVs only.
  - [`CAD/enclosure/make.sh`](./CAD/enclosure/make.sh) — enclosure STLs, bridge
    audit, 3D collision audit and `f3d` renders.
- Companion KiCad auditing/DFM tools are maintained in the main
  **RoastVortex** project (`apps/tools`: `pcb_audit.py`, `pcb_dfm_signoff.py`,
  `pcb_silkscreen.py`, `pcb_render.py`, `pcb_export_pcba.py`,
  `cad_collision_check.py`).
- Keep the board at `0` non-thermal SMD vias-in-pad, thermal via arrays under
  power/RF pads, fiducials `FID1`–`FID3`, boxed `B.SilkS` pinout tables and the
  `WWYY-XXXXXX` / `JLCJLCJLCJLC` serials.
- If you ever open the board for write, call `z.UnFill()` before via/track
  edits, re-fill before saving, and materialize `list(board.GetTracks())` /
  `list(board.GetDrawings())` before `board.Remove()`.
- Scripts must resolve `kicad-cli` from `KICAD_CLI`, then `PATH`, then the macOS
  bundle; no hardcoded personal paths.

## 3. Pull-request checklist

- [ ] The change is documentation/tooling or targets `v1.1` in
      [`Docs/Revision-History-and-Known-Issues.md`](./Docs/Revision-History-and-Known-Issues.md);
      `Source/RoastVortexOne.kicad_pcb`/`.kicad_sch` are untouched.
- [ ] Documentation links resolve and Markdown renders cleanly.
- [ ] If the board changed (`v1.1` branch only):
      `kicad-cli pcb drc --schematic-parity --severity-error --exit-code-violations Source/RoastVortexOne.kicad_pcb -o /tmp/RoastVortexOne-drc.rpt`
      reports `0` violations / `0` unconnected / `0` parity issues, and the DFM
      baseline in `Source/RoastVortexOne.dfm.json` is reviewed (no silent waiver
      additions).
- [ ] If a release export is approved, regenerate the reviewed `Gerbers/`,
      `Docs/` and `CAD/` outputs via `./scripts/export-manufacturing.sh` and
      refresh `SHA256SUMS`.
- [ ] Hardware validation steps are documented in
      [`Docs/Bring-Up-and-Testing.md`](./Docs/Bring-Up-and-Testing.md) when
      relevant.

## 4. Fabrication and ordering

- **No fabrication or ordering without human sign-off.** Pull requests never
  trigger exports, orders or board changes.
- Do not commit `Gerbers/gerbers/`, `*.kicad_prl`, `.history/`, `.DS_Store` or
  local editor state.
- Report suspected fabrication-blocking or safety defects privately first if
  they could cause a safety issue (see [`Docs/Safety.md`](./Docs/Safety.md)).

## 5. Licensing of contributions

By contributing you agree that hardware documentation, fabrication data and
enclosure CAD are provided under **CERN-OHL-S-2.0** (see
[`LICENSE`](./LICENSE)), and that third-party material keeps its own license
(see [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md)). Do not add vendor
3D models or library files whose redistribution terms you cannot state.

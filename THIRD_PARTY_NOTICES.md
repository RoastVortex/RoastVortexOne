# Third-Party Notices — `RoastVortex One`

The hardware design files in this repository (schematics, PCB layout,
fabrication data, documentation, enclosure CAD and repository scripts) are
released under the **CERN Open Hardware Licence Version 2 — Strongly
Reciprocal** (`CERN-OHL-S-2.0`); see [`LICENSE`](./LICENSE). The notices below
cover third-party material that is **not** authored by this project. This
repository does not contain firmware or application code.

## KiCad symbol and footprint libraries

- **Source:** the standard KiCad symbol and footprint libraries
  (`kicad-symbols`, `kicad-footprints`), plus symbols and footprints embedded in
  `Source/bean.kicad_sym` and `Source/RoastVortexOne.kicad_pcb`.
- **License:** [CC-BY-SA-4.0](https://creativecommons.org/licenses/by-sa/4.0/),
  with the KiCad library exception that permits unrestricted use of the
  libraries in a design without affecting the license of that design.
- **Use here:** component geometry and symbol definitions only. Footprint and
  3D-model attribution follows the KiCad library convention; this project does
  not claim authorship of the underlying library data.

## Vendor 3D models

- **Files:** `Source/3dmodels/Faston_250_Tab.wrl` and
  `Source/3dmodels/GSPK2307P_23mm_Speaker.wrl`.
- **Provenance/terms:** vendor-supplied or vendor-derived VRML models; the exact
  redistribution terms were not recorded when they were added. They are used
  **only for visualization** (KiCad 3D view / renders) and are not required to
  fabricate or assemble the board.
- **Action:** if a rights holder objects, these files can be removed or replaced
  with models under a compatible license without changing the electrical design.

## BOSL2 (OpenSCAD library)

- **Source:** [BOSL2](https://github.com/BelfrySCAD/BOSL2) —
  **BSD-2-Clause**.
- **Use here:** the protective snap-fit enclosure
  (`CAD/enclosure/roastvortex_one_case.scad`) includes `<BOSL2/std.scad>`. BOSL2 is
  **not vendored** in this repository; install it and point `OPENSCADPATH` at
  it. BOSL2's BSD-2-Clause license is compatible with redistribution of the
  generated `.stl`/render outputs.

## Firmware and application code

Firmware, roast profiles, backend, frontend and the main RoastVortex tooling
are maintained separately and are **not** relicensed by the hardware license in
this repository. `CERN-OHL-S-2.0` applies to the hardware design files,
documentation, enclosure CAD and repository scripts of `RoastVortex One`.

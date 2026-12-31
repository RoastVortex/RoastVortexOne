# RoastVortex One — KiCad DRC, DFM & Release Verification

This file records the reproducible verification gates for the **frozen v1.0**
production board and the exact commands behind each result. Re-run the commands
after any intentional change; do not ship a board whose gates are not green.

## 1. Toolchain

- KiCad **10.0.0** (`kicad-cli`, `pcbnew` Python).
- `kicad-cli` may be on `PATH`; on macOS the default install path is
  `/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli`. The scripts in
  [`../scripts/`](../scripts/) resolve `KICAD_CLI` from the environment first,
  then `PATH`, then the macOS bundle.
- Set `KICAD_CLI`/`KICAD_PYTHON` explicitly when your install differs.

## 2. Design Rule Check (DRC) + schematic parity

```bash
kicad-cli pcb drc --schematic-parity --severity-error \
  --exit-code-violations Source/RoastVortexOne.kicad_pcb \
  -o "${TMPDIR:-/tmp}/RoastVortexOne-drc.rpt"
```

**Result (KiCad 10.0.0, macOS):** exit code `0` —

```text
Found 0 violations
Found 0 unconnected items
Found 0 schematic parity issues
```

This satisfies `REQ-VER-02` in [`Requirements.md`](./Requirements.md).

## 3. DFM / signal-integrity sign-off

The accepted `v1.0` waiver baseline lives in
[`../Source/RoastVortexOne.dfm.json`](../Source/RoastVortexOne.dfm.json) and is
explained in
[`Revision-History-and-Known-Issues.md`](./Revision-History-and-Known-Issues.md)
(§5: `3` vias-in-pad, `34` acute track angles, `21` signal-via return-distance
findings waived; `0` duplicate segments, `0` silkscreen table overflows, `0` `M3`
screw-head collisions).

When auditing with the companion RoastVortex
`apps/tools` suite (`pcb:dfm --fail-on error`), the baseline reports
`Active findings total: 0`. Waivers are reviewed as part of the change, never
silently added.

## 4. Release artifact integrity

```bash
# From the repository root
shasum -a 256 -c SHA256SUMS
```

**Result:** all listed release files report `OK`. `Gerbers/gerbers/` is local
working output (Git-ignored); the committed release set is described in
[`../Gerbers/README.md`](../Gerbers/README.md) and
[`Manufacturing.md`](./Manufacturing.md).

## 5. PCB geometry / ERC

- **Schematic ERC:** `kicad-cli sch erc` is not wired into the repository
  scripts; run it manually on `Source/RoastVortexOne.kicad_sch` when the schematic
  changes.
- **Board envelope:** `66.0 × 62.0 mm`, 2-layer `1.6 mm`, mounting holes
  `H1`–`H4` on a `59.0 × 55.0 mm` pattern, fiducials `FID1`–`FID3`; see
  [`../CAD/README.md`](../CAD/README.md).
- **Silkscreen:** confirm boxed `B.SilkS` pinout tables and serial placeholders
  against [`Pinout.md`](./Pinout.md) when the board changes.
- **3D collision:** [`../CAD/enclosure/make.sh`](../CAD/enclosure/make.sh)
  extracts the board STL/VRML and checks it against the printed case (it also
  regenerates tracked STLs/renders — only run it when you intend to refresh
  those binaries). See [`Enclosure.md`](./Enclosure.md).

## 6. Not run in this repository

- Physical electrical/thermal validation (first-power-on, load, thermal soak) is
  covered by [`Bring-Up-and-Testing.md`](./Bring-Up-and-Testing.md) and must be
  performed on assembled hardware.
- No automated fabrication-order or manufacturer-side check is performed by this
  repository. Ordering requires human sign-off (see
  [`../CONTRIBUTING.md`](../CONTRIBUTING.md)).

## 7. Reproducibility notes

- DRC/DFM results depend on the exact KiCad version; record it when reporting a
  failure.
- The v1.0 `.kicad_pcb`/`.kicad_sch` files are frozen. A verification failure on
  a modified board means the change is not ready, not that the gate is wrong.

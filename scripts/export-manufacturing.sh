#!/usr/bin/env bash
# Regenerate Gerbers, drill files, PDFs, STEP/DXF and centroid/CPL CSVs for RoastVortexOne.
# Requires KiCad 10 (kicad-cli) on PATH or at the default macOS app location.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
PCB="$ROOT/Source/RoastVortexOne.kicad_pcb"
SCH="$ROOT/Source/RoastVortexOne.kicad_sch"
GERBERS_DIR="$ROOT/Gerbers/gerbers"
ZIP_PATH="$ROOT/Gerbers/RoastVortexOne-gerbers.zip"

if [[ -z "${KICAD_CLI:-}" ]]; then
  if command -v kicad-cli >/dev/null 2>&1; then
    KICAD_CLI="$(command -v kicad-cli)"
  elif [[ -x "/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli" ]]; then
    KICAD_CLI="/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"
  else
    echo "error: kicad-cli not found. Install KiCad 10 or set KICAD_CLI=/path/to/kicad-cli" >&2
    exit 1
  fi
fi

if [[ ! -f "$PCB" ]]; then
  echo "error: missing $PCB" >&2
  exit 1
fi

mkdir -p "$ROOT/Gerbers" "$ROOT/Docs" "$ROOT/CAD"
rm -rf "$GERBERS_DIR"
mkdir -p "$GERBERS_DIR"

echo "[1/5] Exporting Gerbers..."
"$KICAD_CLI" pcb export gerbers \
  --layers "F.Cu,B.Cu,F.Paste,B.Paste,F.SilkS,B.SilkS,F.Mask,B.Mask,Edge.Cuts" \
  --subtract-soldermask \
  --no-netlist \
  "$PCB" \
  -o "$GERBERS_DIR"

echo "[2/5] Exporting Excellon drill files..."
"$KICAD_CLI" pcb export drill \
  --excellon-separate-th \
  --excellon-units mm \
  --excellon-zeros-format decimal \
  --generate-report \
  --report-path "$ROOT/Gerbers/RoastVortexOne-drl.rpt" \
  "$PCB" \
  -o "$GERBERS_DIR"

# Keep the archive to Gerber + Excellon drill files only.
find "$GERBERS_DIR" -maxdepth 1 -type f \( -name '*.gbrjob' -o -name '*.rpt' -o -name '*drl_map*' \) -delete

rm -f "$ZIP_PATH"
python3 - "$GERBERS_DIR" "$ZIP_PATH" <<'PY'
import sys, zipfile
from pathlib import Path
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zf:
    for f in sorted(src.iterdir()):
        if f.is_file():
            zf.write(f, arcname=f.name)
PY

echo "[3/5] Exporting schematic and PCB PDFs..."
if [[ -f "$SCH" ]]; then
  "$KICAD_CLI" sch export pdf "$SCH" -o "$ROOT/Docs/RoastVortexOne-Schematic.pdf"
fi
"$KICAD_CLI" pcb export pdf \
  --layers "F.Cu,B.Cu,F.SilkS,B.SilkS,Edge.Cuts" \
  --include-border-title \
  "$PCB" \
  -o "$ROOT/Docs/RoastVortexOne-PCB.pdf"

echo "[4/5] Exporting STEP and board outline DXF..."
"$KICAD_CLI" pcb export step --subst-models --output "$ROOT/CAD/RoastVortexOne.step" "$PCB" || \
  echo "warning: STEP export failed (optional); continuing" >&2
"$KICAD_CLI" pcb export dxf --mode-single --layers "Edge.Cuts" --output "$ROOT/CAD/RoastVortexOne-outline.dxf" "$PCB" || \
  echo "warning: DXF export failed (optional); continuing" >&2

echo "[5/5] Generating centroid/CPL and loose-parts CSVs..."
python3 "$ROOT/scripts/export-pos.py"

echo "Done. Manufacturing outputs are in $ROOT/Gerbers/ and $ROOT/Docs/."

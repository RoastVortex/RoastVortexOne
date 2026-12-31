#!/bin/sh
# ==============================================================================
# File: CAD/enclosure/make.sh
# Description: Build all OpenSCAD (BOSL2) STL meshes, run the bridge/overhang audit
#              and the 3D KiCad PCB boolean collision audits, then generate f3d
#              preview renders for the RoastVortex One Protective Snap-Fit Case.
# ==============================================================================

set -eu

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_DIR="$(cd "$SCRIPT_DIR/../.." && pwd)"
cd "$SCRIPT_DIR"

if [ -z "${OPENSCADPATH:-}" ]; then
  echo "error: OPENSCADPATH is not set; the case model includes <BOSL2/std.scad>." >&2
  echo "  Install BOSL2 (https://github.com/BelfrySCAD/BOSL2) and point OPENSCADPATH at" >&2
  echo "  the directory that contains the BOSL2/ folder, e.g." >&2
  echo "  OPENSCADPATH=\"\$HOME/Documents/OpenSCAD/libraries\" sh CAD/enclosure/make.sh" >&2
  exit 1
fi

KICAD_CLI="${KICAD_CLI:-$(command -v kicad-cli || true)}"
if [ -z "$KICAD_CLI" ] || [ ! -x "$KICAD_CLI" ]; then
  echo "error: kicad-cli not found. Install KiCad 10 and add it to PATH or set KICAD_CLI." >&2
  exit 1
fi
export KICAD_CLI
export TMP_DIR="${TMPDIR:-/tmp}"

# 1. Build printable STL meshes (100% support-free orientations on Z = 0 build plate)
openscad --backend=manifold -D 'part="base"' -o roastvortex_one_case_base.stl roastvortex_one_case.scad
openscad --backend=manifold -D 'part="lid"' -o roastvortex_one_case_lid.stl roastvortex_one_case.scad
openscad --backend=manifold -D 'part="print_plate"' -o roastvortex_one_case_print_plate.stl roastvortex_one_case.scad

# 1b. Bridge / overhang audit: fail if either half contains a near-horizontal downward-facing
#     surface above the build plate (i.e. anything that would need bridging or supports).
python3 bridge_audit.py --stl roastvortex_one_case_base.stl --stl roastvortex_one_case_lid.stl

# 2. Export 3D PCB STL & VRML from RoastVortexOne.kicad_pcb and verify 0.000 mm^3 collision
: > "$TMP_DIR/roastvortex_one_board.stl"
: > "$TMP_DIR/roastvortex_one_board.wrl"
BOARD="$REPO_DIR/Source/RoastVortexOne.kicad_pcb"
"$KICAD_CLI" pcb export stl --user-origin 187x56mm -f -o "$TMP_DIR/roastvortex_one_board.stl" "$BOARD"
"$KICAD_CLI" pcb export vrml --user-origin 187x56mm --units mm -f -o "$TMP_DIR/roastvortex_one_board.wrl" "$BOARD"

openscad --backend=manifold -D 'part="base_assembled_pose"' -o "$TMP_DIR/roastvortex_one_case_base_pose.stl" roastvortex_one_case.scad
openscad --backend=manifold -D 'part="lid_assembled_pose"' -o "$TMP_DIR/roastvortex_one_case_lid_pose.stl" roastvortex_one_case.scad

python3 "$SCRIPT_DIR/cad_collision_check.py" --stl "$TMP_DIR/roastvortex_one_case_base_pose.stl" --collide-with "$TMP_DIR/roastvortex_one_board.stl" > "$TMP_DIR/collision_base.json"
python3 "$SCRIPT_DIR/cad_collision_check.py" --stl "$TMP_DIR/roastvortex_one_case_lid_pose.stl" --collide-with "$TMP_DIR/roastvortex_one_board.stl" > "$TMP_DIR/collision_lid.json"
python3 "$SCRIPT_DIR/cad_collision_check.py" --stl "$TMP_DIR/roastvortex_one_case_base_pose.stl" --collide-with "$TMP_DIR/roastvortex_one_case_lid_pose.stl" > "$TMP_DIR/collision_parts.json"

node -e '
const fs = require("fs");
const tmp = process.env.TMP_DIR;
for (const name of ["collision_base.json", "collision_lid.json", "collision_parts.json"]) {
  const res = JSON.parse(fs.readFileSync(`${tmp}/${name}`, "utf8"));
  if (res.collides) {
    console.error(`3D Collision detected in ${name}:`, res);
    process.exit(1);
  }
}
console.log("3D Boolean Collision Audit Passed: 0.000 mm^3 interference across Base, Lid, and RoastVortex One PCB.");
'

# 3. Generate multi-color VRML assemblies (combining OpenSCAD case with populated KiCad 3D PCB) & f3d renders
openscad --backend=manifold --enable=lazy-union -D 'part="assembly"' -D 'show_pcb=false' -o "$TMP_DIR/case_assembled_only.off" roastvortex_one_case.scad
openscad --backend=manifold --enable=lazy-union -D 'part="exploded"' -D 'show_pcb=false' -o "$TMP_DIR/case_exploded_only.off" roastvortex_one_case.scad
openscad --backend=manifold --enable=lazy-union -D 'part="print_plate"' -o "$TMP_DIR/case_print_plate.off" roastvortex_one_case.scad

TMP_DIR="$TMP_DIR" node -e '
const fs = require("fs");
const offToVrmlShapes = (offPath) => {
  const lines = fs.readFileSync(offPath, "utf8").trim().split("\n");
  const [, nVStr, nFStr] = lines[0].trim().split(/\s+/);
  const nV = parseInt(nVStr, 10), nF = parseInt(nFStr, 10);
  const verts = lines.slice(1, 1 + nV);
  const groups = new Map();
  for (let i = 1 + nV; i < 1 + nV + nF; i++) {
    const parts = lines[i].trim().split(/\s+/);
    const k = parseInt(parts[0], 10);
    const idx = parts.slice(1, 1 + k);
    const rgb = parts.slice(1 + k, 4 + k).map(Number);
    const key = rgb.length === 3 ? rgb.map(c => (c / 255).toFixed(4)).join(" ") : "0.22 0.49 0.58";
    if (!groups.has(key)) groups.set(key, []);
    groups.get(key).push(idx.join(",") + ",-1");
  }
  let out = "";
  for (const [rgb, faces] of groups.entries()) {
    out += `Shape {\n  appearance Appearance { material Material {\n    ambientIntensity 0.35\n    diffuseColor ${rgb}\n    specularColor 0.24 0.24 0.24\n    shininess 0.38\n  } }\n  geometry IndexedFaceSet {\n    creaseAngle 0.5\n    coord Coordinate { point [\n${verts.join(",\n")}\n    ] }\n    coordIndex [\n${faces.join("\n")}\n    ]\n  }\n}\n`;
  }
  return out;
};
const tmp = process.env.TMP_DIR;
const boardWrl = fs.readFileSync(`${tmp}/roastvortex_one_board.wrl`, "utf8");
fs.writeFileSync(`${tmp}/case_assembled_full.wrl`, boardWrl + "\n" + offToVrmlShapes(`${tmp}/case_assembled_only.off`));
fs.writeFileSync(`${tmp}/case_exploded_full.wrl`, boardWrl + "\n" + offToVrmlShapes(`${tmp}/case_exploded_only.off`));
fs.writeFileSync(`${tmp}/case_print_plate.wrl`, "#VRML V2.0 utf8\n" + offToVrmlShapes(`${tmp}/case_print_plate.off`));
'

F3D_COMMON="--up=+Z --tone-mapping --ambient-occlusion --anti-aliasing=ssaa --hdri-ambient --grid --axes-grid --filename=false --resolution=1200,860"

mkdir -p "$REPO_DIR/Images"
f3d "$TMP_DIR/case_assembled_full.wrl" $F3D_COMMON --camera-direction=-1.1,1.25,-0.95 --output="$REPO_DIR/Images/case-assembled.png"
f3d "$TMP_DIR/case_exploded_full.wrl" $F3D_COMMON --camera-direction=-1.15,1.25,-0.75 --output="$REPO_DIR/Images/case-exploded.png"
f3d "$TMP_DIR/case_print_plate.wrl" $F3D_COMMON --camera-direction=0.0,0.95,-1.15 --output="$REPO_DIR/Images/case-print-plate.png"

rm -f "$TMP_DIR"/roastvortex_one_board.* \
      "$TMP_DIR"/roastvortex_one_case_* \
      "$TMP_DIR"/collision_*.json \
      "$TMP_DIR"/case_assembled_* \
      "$TMP_DIR"/case_exploded_* \
      "$TMP_DIR"/case_print_plate.*

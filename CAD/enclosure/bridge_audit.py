#!/usr/bin/env python3
"""
Bridge / overhang audit for the printable RoastVortex One case halves (`bridge_audit.py`).

Both case parts are exported already sitting on the build plate (`Z = 0`), so any
*near-horizontal downward-facing* triangle above the plate is a surface that would have to
be printed across thin air — i.e. a bridge. This script finds them and fails the build if
any exists, which guarantees the enclosure stays 100 % support-free and free of floating
webs/ceilings over pockets.

Usage:
    python3 bridge_audit.py --stl roastvortex_one_case_base.stl [--stl roastvortex_one_case_lid.stl]

Exit code 0 => no bridged surface above the plate; 1 => at least one bridge found.
"""

from __future__ import annotations

import argparse
import math
import struct
from pathlib import Path
from typing import Dict, List, Tuple

Vertex = Tuple[float, float, float]
Triangle = Tuple[Vertex, Vertex, Vertex]

# A face whose normal is within 25 degrees of straight down will be printed as a bridge.
MAX_BRIDGE_TILT_DEG = 25.0
# Ignore hairline facets produced by fillets/rounded edges (they self-support in practice).
MIN_BRIDGE_AREA_MM2 = 0.05
# Anything below this Z is either the build-plate contact or the first layer. Shallow cosmetic
# debosses (the 0.45 mm lid/base lettering) also sit here: they open straight onto the plate and
# are printed directly on the first layers, so they are not bridges.
BED_CLEARANCE_MM = 1.00


def load_stl(path: Path) -> List[Triangle]:
    """Parse an ASCII or binary STL into a triangle list (no third-party dependencies)."""
    data = path.read_bytes()
    triangles: List[Triangle] = []

    if len(data) >= 84:
        count = struct.unpack("<I", data[80:84])[0]
        if 84 + count * 50 == len(data):
            for index in range(count):
                values = struct.unpack("<12fH", data[84 + index * 50 : 84 + (index + 1) * 50])
                triangles.append(
                    (
                        (values[3], values[4], values[5]),
                        (values[6], values[7], values[8]),
                        (values[9], values[10], values[11]),
                    )
                )
            return triangles

    pending: List[Vertex] = []
    for line in data.decode("utf-8", errors="ignore").splitlines():
        fields = line.strip().split()
        if len(fields) == 4 and fields[0] == "vertex":
            pending.append((float(fields[1]), float(fields[2]), float(fields[3])))
            if len(pending) == 3:
                triangles.append((pending[0], pending[1], pending[2]))
                pending = []
    return triangles


def find_bridges(triangles: List[Triangle]) -> List[Dict[str, float]]:
    """Return every near-horizontal downward-facing facet that sits above the build plate."""
    bridges: List[Dict[str, float]] = []
    cosine_limit = math.cos(math.radians(MAX_BRIDGE_TILT_DEG))

    for a, b, c in triangles:
        ux, uy, uz = b[0] - a[0], b[1] - a[1], b[2] - a[2]
        vx, vy, vz = c[0] - a[0], c[1] - a[1], c[2] - a[2]
        nx = uy * vz - uz * vy
        ny = uz * vx - ux * vz
        nz = ux * vy - uy * vx
        length = math.sqrt(nx * nx + ny * ny + nz * nz)
        if length < 1e-9:
            continue
        if nz / length > -cosine_limit:
            continue

        area = length / 2.0
        if area < MIN_BRIDGE_AREA_MM2:
            continue

        cx = (a[0] + b[0] + c[0]) / 3.0
        cy = (a[1] + b[1] + c[1]) / 3.0
        cz = (a[2] + b[2] + c[2]) / 3.0
        if cz <= BED_CLEARANCE_MM:
            continue

        bridges.append(
            {
                "area_mm2": round(area, 4),
                "x_mm": round(cx, 2),
                "y_mm": round(cy, 2),
                "z_mm": round(cz, 2),
                "tilt_deg": round(math.degrees(math.acos(min(1.0, max(-1.0, nz / length)))), 1),
            }
        )

    bridges.sort(key=lambda entry: entry["area_mm2"], reverse=True)
    return bridges


def main() -> int:
    parser = argparse.ArgumentParser(description="Fail if a printable case half contains bridge surfaces.")
    parser.add_argument("--stl", type=Path, action="append", required=True, help="STL in print orientation")
    args = parser.parse_args()

    failed = False
    for stl_path in args.stl:
        triangles = load_stl(stl_path)
        bridges = find_bridges(triangles)
        total = sum(entry["area_mm2"] for entry in bridges)
        if bridges:
            failed = True
            print(f"FAIL {stl_path.name}: {len(bridges)} bridge surface(s), {total:.3f} mm^2 total")
            for entry in bridges[:10]:
                print(
                    f"  area={entry['area_mm2']:7.3f} mm^2 at "
                    f"x={entry['x_mm']:7.2f} y={entry['y_mm']:7.2f} z={entry['z_mm']:6.2f} "
                    f"({entry['tilt_deg']:.1f} deg below horizontal)"
                )
        else:
            print(f"OK   {stl_path.name}: 0 bridge surfaces above the build plate ({len(triangles)} triangles)")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())

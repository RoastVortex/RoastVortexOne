#!/usr/bin/env python3
"""
Headless 3D Mesh / OpenSCAD Boolean Collision & Bounding-Box Inspector (`cad_collision_check.py`).

Eliminates the need for multimodal vision models (`read` on `f3d` PNG renders) to detect
3D part interferences by parsing binary/ASCII `.stl` meshes or running `openscad --backend=manifold`
boolean `intersection()` operations and reporting exact millimeter bounding boxes and triangle counts.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
from typing import Any, Dict, List, Optional, Sequence, Tuple


def parse_stl_bounds_and_volume(stl_path: Path) -> Dict[str, Any]:
    """
    Parse an ASCII or binary STL file and compute:
      - `triangle_count`
      - exact axis-aligned bounding box (`min_mm`, `max_mm`, `size_mm`)
      - signed tetrahedral mesh volume in `mm^3` (`volume_mm3`)
    Works in pure Python stdlib without external dependencies (`numpy`/`trimesh`).
    """
    if not stl_path.exists() or stl_path.stat().st_size == 0:
        return {
            "empty": True,
            "triangle_count": 0,
            "volume_mm3": 0.0,
            "min_mm": [0.0, 0.0, 0.0],
            "max_mm": [0.0, 0.0, 0.0],
            "size_mm": [0.0, 0.0, 0.0],
        }

    data = stl_path.read_bytes()
    triangles: List[Tuple[Tuple[float, float, float], Tuple[float, float, float], Tuple[float, float, float]]] = []

    # Check if binary STL: 80-byte header + 4-byte uint32 count + 50 bytes * count == file size
    is_binary = False
    if len(data) >= 84:
        tri_count_hdr = struct.unpack("<I", data[80:84])[0]
        if 84 + tri_count_hdr * 50 == len(data):
            is_binary = True
            offset = 84
            for _ in range(tri_count_hdr):
                vals = struct.unpack("<12fH", data[offset : offset + 50])
                v1 = (vals[3], vals[4], vals[5])
                v2 = (vals[6], vals[7], vals[8])
                v3 = (vals[9], vals[10], vals[11])
                triangles.append((v1, v2, v3))
                offset += 50

    if not is_binary:
        text = data.decode("utf-8", errors="ignore")
        verts: List[Tuple[float, float, float]] = []
        for line in text.splitlines():
            s = line.strip()
            if s.startswith("vertex "):
                parts = s.split()
                if len(parts) >= 4:
                    verts.append((float(parts[1]), float(parts[2]), float(parts[3])))
                    if len(verts) == 3:
                        triangles.append((verts[0], verts[1], verts[2]))
                        verts = []

    if not triangles:
        return {
            "empty": True,
            "triangle_count": 0,
            "volume_mm3": 0.0,
            "min_mm": [0.0, 0.0, 0.0],
            "max_mm": [0.0, 0.0, 0.0],
            "size_mm": [0.0, 0.0, 0.0],
        }

    min_x = min_y = min_z = float("inf")
    max_x = max_y = max_z = float("-inf")
    signed_vol6 = 0.0

    for v1, v2, v3 in triangles:
        for vx, vy, vz in (v1, v2, v3):
            if vx < min_x:
                min_x = vx
            if vy < min_y:
                min_y = vy
            if vz < min_z:
                min_z = vz
            if vx > max_x:
                max_x = vx
            if vy > max_y:
                max_y = vy
            if vz > max_z:
                max_z = vz

        # Signed volume of tetrahedron (0, v1, v2, v3) * 6
        signed_vol6 += (
            v1[0] * (v2[1] * v3[2] - v2[2] * v3[1])
            - v1[1] * (v2[0] * v3[2] - v2[2] * v3[0])
            + v1[2] * (v2[0] * v3[1] - v2[1] * v3[0])
        )

    vol = abs(signed_vol6) / 6.0
    return {
        "empty": False,
        "triangle_count": len(triangles),
        "volume_mm3": round(vol, 3),
        "min_mm": [round(min_x, 3), round(min_y, 3), round(min_z, 3)],
        "max_mm": [round(max_x, 3), round(max_y, 3), round(max_z, 3)],
        "size_mm": [
            round(max_x - min_x, 3),
            round(max_y - min_y, 3),
            round(max_z - min_z, 3),
        ],
    }


def check_stl_interference(stl_a: Path, stl_b: Path) -> Dict[str, Any]:
    """
    Compute exact 3D boolean intersection `import(stl_a) ∩ import(stl_b)` via OpenSCAD's
    `manifold` engine (if `openscad` is installed) or fallback to 3D AABB overlap check.
    """
    bounds_a = parse_stl_bounds_and_volume(stl_a)
    bounds_b = parse_stl_bounds_and_volume(stl_b)

    # Fast 3D AABB culling first
    aabb_overlaps = not (
        bounds_a["empty"]
        or bounds_b["empty"]
        or bounds_a["max_mm"][0] <= bounds_b["min_mm"][0]
        or bounds_b["max_mm"][0] <= bounds_a["min_mm"][0]
        or bounds_a["max_mm"][1] <= bounds_b["min_mm"][1]
        or bounds_b["max_mm"][1] <= bounds_a["min_mm"][1]
        or bounds_a["max_mm"][2] <= bounds_b["min_mm"][2]
        or bounds_b["max_mm"][2] <= bounds_a["min_mm"][2]
    )

    if not aabb_overlaps:
        return {
            "collides": False,
            "method": "aabb_disjoint",
            "interference_volume_mm3": 0.0,
            "part_a": bounds_a,
            "part_b": bounds_b,
        }

    openscad_bin = shutil.which("openscad")
    if openscad_bin:
        with tempfile.TemporaryDirectory() as tmp:
            scad_file = Path(tmp) / "intersect.scad"
            out_stl = Path(tmp) / "intersect.stl"
            scad_file.write_text(
                f'intersection() {{\n  import("{stl_a.resolve()}");\n  import("{stl_b.resolve()}");\n}}\n',
                encoding="utf-8",
            )
            proc = subprocess.run(
                [
                    openscad_bin,
                    "--backend=manifold",
                    "-o",
                    str(out_stl),
                    str(scad_file),
                ],
                capture_output=True,
                text=True,
                timeout=25,
                check=False,
            )
            combined_out = f"{proc.stdout or ''}\n{proc.stderr or ''}"
            if "Current top level object is empty" in combined_out:
                return {
                    "collides": False,
                    "method": "openscad_manifold_boolean",
                    "interference_volume_mm3": 0.0,
                    "interference_bounds": {
                        "empty": True,
                        "triangle_count": 0,
                        "volume_mm3": 0.0,
                        "min_mm": [0.0, 0.0, 0.0],
                        "max_mm": [0.0, 0.0, 0.0],
                        "size_mm": [0.0, 0.0, 0.0],
                    },
                    "part_a": bounds_a,
                    "part_b": bounds_b,
                }
            if proc.returncode == 0 and out_stl.exists():
                inter_bounds = parse_stl_bounds_and_volume(out_stl)
                return {
                    "collides": not inter_bounds["empty"] and inter_bounds["volume_mm3"] > 0.001,
                    "method": "openscad_manifold_boolean",
                    "interference_volume_mm3": inter_bounds["volume_mm3"],
                    "interference_bounds": inter_bounds,
                    "part_a": bounds_a,
                    "part_b": bounds_b,
                }

    # Pure-Python AABB overlap fallback
    ov_min = [max(bounds_a["min_mm"][i], bounds_b["min_mm"][i]) for i in range(3)]
    ov_max = [min(bounds_a["max_mm"][i], bounds_b["max_mm"][i]) for i in range(3)]
    ov_vol = max(0.0, ov_max[0] - ov_min[0]) * max(0.0, ov_max[1] - ov_min[1]) * max(0.0, ov_max[2] - ov_min[2])
    return {
        "collides": ov_vol > 0.001,
        "method": "aabb_overlap",
        "interference_volume_mm3": round(ov_vol, 3),
        "interference_bounds": {"min_mm": ov_min, "max_mm": ov_max},
        "part_a": bounds_a,
        "part_b": bounds_b,
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Headless 3D STL Bounds & Boolean Collision Inspector for LLMs"
    )
    parser.add_argument("--stl", type=Path, required=True, help="Primary .stl file")
    parser.add_argument(
        "--collide-with",
        type=Path,
        default=None,
        help="Optional second .stl file to test 3D boolean intersection against",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    if args.collide_with:
        res = check_stl_interference(args.stl.resolve(), args.collide_with.resolve())
    else:
        res = parse_stl_bounds_and_volume(args.stl.resolve())

    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()

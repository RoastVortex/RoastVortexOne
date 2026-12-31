#!/usr/bin/env python3
"""
Generate pick-and-place / centroid CSVs and loose-parts BOM for RoastVortex One
from the KiCad PCB file and Source/RoastVortexOne.pcba.json.

Outputs into Gerbers/:
  - RoastVortexOne-pos.csv            (SMD-only centroid, PCBWay style)
  - RoastVortexOne-pos-all.csv        (all populated/through-hole centroid)
  - RoastVortexOne-jlcpcb-cpl.csv     (JLCPCB 7-column CPL with per-part overrides)
  - RoastVortexOne-loose-parts-bom.csv
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "Source"
OUT = ROOT / "Gerbers"
PCB = SRC / "RoastVortexOne.kicad_pcb"
CFG = SRC / "RoastVortexOne.pcba.json"


def parse_sexp(text: str):
    tokens = re.findall(r'"(?:\\.|[^"\\])*"|\(|\)|[^\s()]+', text)
    stack = []
    cur = []
    for tok in tokens:
        if tok == "(":
            stack.append(cur)
            cur = []
        elif tok == ")":
            node = cur
            cur = stack.pop()
            cur.append(node)
        else:
            if tok.startswith('"'):
                tok = tok[1:-1].replace('\\"', '"')
            cur.append(tok)
    return cur[0]


def find_blocks(text: str, marker: str):
    idx = 0
    while True:
        i = text.find(marker, idx)
        if i < 0:
            break
        start = text.find("(", i)
        depth = 0
        inq = False
        esc = False
        j = start
        while j < len(text):
            c = text[j]
            if inq:
                if esc:
                    esc = False
                elif c == "\\":
                    esc = True
                elif c == '"':
                    inq = False
            else:
                if c == '"':
                    inq = True
                elif c == "(":
                    depth += 1
                elif c == ")":
                    depth -= 1
                    if depth == 0:
                        yield text[start : j + 1]
                        idx = j + 1
                        break
            j += 1
        else:
            break


def load_footprints():
    text = PCB.read_text(encoding="utf-8")
    fps = []
    for block in find_blocks(text, "\n\t(footprint "):
        node = parse_sexp(block)
        ref = val = None
        at = ["0", "0"]
        attrs = []
        layer = "F.Cu"
        pads = []
        for item in node[2:]:
            if not isinstance(item, list):
                continue
            if item[0] == "property" and item[1] == "Reference":
                ref = item[2]
            elif item[0] == "property" and item[1] == "Value":
                val = item[2]
            elif item[0] == "at":
                at = item[1:]
            elif item[0] == "attr":
                attrs = item[1:]
            elif item[0] == "layer":
                layer = item[1]
            elif item[0] == "pad":
                net = None
                pat = ["0", "0"]
                for sub in item[4:]:
                    if isinstance(sub, list):
                        if sub[0] == "net":
                            net = sub[1]
                        elif sub[0] == "at":
                            pat = sub[1:]
                pads.append({"num": item[1], "type": item[2], "net": net, "at": pat})
        if not ref:
            continue
        fps.append(
            {
                "ref": ref,
                "val": val,
                "footprint": node[1],
                "package": node[1].split(":", 1)[-1],
                "at": at,
                "layer": layer,
                "attrs": attrs,
                "pads": pads,
            }
        )
    return fps


def main():
    cfg = json.loads(CFG.read_text(encoding="utf-8"))
    fps = load_footprints()
    OUT.mkdir(parents=True, exist_ok=True)

    excluded_prefixes = tuple(
        cfg.get(
            "excluded_ref_prefixes",
            ["FID", "TP", "H", "JP", "Table_", "G***", "REF**"],
        )
    )
    rot_offsets = dict(cfg.get("jlcpcb_rotation_offsets", {}))
    overrides = cfg.get("jlcpcb_overrides", {})

    def is_excluded(f):
        return "exclude_from_pos_files" in f["attrs"] or f["ref"].startswith(
            excluded_prefixes
        )

    def pos_rotation(f):
        rot = float(f["at"][2]) if len(f["at"]) >= 3 else 0.0
        return rot % 360.0

    # pos-all: all footprints except excluded (H, FID, TP, JP, etc.)
    all_rows = []
    for f in sorted(fps, key=lambda x: x["ref"]):
        if is_excluded(f):
            continue
        all_rows.append(
            {
                "Ref": f["ref"],
                "Val": f["val"] or "",
                "Package": f["package"],
                "PosX": f"{float(f['at'][0]):.4f}mm",
                "PosY": f"{-float(f['at'][1]):.4f}mm",
                "Rot": f"{pos_rotation(f):.1f}",
                "Side": "top" if f["layer"] == "F.Cu" else "bottom",
            }
        )

    def write_pos(path, rows):
        with path.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(
                fh, fieldnames=["Ref", "Val", "Package", "PosX", "PosY", "Rot", "Side"]
            )
            w.writeheader()
            w.writerows(rows)

    write_pos(OUT / "RoastVortexOne-pos-all.csv", all_rows)

    # Build SMD-only list explicitly (attributes 'smd', excluding excluded refs)
    smd_rows = []
    for f in sorted(fps, key=lambda x: x["ref"]):
        if is_excluded(f):
            continue
        if "smd" not in f["attrs"]:
            continue
        smd_rows.append(
            {
                "Ref": f["ref"],
                "Val": f["val"] or "",
                "Package": f["package"],
                "PosX": f"{float(f['at'][0]):.4f}mm",
                "PosY": f"{-float(f['at'][1]):.4f}mm",
                "Rot": f"{pos_rotation(f):.1f}",
                "Side": "top" if f["layer"] == "F.Cu" else "bottom",
            }
        )
    write_pos(OUT / "RoastVortexOne-pos.csv", smd_rows)

    # JLCPCB CPL from pos-all + pcba.json overrides / rotation offsets / pad centers.
    fp_by_ref = {f["ref"]: f for f in fps}

    def pad_center_abs(f):
        # KiCad pad coordinates are relative to footprint origin; rotate by footprint angle.
        import math

        fx, fy = float(f["at"][0]), float(f["at"][1])
        theta = math.radians(pos_rotation(f))
        xs, ys = [], []
        for p in f["pads"]:
            dx = float(p["at"][0])
            dy = float(p["at"][1])
            # KiCad board y-down, positive rotation is counter-clockwise in board view.
            ax = fx + dx * math.cos(theta) + dy * math.sin(theta)
            ay = fy - dx * math.sin(theta) + dy * math.cos(theta)
            xs.append(ax)
            ys.append(ay)
        if not xs:
            return fx, fy
        return (min(xs) + max(xs)) / 2.0, (min(ys) + max(ys)) / 2.0

    with (OUT / "RoastVortexOne-jlcpcb-cpl.csv").open(
        "w", newline="", encoding="utf-8"
    ) as fh:
        w = csv.writer(fh)
        w.writerow(
            ["Designator", "Val", "Package", "Mid X", "Mid Y", "Rotation", "Layer"]
        )
        for r in all_rows:
            ref = r["Ref"]
            pkg = r["Package"]
            raw_x = float(r["PosX"].replace("mm", ""))
            raw_y = float(r["PosY"].replace("mm", ""))
            raw_rot = float(r["Rot"])
            if ref in overrides:
                ov = overrides[ref]
                if isinstance(ov, (list, tuple)):
                    cx, cy, rot = float(ov[0]), float(ov[1]), float(ov[2])
                else:
                    cx = float(ov.get("mid_x", raw_x))
                    cy = float(ov.get("mid_y", raw_y))
                    rot = float(ov.get("rotation", raw_rot))
            else:
                rot = (raw_rot + rot_offsets.get(pkg, 0.0)) % 360.0
                px_mm, py_mm = pad_center_abs(fp_by_ref[ref])
                cx = px_mm
                cy = -py_mm if raw_y < 0 and py_mm > 0 else py_mm
            w.writerow(
                [
                    ref,
                    r["Val"],
                    pkg,
                    f"{cx:.4f}mm",
                    f"{cy:.4f}mm",
                    f"{rot:.1f}",
                    "Top" if r["Side"].lower() == "top" else "Bottom",
                ]
            )

    # Loose parts BOM from pcba.json
    loose_items = cfg.get("loose_parts_bom", [])
    if loose_items:
        with (OUT / "RoastVortexOne-loose-parts-bom.csv").open(
            "w", newline="", encoding="utf-8"
        ) as fh:
            w = csv.writer(fh)
            w.writerow(
                [
                    "Quantity",
                    "Manufacture Part Number",
                    "Manufacturer",
                    "Description",
                    "LCSC Part Number",
                    "Package",
                ]
            )
            for item in loose_items:
                w.writerow(
                    [
                        str(item["quantity"]),
                        item["mpn"],
                        item["manufacturer"],
                        item["description"],
                        item["lcsc"],
                        item["package"],
                    ]
                )

    print(
        f"Generated pos-all ({len(all_rows)}), pos SMD ({len(smd_rows)}), "
        f"JLC CPL ({len(all_rows)}), loose parts ({len(loose_items)}) in {OUT}"
    )


if __name__ == "__main__":
    main()

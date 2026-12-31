# RoastVortex One — Printable Snap-Fit Enclosure for the ESP32-S3 Controller PCB

Two-piece, **100% support-free**, **screw-optional snap-fit** enclosure for the `RoastVortex One`
`66.0 mm × 62.0 mm` controller PCB ([`Source/RoastVortexOne.kicad_pcb`](../Source/RoastVortexOne.kicad_pcb)).

Everything in [`../CAD/enclosure/`](../CAD/enclosure/) is modelled in **OpenSCAD + BOSL2** (`include <BOSL2/std.scad>`)
in the **same coordinate frame as the KiCad 3D export** (PCB bottom face = `Z = 0`, board centre = `X = Y = 0`),
so every port, LED, button and test point is derived from the real measured PCB, not from guesswork.

|                                          Assembled (PCB inside, lid snapped)                                          |                                   Exploded (Base → PCB → Lid)                                   |
| :-------------------------------------------------------------------------------------------------------------------: | :---------------------------------------------------------------------------------------------: |
|      ![RoastVortex One 3D-printed snap-fit enclosure — assembled with PCB inside](../Images/case-assembled.png)       | ![RoastVortex One snap-fit enclosure — exploded base, PCB and lid](../Images/case-exploded.png) |
|                                  **Print Plate (`Base` + `Lid`, both pre-oriented)**                                  |                  **`Base`** (upright) + **`Lid`** (flipped 180°, upside-down)                   |
| ![RoastVortex One enclosure print plate — base and flipped lid on the 3D-printer bed](../Images/case-print-plate.png) |          Same STLs as above — `roastvortex_one_case_base.stl` / `roastvortex_one_case_lid.stl`          |

---

## 1. Files

| File                                                                                                     | Purpose                                                                                 |
| :------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------- |
| [`../CAD/enclosure/roastvortex_one_case.scad`](../CAD/enclosure/roastvortex_one_case.scad)                       | Parametric master model (base, lid, exploded & assembly views)                          |
| [`../CAD/enclosure/make.sh`](../CAD/enclosure/make.sh)                                                   | Builds STLs, runs the bridge + 0 mm³ collision audits, renders `f3d` previews           |
| [`../CAD/enclosure/bridge_audit.py`](../CAD/enclosure/bridge_audit.py)                                   | Fails the build if either half contains a bridged (unsupported) downward-facing surface |
| [`../CAD/enclosure/roastvortex_one_case_base.stl`](../CAD/enclosure/roastvortex_one_case_base.stl)               | Printable base shell (already oriented for the bed)                                     |
| [`../CAD/enclosure/roastvortex_one_case_lid.stl`](../CAD/enclosure/roastvortex_one_case_lid.stl)                 | Printable snap-fit lid (already flipped for the bed)                                    |
| [`../CAD/enclosure/roastvortex_one_case_print_plate.stl`](../CAD/enclosure/roastvortex_one_case_print_plate.stl) | Both parts side-by-side on a `150 × 90 mm` bed footprint                                |
| [`../Images/case-assembled.png`](../Images/case-assembled.png)                                           | `f3d` render of the closed case around the populated PCB                                |
| [`../Images/case-exploded.png`](../Images/case-exploded.png)                                             | `f3d` render of the three-part stack-up                                                 |
| [`../Images/case-print-plate.png`](../Images/case-print-plate.png)                                       | `f3d` render of the two STLs exactly as they sit on the build plate                     |

```bash
# From the repository root
./CAD/enclosure/make.sh
```

Requirements: OpenSCAD with the [BOSL2](https://github.com/BelfrySCAD/BOSL2)
library (`OPENSCADPATH`), KiCad 10 `kicad-cli`, `f3d`, Node.js and Python 3.

---

## 2. Envelope & Key Dimensions (mm)

| Parameter                   |               Value | Notes                                                                                                                                   |
| :-------------------------- | ------------------: | :-------------------------------------------------------------------------------------------------------------------------------------- |
| PCB                         | `66.0 × 62.0 × 1.6` | `R2.0` corners, `H1`–`H4` Ø`3.20` NPTH at `±29.50 / ±27.50`                                                                             |
| Case external footprint     |     `72.40 × 68.40` | `R5.20` corners, `0.8 mm × 45°` top & bottom perimeter chamfers                                                                         |
| PCB → cavity side clearance |              `0.40` | Cavity `66.80 × 62.80`, corner `R2.40`                                                                                                  |
| Wall thickness              |              `2.80` | `1.48` at the base shiplap lip, `1.33` at the lid skirt                                                                                 |
| Floor below PCB             |              `5.60` | `3.60` standoff + `2.00` floor; clears lowest THT lead (`-2.905`) by `0.70`                                                             |
| Lid roof above PCB          |             `14.20` | Interior ceiling `+13.80`, flush outer roof `+15.80`                                                                                    |
| Total closed height         |             `21.40` | `-5.60 … +15.80`                                                                                                                        |
| Tallest internal part       |   `J11` @ `+15.395` | Lid roof sits `0.40` above the green terminal block → true flush top                                                                    |
| Parting plane               |             `+4.80` | Every side connector straddles it → no overhangs in either half                                                                         |
| Shiplap overlap             |              `2.20` | `0.15` radial slip clearance per side                                                                                                   |
| Snap-fit detents            |     `4 × 0.42` deep | `45°` double-bevel beads @ `Z = +5.90`                                                                                                  |
| PCB fasteners               | `4 × M3 × 6` screws | `Ø2.40` **through** thread-forming pilots in the base standoffs (`≈4.4 mm` engagement, `6.0–7.1 mm` screw window); lid is snap-fit only |
| Mass (ABS, 25% gyroid)      |   ~`38 g` / ~`30 g` | Base / lid respectively                                                                                                                 |

---

## 3. Connector & Port Access

Every external interface stays usable **with the lid snapped shut**, so the controller can be
left in the case permanently — the case is a travel shell, not a storage box.

| Port                                     | Edge  | Access provided by the enclosure                                                                                                                                                                                        |
| :--------------------------------------- | :---- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `J1` USB-C (`U6`-protected)              | North | Through-wall U-port **plus** a `45°` beveled external overmold pocket (`12 → 13.8 mm` flare) so moulded cable grips seat fully                                                                                          |
| `J14` SK6812 RGB (3P JST-XH)             | North | Open-top cradle; plug shrouds exit flush with the lid skirt                                                                                                                                                             |
| `LS1` Speaker (2P JST-PH)                | West  | Shared upper bay with `J12`; `0.15 mm` lead-in chamfers                                                                                                                                                                 |
| `J12` I²C AUX (4P JST-PH)                | West  | Same bay as above                                                                                                                                                                                                       |
| `J3` BT / `J4` ET thermocouples          | West  | Deep `10.25 mm` cradle + dedicated **top screwdriver window** (`7.2 × 15.0 mm`) over the `3.50 mm` terminal screws                                                                                                      |
| `J10` SSR (2P JST-XH)                    | South | Wide 4-port bay shared with `J16`                                                                                                                                                                                       |
| `J16` ESC / TACH (4P JST-XH)             | South | Same bay; plug latch fingers clear the lid skirt                                                                                                                                                                        |
| `J11` 24V+/GND/FAN+/FAN− (5.08 mm × 4)   | South | `12.15 mm` tall cradle through the full wall **plus** a `20.6 × 8.0 mm` flared top window; screw heads are recessed `0.40 mm` below the roof line — **fully protected yet reachable with a standard `3 mm` flat blade** |
| `J13` SPI display (8P JST-XH)            | East  | Full-length `23.6 mm` cradle                                                                                                                                                                                            |
| `J15` Touch / I²C (6P JST-XH)            | East  | Full-length `19.5 mm` cradle                                                                                                                                                                                            |
| `J17` CAN bus (2P vertical JST-PH)       | East  | `8.2 × 6.8 mm` flared **top-entry chimney** with internal shroud collar (the header is vertical, so it must be plugged from above)                                                                                      |
| `SW1` RST / `SW2` BOOT                   | Top   | **Print-in-place cantilever button paddles** with living-hinge relief and finger dimples                                                                                                                                |
| `D6` 5V / `D7` 3V3 / `D8` SSR / `D9` FAN | Top   | **Fully enclosed** — no lid opening (status is available in the web UI)                                                                                                                                                 |
| `TP1`–`TP6` test points                  | Top   | **Fully enclosed** — no lid opening; lift the lid off to probe                                                                                                                                                          |
| `H1`–`H4` PCB screws                     | Base  | **`Ø2.40 mm` through-pilots** in the corner standoffs (lead-in at the mouth, deburr at the exit); the lid has **no** corner holes at all                                                                                |

Everything else — the ESP32-S3 module, buck/LDO, ADS1220, Class-D amp, MOSFET, fuses, TVS and all
passives — is **fully enclosed** below the `2.00 mm` roof and inside the `2.80 mm` perimeter wall.

### 3.1 Top openings (deliberately minimal)

Only the openings that are actually needed are cut in the lid — **9 in total**, none of them for
indicators, probes or board screws:

| Opening                        | Qty | Reason                                                       |
| :----------------------------- | :-: | :----------------------------------------------------------- |
| `RST` / `BOOT` button slots    |  2  | Print-in-place cantilever paddles                            |
| `J3` / `J4` screwdriver window |  1  | Reach the two thermocouple terminal screws                   |
| `J11` screwdriver window       |  1  | Reach the four `24 V` / fan terminal screws                  |
| `J17` CAN chimney              |  1  | The CAN header is vertical, so it must be plugged from above |
| ESP32 / power vent louvers     |  4  | `45°` slanted air slots over `U1`, `U5`, `U2`                |

The roof has **no corner holes**: the board is fastened to the _base_, and the lid is retained by the
snap-fit alone. The status LEDs (`D6`–`D9`) and the six test points (`TP1`–`TP6`) also sit behind the
solid roof; open the lid (or use the RoastVortex/roaster UI) when you need them.

---

## 4. Mechanical Design

### 4.1 PCB retention — `4 × M3` screws into the base plastic

The **board is screwed to the base**; the lid is purely snap-fit and is removed by hand to reach the
screws.

1. **Base standoffs**: four tapered bosses (`Ø7.60 → Ø6.30`) under `H1`–`H4` support the board at
   `Z = -0.05 mm`, plus four perimeter support ledges. Each boss is **bored right through** with a
   `Ø2.40 mm` pilot, a `Ø3.40 × 0.45 mm` lead-in at the mouth and a `0.30 × 45°` deburr at the exit,
   sized for **M3 thread-forming (self-tapping) screws in ABS/PC**.
2. **Screws**: `4 × M3 × 6 mm` pan-head, PC/PA thread-forming (e.g. EJOT PT `K30 × 6`, or any
   "M3 for plastic" screw). Driven from above through the PCB's `Ø3.20 mm` NPTH into the pilot:
   head on the board, `≈ 4.4 mm` of thread engagement (≈`1.5 × D`) — ample for a `~40 g` board.
   Tighten **snug only**; the plastic threads strip long before the board does.
3. **Why a through-bore**: a thread-forming screw displaces material rather than cutting a clean chip,
   and in a _blind_ hole that displaced plastic packs into the bottom, so the screw stops short of
   full engagement. Boring through lets the swarf push out the underside, so the screw seats on the
   PCB and the full `4.4 mm` of thread is used. It also means a snapped stub can be punched out from
   below, and it cannot trap moisture.
4. **Length window**: `6.0 … 7.1 mm`. `M3 × 6` leaves the tip `1.15 mm` above the outer floor;
   `M3 × 7` still stays inside (`0.15 mm` margin) and gives `5.4 mm` engagement. Anything longer
   (e.g. `M3 × 8`) will show below the case.
5. **No lid pillars**: because the board is now fastened down, the lid needs no clamping bosses and no
   corner clearance holes — the roof is a plain closed shell, which is also the cleanest top.
6. **Re-opening**: pop the four snap detents, unscrew the four M3s, lift the board. The pilots tolerate
   roughly 20–30 insertions before they should be refreshed with a drop of CA glue or a slightly
   longer screw.

### 4.2 Snap-fit lid

- **Shiplap seam** at `Z = +4.80 mm`: the base grows a `2.20 mm` tall internal lip, the lid drops a
  recessed skirt over it with `0.15 mm` radial clearance — this both **locates** the two halves and
  acts as a dust/light labyrinth.
- **4 snap detents** (`0.42 mm`, `45°` double-bevel beads at `Z = +5.90 mm`) on the free wall zones:
  `+Y` at `x = +14.0` (12 mm wide), `−Y` at `x = +23.2`, `−X` at `y = -20.5`, `+X` at `y = +2.65`.
  Beads are **integrated into the lip**, not into free-standing tongues, so nothing can snap off.
- **Vertical flex-relief slots** flank each latch zone in the lid skirt so the skirt can deflect.
- **Pry slots** at the parting line (`7 × 1.2 mm` fingernail/coin notches) on three sides — the lid
  pops off without tools and without marking the walls.
- Beads are `45°`-ramped on both faces, so they **print in either orientation without supports**.

### 4.3 Bridge-free construction (no floating webs)

The whole case is modelled so **nothing is ever printed across air**:

- **Through M3 pilots, never counterbores.** The four corner screw holes are `Ø2.40 mm` bores that run
  clear through the floor (with a lead-in at the mouth and a deburr at the exit). A vertical bore is
  printed as a plain tube with no unsupported surface, whereas a counterbore would leave a `0.2 mm`
  ceiling web over a `2 mm` pocket — exactly the kind of floating bridge a slicer has to close.
- **The USB-C overmold recess is an open-top notch**, `Z = +0.20 → +7.80 mm`, i.e. it clears both the
  parting plane (`+4.80`) and the top of the base shiplap lip (`+7.00`), so neither half has a
  ceiling over the port.
- **The button plungers are sized to miss the U-slot cut.** Plungers taper `Ø2.55 → Ø2.95 mm`, which
  stays inside the `2 × 1.555 mm` inner edge of the slot legs, so the slot never nicks the plunger and
  cannot leave a small bridged ledge (the original `Ø2.90 → Ø3.80` tower did exactly that).
- **All connector ports straddle the split plane**, so they are open-top U-notches in the base and
  open-bottom arches in the flipped lid; nothing has to bridge a wall opening.
- `CAD/enclosure/bridge_audit.py` enforces this: it scans both print-oriented STLs and **fails the build** if any
  near-horizontal downward-facing facet larger than `0.05 mm²` exists more than `1 mm` above the plate.

### 4.4 Thermal & RF

- `45°` slanted louvers: 6 in the base floor and 4 in the lid roof, over the LDO (`U2`) / buck (`U5`)
  and the ESP32 respectively. Slanted blades never bridge, and they block dropped chaff, screws and
  coffee dust from falling straight onto the electronics.
- The ESP32 PCB antenna sits at the top edge of the board and the lid has **no metal or foil** and
  `≥ 5 mm` of ABS above it, so `2.4 GHz` range is unaffected.

### 4.5 Print orientation

| Part | Orientation on the bed                              | Overhang handling                                                                                                                                                                                      |
| :--- | :-------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Base | **Upright**, outer `-5.60 mm` floor on `Z = 0`      | `0.8 mm × 45°` bed chamfer; through M3 pilots (no counterbores, no bridge webs); connector ports are **open-top U-notches** (no bridges)                                                               |
| Lid  | **Flipped 180°**, outer `+15.80 mm` roof on `Z = 0` | `0.8 mm × 45°` roof chamfer; shrouds and button plungers all grow straight up; connector ports are open-bottom arches; the flared J17 chimney and J11/J3/J4 windows are `prismoid()` flares at `< 45°` |

No supports anywhere. Convert the countersink/chamfer angles only if you change `45°` values —
anything above `50°` will start to droop in ABS.

---

## 5. Recommended Print Settings

| Setting            | Value                                                             |
| :----------------- | :---------------------------------------------------------------- |
| Material           | **ABS** (best heat + chemical resistance), PETG or PLA acceptable |
| Layer height       | `0.20 mm` (`0.16 mm` for a smoother lid top)                      |
| Perimeters / walls | `4` (`1.6 mm`) — reinforces the snap beads and screw bosses       |
| Top / bottom       | `5` / `5` layers                                                  |
| Infill             | `25 %` gyroid                                                     |
| Temperature        | ABS: `250 °C` nozzle / `100 °C` bed, enclosed chamber             |
| Adhesion           | `5 mm` brim (ABS), `3 mm` brim (PETG); no raft                    |
| Post-processing    | Snap the lid on once, open/close 5–10× to seat the detents        |

### Assembly

1. Print both parts and remove the brim. **Do not drill the four `Ø2.40 mm` pilots** — they are
   thread-forming pilots, not clearance holes.
2. Drop the PCB onto the four base standoffs (connectors pointing at their labelled ports).
3. Drive `4 × M3 × 6 mm` PC/PA thread-forming pan-head screws through the PCB's mounting holes into
   the pilots — snug only (≈`0.3 N·m`, easily done by hand with a small driver). The board is now
   positively located in both X/Y and Z.
4. Align the lid by its label edge and press down — the shiplap lip self-centres, then all four
   detents click in. No tools needed to open it again: work a fingernail (or a coin) into a pry slot.

---

## 6. Verification

`CAD/enclosure/make.sh` runs two independent gates on every build.

**Printability (no bridges):** `CAD/enclosure/bridge_audit.py` scans the print-oriented base and lid STLs and
fails if any near-horizontal downward-facing facet above the plate exists:

```
OK   roastvortex_one_case_base.stl: 0 bridge surfaces above the build plate (4408 triangles)
OK   roastvortex_one_case_lid.stl: 0 bridge surfaces above the build plate (11236 triangles)
```

**Assembly (no interference):** the populated `RoastVortexOne.kicad_pcb` 3D mesh is exported
(`kicad-cli pcb export stl --user-origin 187x56mm`) and intersected with both halves via
`CAD/enclosure/cad_collision_check.py`:

```
Base  ∩ PCB = 0.000 mm³
Lid   ∩ PCB = 0.000 mm³
Base  ∩ Lid = 0.000 mm³
```

So all clearances are proven against the real component heights, not estimated: the lid clears
`J11` by `0.405 mm`, `J17` by `0.205 mm`, and the ESP32 module by `9.10 mm`; the base clears the
longest through-hole lead by `0.695 mm`. Re-run both audits after any model or PCB change:

```bash
./CAD/enclosure/make.sh
```

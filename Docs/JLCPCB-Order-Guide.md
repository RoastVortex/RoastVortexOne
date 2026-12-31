# JLCPCB Fabrication & Economic PCBA Order Guide — `RoastVortex One`

This document provides **every field, parameter, file upload, and engineering instruction** required to order the **`RoastVortex One`** (`66.0 mm × 62.0 mm`, `24 VDC` All-in-One SMD ESP32-S3 Roaster Controller) from **[JLCPCB](https://cart.jlcpcb.com/quote)** (both bare PCB fabrication and Economic / Standard Turnkey PCBA assembly).

_(Ordering from PCBWay instead? See **[`PCBWay-Order-Guide.md`](./PCBWay-Order-Guide.md)**.)_

---

## 1. Ready-to-Upload Manufacturing Files (`../Gerbers/`)

All manufacturing deliverables are generated and verified (`0 DRC violations, 0 unconnected nets, 0 schematic parity errors`). If you ever modify the board, regenerate all files with:

```bash
./scripts/export-manufacturing.sh
```

| Upload Step on JLCPCB                                         | File Path to Upload                             | Description                                                                                                                                                                                                                                                          |
| :------------------------------------------------------------ | :---------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1. Gerber & Drill Archive (`.zip`)**                        | **`../Gerbers/RoastVortexOne-gerbers.zip`**         | Contains all 9 Gerber layers (`.gtl`, `.gbl`, `.gts`, `.gbs`, `.gtp`, `.gbp`, `.gto`, `.gbo`, `.gm1`) and separate plated/unplated Excellon drill files (`RoastVortexOne-PTH.drl`, `RoastVortexOne-NPTH.drl`). The drill report is written to `Gerbers/RoastVortexOne-drl.rpt`.  |
| **2. Bill of Materials (`BOM` CSV)**                          | **`../Gerbers/RoastVortexOne-jlcpcb-bom.csv`**      | 51-line Turnkey BOM formatted to JLCPCB's official 4-column template (`Comment`, `Designator`, `Footprint`, `LCSC Part #`). All `DNP` jumpers (`JP1`, `JP2`), test points (`TP1`–`TP6`), fiducials (`FID1`–`FID3`), and mounting holes (`H1`–`H4`) are pre-excluded. |
| **3. Component Placement List (`CPL` CSV)**                   | **`../Gerbers/RoastVortexOne-jlcpcb-cpl.csv`**      | 97-component Pick-and-Place centroid file formatted to JLCPCB's official 7-column template (`Designator,Val,Package,Mid X,Mid Y,Rotation,Layer`). All 97 populated components (`86` SMD + `11` THT) are on the **`Top`** layer.                                      |
| **4. Loose Parts / Cable Housings** _(Optional via LCSC.com)_ | **`../Gerbers/RoastVortexOne-loose-parts-bom.csv`** | Mating `JST-XH` / `JST-PH` cable housings, crimp pins (`SXH-001T-P0.6`), pre-wired `PH2.0` `40×28 mm` `4 Ω 3 W` enclosed cavity speaker (`SPK-4028-4R3W-PH2.0`), and spare screw terminals to add to an **[LCSC.com](https://www.lcsc.com/)** / AliExpress cart.     |

---

## 2. JLCPCB Bare PCB Specification Form (Step-by-Step)

On the **[JLCPCB Instant Quote](https://cart.jlcpcb.com/quote)** page, click **`Add Gerber File`** and upload **`../Gerbers/RoastVortexOne-gerbers.zip`** (JLCPCB auto-detects `66.0 × 62.0 mm` and `2 Layers`). Select the following exact settings:

| JLCPCB Form Parameter            | Exact Selection / Value                                                                  | Why / Engineering Note                                                                                                                                                                                      |
| :------------------------------- | :--------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Base Material**                | **`FR-4`**                                                                               | Standard glass-reinforced epoxy laminate.                                                                                                                                                                   |
| **Layers**                       | **`2`**                                                                                  | `F.Cu` (Top Signal + `/GND` Pour + `24V` Bus) and `B.Cu` (Bottom Signal + Full-Board `/GND` Reference Plane + `24V` Bus).                                                                                   |
| **Dimensions**                   | **`66.0 mm × 62.0 mm`**                                                                  | Auto-detected from `Edge.Cuts` (`R = 2.0 mm` rounded corners, `< 100 × 100 mm` promotional size tier).                                                                                                      |
| **PCB Qty**                      | **`5`** or **`10`**                                                                      | **`10` bare boards costs only `+$3` more than `5`** (`$2` vs `$5`), and you can still assemble just `2` or `5` boards in the PCBA section below!                                                            |
| **Product Type**                 | **`Industrial/Consumer electronics`**                                                    | Standard IPC Class 2 fabrication.                                                                                                                                                                           |
| **Different Design**             | **`1`**                                                                                  | Single design (`RoastVortex One`).                                                                                                                                                                          |
| **Delivery Format**              | **`Single PCB`**                                                                         | JLCPCB automatically adds temporary breakaway assembly rails during Economic PCBA at `$0` extra cost and depanelizes them before shipping.                                                                  |
| **PCB Thickness**                | **`1.6`** (`1.6 mm`)                                                                     | Standard `1.6 mm` thickness for rigid `5.08 mm` screw terminal clamping and USB-C mating.                                                                                                                   |
| **PCB Color**                    | **`Green`** _(or `Matte Black` / `Blue` / `Red` / `Purple`)_                             | All colors are **`+$0.00`** on 2-layer `< 100 × 100 mm` boards (`Green` has the fastest turnaround; `Matte Black` + `ENIG` looks sleekest).                                                                 |
| **Silkscreen**                   | **`White`**                                                                              | High-contrast white legends on `F.SilkS` and `B.SilkS`.                                                                                                                                                     |
| **Surface Finish**               | **`ENIG`** _(Recommended, `+$15`)_ or **`HASL(with lead)`** / **`LeadFree HASL`** (`$0`) | **`ENIG` (Immersion Gold)** gives dead-flat pads for `0.5 mm` pitch `USB-C` (`J1`), `0.65 mm` pitch `TSSOP-16` (`U3` `ADS1220IPWR`), and keeps `TP1`–`TP6` test points and spare bare PCBs oxidation-free.  |
| **Outer Copper Weight**          | **`1 oz`** (`35 µm`)                                                                     | `1 oz Cu` supports the `2.20 mm` dual-layer `24V` / `FAN_OUT` power bus and 6-via `Q1` / 4-via `J11` ground banks (`~9–15 A` capacity, `>10×` the stock `0.81 A` `Mabuchi RS-385SH-2270` motor).            |
| **Via Covering**                 | **`Tented`** (`$0` default)                                                              | All 470+ signal/ground vias are tented with solder mask on top and bottom (`F.Mask` / `B.Mask`).                                                                                                            |
| **Min Via Hole Size/Diameter**   | **`0.3mm/(0.4~0.45mm)`** (`$0` default)                                                  | All vias on `RoastVortex One` are `0.30 mm` drill / `0.60 mm` pad or `0.35 mm` drill / `0.70 mm` pad (`0` micro-vias `< 0.30 mm`).                                                                          |
| **Board Outline Tolerance**      | **`±0.2mm(Regular)`** (`$0` default)                                                     | Standard CNC routing tolerance.                                                                                                                                                                             |
| **Confirm Production File**      | **`No`** _(or `Yes` if you want to inspect gerber panelization)_                         | Optional.                                                                                                                                                                                                   |
| **Remove Order Number**          | **`Specify a location`** (`$0.00` FREE)                                                  | **Select `Specify a location`!** `B.SilkS` already contains the magic **`JLCJLCJLCJLC`** string at `(172.50, 84.10)` on the bottom side so JLCPCB prints the order number there automatically at `$0` cost. |
| **FR4-TG** _(High-Spec Options)_ | **`TG 135`** _(default `$0`)_ or **`TG 155`**                                            | Default is fine; select `TG 155` if you plan heavy hand-rework.                                                                                                                                             |

---

## 3. JLCPCB Assembly (PCBA) Specification Form

Scroll down to the **`PCB Assembly`** toggle on the JLCPCB quote page and switch it **ON**:

| JLCPCB PCBA Parameter       | Exact Selection / Value                   | Why / Engineering Note                                                                                                                                                                                                                    |
| :-------------------------- | :---------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **PCBA Type**               | **`Economic`** (`$8.00` setup fee)        | `RoastVortex One` (`66.0 × 62.0 mm`, single-sided top assembly) qualifies for JLCPCB's lowest-cost **Economic PCBA** tier!                                                                                                                |
| **Assembly Side**           | **`Top Side`**                            | **100% of components (`86` SMD + `11` THT = `97` populated parts) are on the Top (`F.Cu`) side.** Zero bottom-side components.                                                                                                            |
| **PCBA Qty**                | **`2`** or **`5`** _(up to your PCB Qty)_ | You can order `5` or `10` bare PCBs and choose to assemble `2` or `5` of them; the remaining bare PCBs ship in the same box.                                                                                                              |
| **Tooling Holes**           | **`Added by JLCPCB`**                     | JLCPCB adds tooling holes on their temporary breakaway edge rails automatically (`FID1`–`FID3` optical fiducials are also present on the board).                                                                                          |
| **Confirm Parts Placement** | **`Yes`** (`Recommended`)                 | Enables JLCPCB's interactive **DFM / 3D Component Placement Preview** after BOM/CPL upload so you can visually verify IC Pin-1 dots (`U1`–`U10`), diode cathode bars (`D1`–`D3`, `D6`–`D9`), and connector orientations before soldering. |

### Step 3.1. Upload `BOM` & `CPL` Files

1. Click **`Add BOM File`** → Upload **`../Gerbers/RoastVortexOne-jlcpcb-bom.csv`**.
2. Click **`Add CPL File`** → Upload **`../Gerbers/RoastVortexOne-jlcpcb-cpl.csv`**.
3. Click **`Process BOM and CPL`**.

### Step 3.2. Verify Component Rotations in JLCPCB's Interactive DFM Preview

Because JLCPCB's pick-and-place tape-and-reel orientations occasionally differ by `90°` or `180°` from standard KiCad IPC-7351 footprints on specific LCSC reels, check the following components on the **DFM Preview screen** against **`../Images/pcb-top.png`** (and click `Rotate` in JLCPCB's preview if any red Pin-1 dot doesn't match the silkscreen):

| Designator           | Component (`LCSC Part #`)                        | CPL Rotation | Required Orientation on Board (`Top View`, matching `../Images/pcb-top.png`)                                                                                                |
| :------------------- | :----------------------------------------------- | :----------: | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **`U1`**             | `ESP32-S3-WROOM-1-N16R8` (`C2913202`)            |    `0.0°`    | **PCB antenna faces UP (North / Top edge)** overhanging the top copper-keepout zone; **Pin 1 (`▲` mark) is at Top-Left** of `U1`.                                           |
| **`J1`**             | `USB-C 16P` (`C2765186`)                         |   `180.0°`   | **USB-C plug opening faces UP (North / Top-Left edge)**; 16 gull-wing SMD pins face DOWN (South).                                                                           |
| **`U2`**             | `AZ1117CH-3.3TRG1` (`C92102`, `SOT-223`)         |   `270.0°`   | **Large heatsink tab (`VOUT`) faces UP (North toward `U1`)**; 3 leads (`1=GND` left, `2=VOUT` mid, `3=VIN` right) face DOWN (South); **Pin 1 (`▲`) is at Bottom-Left**.     |
| **`U3`**             | `ADS1220IPWR` (`C48263`, `TSSOP-16`)             |   `180.0°`   | Vertical on left side; **Pin 1 (`▲` silkscreen mark) is at Top-Right** (`Pins 1–8` on right side top-to-bottom; `Pins 9–16` on left side bottom-to-top).                    |
| **`U4`**             | `SN65HVD230DR` (`C12084`, `SOIC-8`)              |   `180.0°`   | Horizontal at top-right; **Pin 1 (`▲` silkscreen mark) is at Top-Right** (`Pins 1–4` on top row right-to-left; `Pins 5–8` on bottom row left-to-right).                     |
| **`U5`**             | `LMR51430XDDCR` (`C5185863`, `SOT-23-6`)         |   `270.0°`   | **Pin 1 (`▲` silkscreen mark) is at Top-Left** (`Pins 1–3` on left side top-to-bottom; `Pins 4–6` on right side bottom-to-top).                                             |
| **`U6`**             | `USBLC6-2SC6` (`C7519`, `SOT-23-6`)              |   `270.0°`   | **Pin 1 (`▲` silkscreen mark) is at Top-Left** (`Pins 1–3` on left side top-to-bottom; `Pins 4–6` on right side bottom-to-top).                                             |
| **`U7`**             | `NS4168` (`C910588`, `ESOP-8-EP`)                |   `270.0°`   | **Pin 1 (`▲` silkscreen mark) is at Top-Left** (`Pins 1–4` on left side top-to-bottom; `Pins 5–8` on right side bottom-to-top; thermal `EP` Pad 9 on underside).            |
| **`U8, U9, U10`**    | `SN74AHCT1G125DBVR` (`C7484`, `SOT-23-5`)        |   `180.0°`   | **Pin 1 (`▲` silkscreen mark) is at Top-Left** (`3` pins `1, 2, 3` on left side top-to-bottom; `2` pins `4, 5` on right side bottom-to-top).                                |
| **`Q1`**             | `AOD4184A` (`C99124`, `TO-252 / DPAK`)           |   `90.0°`    | **Large Drain tab (`Pad 2`) faces UP (North)**; **Gate (`Pad 1`, Bottom-Left)** and **Source (`Pad 3`, Bottom-Right)** legs face DOWN (South).                              |
| **`D1, D2, D3`**     | `SS34` Schottky (`C8678`, `SMA`)                 |    `0.0°`    | **`-` (Cathode white stripe/band) faces LEFT (`West`, toward `Pad 1` `                                                                                                      | ` silkscreen bar)**; **`+` (Anode) faces RIGHT (`East`)**. |
| **`D6, D7, D8, D9`** | `0805` Status LEDs (`G / Y / R / W`)             |    `0.0°`    | **`-` (Negative / `GND` / Cathode stripe) faces LEFT (`West`, `Pad 1` inside `[` silkscreen bracket)**; **`+` (Positive / Voltage / Anode) faces RIGHT (`East`, `Pad 2`)**. |
| **`D4, D10, D11`**   | `SMBJ28CA` & `PESD5V0S1BA` TVS Diodes            |    `Any`     | **Non-polarized (Bidirectional `CA`/`BA` TVS diodes)** — `0°`/`180°` or `90°`/`270°` are electrically identical.                                                            |
| **`SW1, SW2`**       | `TS-1187A-B-A-B` (`C318884`)                     |   `90.0°`    | 4 gull-wing SMD leads extend **TOP (North) and BOTTOM (South)**.                                                                                                            |
| **`LS1`**            | Left-edge `2P JST-PH` (`SPKR`, `C173752`)        |   `90.0°`    | Mating opening faces **OUTWARD to the LEFT (West)** (`Pin 1` Top, `Pin 2` Bottom).                                                                                          |
| **`J12`**            | Left-edge `4P JST-PH` (`I2C AUX`, `C157926`)     |   `270.0°`   | Mating opening faces **OUTWARD to the LEFT (West)** (`Pin 1` Top, `Pin 4` Bottom).                                                                                          |
| **`J3, J4`**         | Left-edge `3.50 mm` Terminals (`C474892`)        |   `270.0°`   | Wire openings face **OUTWARD to the LEFT (West)**; `J3` and `J4` interlock on a continuous `3.50 mm` pitch grid.                                                            |
| **`J14`**            | Top-edge `3P JST-XH` (`SK6812`, `C157928`)       |    `0.0°`    | Mating opening faces **OUTWARD to the TOP (North)** (`Pin 1` Right, `Pin 3` Left).                                                                                          |
| **`J10, J16`**       | Bottom-edge `2P / 4P JST-XH` (`SSR`, `ESC`)      |   `180.0°`   | Mating openings face **OUTWARD to the BOTTOM (South)** (`Pin 1` Left).                                                                                                      |
| **`J11`**            | Bottom-edge `5.08 mm` Terminal (`C42377749`)     |    `0.0°`    | Wire openings face **OUTWARD to the BOTTOM (South)** (`Pin 1` `24V+` Left, `Pin 4` `FAN-` Right).                                                                           |
| **`J15, J13`**       | Right-edge `6P / 8P JST-XH` (`Touch`, `Display`) |   `270.0°`   | Mating openings face **OUTWARD to the RIGHT (East)** (`Pin 1` Bottom, `Pin 6/8` Top).                                                                                       |
| **`J17`**            | Right-edge `2P JST-PH` (`CAN BUS`, `C131337`)    |   `180.0°`   | Vertical shroud (`B2B-PH-K-S`); **Pin 1 (`CANH`, square pad) is on the LEFT (inner)**, **Pin 2 (`CANL`) is on the RIGHT (outer)**, shroud key slot faces UP (North).        |

---

## 4. Optional Cost-Saving Tip: Self-Soldering the `11` Through-Hole Connectors

If you want to save `~$10–$15` in manual wave/hand-soldering labor (and any extended THT feeder charges) on JLCPCB:

- On the JLCPCB BOM review screen, you can toggle **`Do Not Place`** on the `8` `JST-XH` / `JST-PH` headers (`J10`, `J12`–`J17`, `LS1`) and `3` screw terminals (`J3`, `J4`, `J11`), and instead click **`Add to LCSC Cart`** (or upload **`../Gerbers/RoastVortexOne-loose-parts-bom.csv`** on LCSC) to buy the loose connectors for `~$1.45 / board` and hand-solder those 41 large through-hole pins yourself in ~3 minutes per board.
- Leaving all `86` SMD parts (`U1`–`U10`, `Q1`, `J1` USB-C, `0805` passives/LEDs, `SW1`–`SW2`) selected gives you a 100% factory-reflowed SMD board at the lowest possible price.

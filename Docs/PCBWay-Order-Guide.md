# PCBWay Fabrication & Turnkey PCBA Order Guide — `RoastVortex One`

This document provides **every field, parameter, file upload, and engineering instruction** required to order the **`RoastVortex One`** (`66.0 mm × 62.0 mm`, `24 VDC` All-in-One SMD ESP32-S3 Roaster Controller) from **[PCBWay](https://www.pcbway.com/)** (both bare PCB fabrication and Full Turnkey PCBA assembly).

_(Ordering from JLCPCB instead? See **[`JLCPCB-Order-Guide.md`](./JLCPCB-Order-Guide.md)**.)_

---

## 1. Ready-to-Upload Manufacturing Files (`../Gerbers/`)

All manufacturing deliverables are generated and verified (`0 DRC violations, 0 unconnected nets, 0 schematic parity errors`). If you ever modify the board, regenerate all files with:

```bash
./scripts/export-manufacturing.sh
```

| Upload Step on PCBWay                                                               | File Path to Upload                                                                                  | Description                                                                                                                                                                                                                                                                                                  |
| :---------------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **1. Gerber & Drill Archive (`.zip`)**                                              | **`../Gerbers/RoastVortexOne-gerbers.zip`**                                                              | Contains all 9 Gerber layers (`.gtl`, `.gbl`, `.gts`, `.gbs`, `.gtp`, `.gbp`, `.gto`, `.gbo`, `.gm1`) and separate plated/unplated Excellon drill files (`RoastVortexOne-PTH.drl`, `RoastVortexOne-NPTH.drl`). The drill report is written to `Gerbers/RoastVortexOne-drl.rpt`.                                          |
| **2. Bill of Materials (BOM CSV)**                                                  | **`../Gerbers/RoastVortexOne-pcbway-bom.csv`**                                                           | Grouped 54-line BOM (`51` populated lines + `2` loose lines + `1` DNP PCB-features line) formatted to PCBWay's official column template (`Item #`, `Designator`, `Qty`, `Manufacturer`, `Mfg Part #`, `Description / Value`, `Package`, `Type`, `Supplier`, `Supplier Part #`, `Your Instructions / Notes`). |
| **3. Centroid / Pick-and-Place (POS CSV)**                                          | **`../Gerbers/RoastVortexOne-pos.csv`** _(SMD)_ or **`../Gerbers/RoastVortexOne-pos-all.csv`** _(SMD + THT)_ | Component placement centroids (`Ref,Val,Package,PosX,PosY,Rot,Side` in `mm`). All components are mounted on the **Top (`front`)** side only.                                                                                                                                                                 |
| **4. Engineering Reference PDFs / 3D Renders** _(Optional attachment on PCBA page)_ | **`./RoastVortexOne-Schematic.pdf`**<br>**`../Images/pcb-top.png`**<br>**`../Images/pcb-top-bare.png`**  | Full schematic PDF, raytraced top-side 3D assembly preview, and bare-board copper/silkscreen preview showing component polarity and connector orientation.                                                                                                                                                   |

---

## 2. PCBWay Bare PCB Specification Form (Step-by-Step)

On the **[PCBWay Instant Quote](https://www.pcbway.com/orderonline.aspx)** page, upload **`../Gerbers/RoastVortexOne-gerbers.zip`** (PCBWay will auto-detect dimensions and layers) and verify/select the following exact settings:

| PCBWay Form Parameter         | Exact Selection / Value                                      | Why / Engineering Note                                                                                                                                                                                                                                   |
| :---------------------------- | :----------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Board Type**                | **`Single pieces`**                                          | Standard single-board prototyping (or select `Panel by PCBWay` if ordering `≥ 20` units).                                                                                                                                                                |
| **Different Design in Panel** | **`1`**                                                      | Single design (`RoastVortex One`).                                                                                                                                                                                                                       |
| **Size (Single)**             | **`66.0 × 62.0 mm`**                                         | Exact `Edge.Cuts` outline (`x = 154.0..220.0 mm`, `y = 25.0..87.0 mm`) with `R = 2.0 mm` rounded corners, 4 corner `M3` mounting holes (`59.0 × 55.0 mm` centers), and 3 top-side `1.0 mm` SMT fiducials (`FID1`–`FID3`).                                |
| **Quantity**                  | **`5`** _(or desired batch size)_                            | Minimum PCBWay prototype batch is `5 pcs`.                                                                                                                                                                                                               |
| **Layers**                    | **`2 Layers`**                                               | `F.Cu` (Top Signal + `/GND` Pour + `24V` Bus) and `B.Cu` (Bottom Signal + Full-Board `/GND` Reference Plane + `24V` Bus).                                                                                                                                |
| **Material**                  | **`FR-4`**                                                   | Standard glass-reinforced epoxy laminate.                                                                                                                                                                                                                |
| **FR4-TG**                    | **`TG 150-160`** _(or default `TG 130-140`)_                 | `TG 150-160` recommended for roaster enclosure thermal environments and lead-free rework durability.                                                                                                                                                     |
| **Thickness**                 | **`1.6 mm`**                                                 | Standard `1.6 mm` board thickness for rigid `5.08 mm` screw terminal clamping and USB-C mating.                                                                                                                                                          |
| **Min Track / Spacing**       | **`6/6 mil`** (`0.15 / 0.15 mm`)                             | Standard tier (no extra cost). Actual minimum track width on board is `0.25 mm` (`9.84 mil`) and minimum clearance is `0.20 mm` (`7.87 mil`).                                                                                                            |
| **Min Hole Size**             | **`0.3 mm`**                                                 | **Standard `0.3 mm` tier (no extra cost):** All vias on `RoastVortex One` use `0.30 mm` drill / `0.60 mm` pad (`U1` thermal pad + signal/`/GND` vias) or `0.35 mm` drill / `0.70 mm` pad (high-current `Q1`/`J11` ground banks). Zero `< 0.30 mm` holes! |
| **Solder Mask**               | **`Green`** _(or `Matte Black` / `Blue`)_                    | Standard `Green` has the fastest turnaround and highest silkscreen/inspection contrast.                                                                                                                                                                  |
| **Silkscreen**                | **`White`**                                                  | High-contrast white legends on `F.SilkS` and `B.SilkS`.                                                                                                                                                                                                  |
| **Edge Connector**            | **`No`**                                                     | No gold-finger card-edge connector.                                                                                                                                                                                                                      |
| **Surface Finish**            | **`Immersion Gold (ENIG)`** _(or `HASL with lead`)_          | **Recommended: `Immersion Gold (ENIG)`** for dead-flat coplanarity under the `0.65 mm` pitch `TSSOP-16` (`U3` `ADS1220IPWR`), `16-pin USB-C` (`J1`), `SOT-23-6` (`U5`, `U6`), `SOT-23-5` (`U8`–`U10`), and `ESP32-S3-WROOM-1-N16R8` (`U1`) pads.         |
| **Via Process**               | **`Tenting vias`**                                           | Vias are tented with solder mask on top and bottom (`F.Mask` / `B.Mask`) to prevent accidental shorting.                                                                                                                                                 |
| **Finished Copper**           | **`1 oz Cu`** _(or **`2 oz Cu`** for heavy `>15 A` blowers)_ | `1 oz Cu` (`35 µm`) supports the `2.20 mm` dual-layer `24V` / `FAN_OUT` power bus and 6-via `Q1` / 4-via `J11` ground banks (`~9–15 A` capacity, `>10×` the stock `0.81 A` `Mabuchi RS-385SH-2270` motor).                                               |
| **Remove Product No.**        | **`Specify a location`**                                     | `B.SilkS` includes both the official PCBWay **`WWYY-XXXXXX`** placeholder at `(172.5, 82.3)` and JLCPCB **`JLCJLCJLCJLC`** placeholder at `(172.5, 84.1)` so either fabricator prints their serial number on the back side automatically.                |

---

## 3. PCBWay Turnkey Assembly (PCBA) Specification Form

Scroll down to the **`Assembly Service`** section on the PCBWay quote page and check **`Check to add Assembly service`**:

| PCBA Form Parameter                       | Exact Selection / Value                                                                               | Why / Engineering Note                                                                                                                                                                                                                                                                                                                    |
| :---------------------------------------- | :---------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **PCBA Type**                             | **`Turnkey`**                                                                                         | PCBWay sources all components via LCSC / DigiKey / Mouser using `RoastVortexOne-pcbway-bom.csv`.                                                                                                                                                                                                                                              |
| **Board Type**                            | **`Single pieces`** _(or `Panel by PCBWay` if requested by PCBWay for automated SMT rails)_           | Three `1.0 mm` top-side optical fiducials (`FID1`–`FID3`) are placed in an L-triangle (`(155.5, 78.5)`, `(206.7, 79.35)`, `(163.3, 34.8)`) on `F.Cu` / `F.Mask`.                                                                                                                                                                          |
| **Assembly Side**                         | **`Top Side`** _(Single-Sided Assembly)_                                                              | **100% of components (`86` SMD + `11` THT = `97` populated parts) are mounted on the Top (`F.Cu`) side.** There are **zero** components on the bottom side.                                                                                                                                                                               |
| **Quantity (Assembly)**                   | **`2` to `5`** _(matches your desired assembled count)_                                               | You can order `5` bare PCBs and have PCBWay assemble `2` or `5` of them.                                                                                                                                                                                                                                                                  |
| **Unique Parts (BOM Lines)**              | **`51` populated lines + `2` loose lines + `1` DNP line** (`41` SMD + `10` THT + `2` Loose + `1` DNP) | Matches `../Gerbers/RoastVortexOne-pcbway-bom.csv` (and `../Gerbers/RoastVortexOne-jlcpcb-bom.csv` for JLCPCB).                                                                                                                                                                                                                                   |
| **Total SMT Parts per Board**             | **`86`**                                                                                              | `U1` (`ESP32-S3-WROOM-1-N16R8`), `U2` (`AZ1117CH-3.3TRG1`), `U3` (`ADS1220IPWR`), `U4` (`SN65HVD230DR`), `U5` (`LMR51430XDDCR`), `U6` (`USBLC6-2SC6`), `U7` (`NS4168`), `U8`–`U10` (`3× SN74AHCT1G125DBVR`), `L1` (`10µH`), `Q1` (`AOD4184A`), `F1`/`F2`, `10` diodes/LEDs, `J1` (USB-C), `SW1`–`SW2`, `21` MLCCs, `38` `0805` resistors. |
| **Total Thru-Hole (PTH) Parts per Board** | **`11`** (`41` soldered THT pins + `4` slotted USB-C shield tabs)                                     | `LS1` (`2P 2.00 mm JST-PH`), `J12` (`4P 2.00 mm JST-PH`), `J17` (`2P 2.00 mm Vertical JST-PH CAN`), `J3`/`J4` (`2 × 3.50 mm` screw terminals), `J11` (`1 × 5.08 mm` 4-pin screw terminal), `J10`/`J13`/`J14`/`J15`/`J16` (`5 ×` right-angle `2.50 mm JST-XH` headers). _(Zero electrolytic THT capacitors!)_                              |
| **BGA / QFN Pitch `< 0.5 mm`**            | **`0`**                                                                                               | No fine-pitch BGAs; `U3` (`ADS1220IPWR`) is `0.65 mm` pitch `TSSOP-16` and `J1` (`USB4105-GF-A` 16-pin USB-C) has `0.5 mm` pitch gull-wing leads.                                                                                                                                                                                         |

---

## 4. Special Assembly Instructions (Copy-Paste into PCBWay "Other Special Requirements" Box)

Copy and paste the following notes into the **"Detailed information of assembly / Special Requirements"** box when submitting the order:

```text
1. SINGLE-SIDED TOP ASSEMBLY ONLY: All 86 SMD and 11 THT components are mounted on the TOP (Front / F.Cu) side.
2. U1 (ESP32-S3-WROOM-1-N16R8): Mount at top edge with the PCB antenna overhanging the top copper-keepout zone (Pin 1 at top-left of U1 footprint).
3. J1 (USB4105-GF-A 16P USB-C): Mount at TOP-LEFT edge with USB-C mouth facing OUTWARD (UP / North) and SMD leads facing INWARD (DOWN / South).
4. U3 (ADS1220IPWR TSSOP-16), U4 (SN65HVD230DR SOIC-8), U5 (LMR51430 SOT-23-6), U6 (USBLC6 SOT-23-6), U7 (NS4168 ESOP-8-EP), U8/U9/U10 (SN74AHCT1G125 SOT-23-5): Observe Pin 1 orientation dot/chamfer on F.SilkS / F.Fab.
5. LS1 (S2B-PH-K-S 2P 2.00mm Right-Angle JST-PH Speaker Header, LCSC C173752) & J12 (S4B-PH-K-S 4P 2.00mm I2C Header, LCSC C157926): Mount on LEFT edge with mating openings facing LEFT. Ship the pre-wired PH2.0 40x28mm 4-Ohm 3W enclosed cavity speaker (BOM Line #52 EXT_SPK, SPK-4028-4R3W-PH2.0) loose in the bag.
6. RIGHT-ANGLE JST-XH HEADERS (S*B-XH-A, 2.50mm): All 5 headers mount with their mating pin openings facing OUTWARD over the nearest board edge:
   - J14 (3P SK6812): Top edge (mating opening faces UP).
   - J10 (2P SSR) & J16 (4P ESC + TACH): Bottom edge (mating openings face DOWN).
   - J15 (6P Touch) & J13 (8P IPS Display): Right edge (mating openings face RIGHT).
7. J3, J4 (3.50mm Pitch 2P Interlocking Screw Terminals, KF350-3.5-2P, LCSC C474892): Dovetail-interlock J3 and J4 together on the continuous 3.50mm grid along the LEFT board edge with wire openings facing LEFT. J11 (5.08mm Pitch 4P Screw Terminal): Mount along BOTTOM board edge with wire openings facing DOWN.
8. POLARIZED DIODES & LEDS:
   - D1, D2, D3 (SS34 SMA): Align cathode band with the bar mark on F.SilkS.
   - D4 (SMBJ28CA SMB) & D10, D11 (PESD5V0S1BA,115 SOD-323): Bidirectional TVS/ESD diodes (symmetric polarity).
   - D6 (Green 0805 LED), D7 (Yellow 0805 LED), D8 (Red 0805 LED), D9 (White 0805 LED): Cathode is Pad 1 (marked by K / open bracket on F.SilkS).
9. JP1 (SolderJumper), TP1-TP6 (1.0mm SMD Test Points), FID1-FID3 (Fiducials), H1-H4 (3.2mm NPTH M3 Mounting Holes): DO NOT POPULATE (DNP).
10. LOOSE SPEAKER, DISPLAY & EXTRA TERMINALS (#52 EXT_SPK, #53 EXT_DISP, #42 J3/J4, #43 J11): Ship 2x pre-wired PH2.0 enclosed cavity speakers (#52 EXT_SPK) and 1x MSP3526 3.5in IPS display (#53 EXT_DISP) loose in bag, plus overage terminals (+5 extra 2P 3.50mm terminals on #42, +5 extra 4P 5.08mm terminals on #43).
```

---

## 5. Loose Parts & Extra Tinkering Components (`../Gerbers/RoastVortexOne-loose-parts-bom.csv`)

All loose mating `JST-XH` cable housings/crimps, the pre-wired `PH2.0` enclosed speaker, and spare tinkering parts are listed in **`../Gerbers/RoastVortexOne-loose-parts-bom.csv`** (and the pre-wired `PH2.0` speaker is also included directly on Line `#52 EXT_SPK` of `RoastVortexOne-pcbway-bom.csv` as `Loose (Do Not Mount)`):

| Loose Item | Designator |  Qty  | Manufacturer & Part #                | Package / Footprint          |        LCSC Part #        | Purpose / Notes                                                               |
| :--------: | :--------: | :---: | :----------------------------------- | :--------------------------- | :-----------------------: | :---------------------------------------------------------------------------- |
|  **`1`**   |   `EXT1`   | `100` | JST **`SXH-001T-P0.6`**              | `Crimp_Terminal_JST-XH`      |       **`C157941`**       | Female crimp contacts (`22–28 AWG`) for all `XHP-*` plugs below               |
|  **`2`**   |   `EXT2`   | `10`  | JST **`XHP-2`**                      | `JST-XH_Housing_2P`          |       **`C157933`**       | Mating 2-Pin `JST-XH` female plug for **`J10` (`SSR`)**                       |
|  **`3`**   |   `EXT3`   | `15`  | JST **`XHP-3`**                      | `JST-XH_Housing_3P`          |       **`C157934`**       | Mating 3-Pin `JST-XH` female plug for **`J14` (`SK6812`)**                    |
|  **`4`**   |   `EXT4`   | `10`  | JST **`XHP-4`**                      | `JST-XH_Housing_4P`          |       **`C157935`**       | Mating 4-Pin `JST-XH` female plug for **`J16` (`ESC / TACH`)**                |
|  **`5`**   |   `EXT5`   | `10`  | JST **`XHP-6`**                      | `JST-XH_Housing_6P`          |       **`C157937`**       | Mating 6-Pin `JST-XH` female plug for **`J15` (`Touch / I2C0`)**              |
|  **`6`**   |   `EXT6`   | `10`  | JST **`XHP-8`**                      | `JST-XH_Housing_8P`          |       **`C157939`**       | Mating 8-Pin `JST-XH` female plug for **`J13` (`SPI IPS Display`)**           |
|  **`7`**   |   `EXT7`   |  `5`  | Kefa **`KF350-3.5-2P`**              | `TerminalBlock_1x02_P3.50mm` |       **`C474892`**       | Spare 2-Pin `3.50 mm` screw terminal blocks (`300V 10A`, matches #42 `J3/J4`) |
|  **`8`**   |   `EXT8`   |  `5`  | Kangnex **`WJ500V-5.08-04P-14-00A`** | `TerminalBlock_1x04_P5.08mm` |      **`C42377749`**      | Spare 4-Pin `5.08 mm` screw terminal blocks (`300V 15A`, matches #43 `J11`)   |
|  **`9`**   |   `EXT9`   |  `5`  | Littelfuse **`0154010.DR`**          | **`FUSE-SMD_L9.7-W5.0`**     |       **`C134672`**       | `10A` `125V` `OMNI-BLOK` SMD Fuse & Holder Assembly (`9.7 × 5.0 mm`)          |
|  **`10`**  |  `EXT10`   |  `2`  | XUNPU **`SPK-4028-4R3W-PH2.0`**      | `Loose_Part_PH2.0`           | **`SPK-4028-4R3W-PH2.0`** | `2×` Pre-wired `40×28 mm` `4 Ω / 3 W` enclosed cavity speakers (`PH2.0-2P`)   |

---

## 6. Drill & Hole Summary (`../Gerbers/RoastVortexOne-drl.rpt`)

| Drill File                |        Type         | Tool | Diameter (`mm`) | Diameter (`in`) |     Count     | Usage on PCB                                                                                       |
| :------------------------ | :-----------------: | :--: | :-------------: | :-------------: | :-----------: | :------------------------------------------------------------------------------------------------- |
| **`RoastVortexOne-PTH.drl`**  |   Plated (`PTH`)    | `T1` |   `0.300 mm`    |    `0.0118"`    |     `423`     | Signal, power, and `/GND` stitching vias + `U1` (`9×`) thermal pad vias                            |
| **`RoastVortexOne-PTH.drl`**  |   Plated (`PTH`)    | `T2` |   `0.300 mm`    |    `0.0118"`    |     `12`      | `U1` (`ESP32-S3-WROOM-1-N16R8`) footprint thermal pad holes                                        |
| **`RoastVortexOne-PTH.drl`**  |   Plated (`PTH`)    | `T3` |   `0.350 mm`    |    `0.0138"`    |     `53`      | High-current power/thermal via banks (`+24V`, `/BUCK_VIN`, `/VCC`, `/+3V3`, `Q1`, `U2`, `J11`)     |
| **`RoastVortexOne-PTH.drl`**  |   Plated (`PTH`)    | `T4` |   `0.600 mm`    |    `0.0236"`    | `4` _(slots)_ | `J1` (`USB4105-GF-A` USB-C receptacle) 4 slotted metallic shield tabs                              |
| **`RoastVortexOne-PTH.drl`**  |   Plated (`PTH`)    | `T5` |   `0.750 mm`    |    `0.0295"`    |      `6`      | `LS1` (`2P`) & `J12` (`4P`) `2.00 mm` `S*B-PH-K-S` `JST-PH` headers                                |
| **`RoastVortexOne-PTH.drl`**  |   Plated (`PTH`)    | `T6` |   `0.950 mm`    |    `0.0374"`    |     `21`      | `J10` (`2P`), `J14` (`3P`), `J16` (`4P`), `J15` (`4` inner), `J13` (`8P`) `S*B-XH-A` JST-XH pins   |
| **`RoastVortexOne-PTH.drl`**  |   Plated (`PTH`)    | `T7` |   `1.000 mm`    |    `0.0394"`    |      `2`      | `J15` outer mechanical retention pins (`2`)                                                        |
| **`RoastVortexOne-PTH.drl`**  |   Plated (`PTH`)    | `T8` |   `1.200 mm`    |    `0.0472"`    |      `4`      | `J3` (`2P`) & `J4` (`2P`) `3.50 mm` pitch thermocouple screw terminals                             |
| **`RoastVortexOne-PTH.drl`**  |   Plated (`PTH`)    | `T9` |   `1.300 mm`    |    `0.0512"`    |      `4`      | `J11` (`4P`) `5.08 mm` pitch `24V`/fan power screw terminal                                        |
| **`RoastVortexOne-NPTH.drl`** | Non-Plated (`NPTH`) | `T1` |   `0.650 mm`    |    `0.0256"`    |      `2`      | `J1` (`USB4105-GF-A` USB-C receptacle) plastic alignment bosses                                    |
| **`RoastVortexOne-NPTH.drl`** | Non-Plated (`NPTH`) | `T2` |   `3.200 mm`    |    `0.1260"`    |      `4`      | `H1`, `H2`, `H3`, `H4` corner `M3` mounting holes (`3.50 mm` from edges, `59.0 × 55.0 mm` centers) |

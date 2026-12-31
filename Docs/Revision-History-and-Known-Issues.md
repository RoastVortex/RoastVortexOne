# RoastVortex One — Revision History, Known Issues & v1.1+ Improvements

This document tracks known hardware issues on **`RoastVortex One`**, the
design/field timeline (see [`Milestones.md`](./Milestones.md)) and hardware
improvements identified after sending the board to production.

---

## 0. `v1.0` Known Issues / Errata

1. **CAN transceiver fault tolerance (`U4`, `J17`):** `SN65HVD230DR` `CANH`/`CANL`
   pins are rated only `-7 V … +16 V`. A sustained `24 V` short on the CAN
   harness can damage `U4` and back-feed the `+3.3 V` rail. See Section 1 for
   the drop-in `SN65HVD233DR` / `TCAN337GDR` rework option. Do not route `24 V`
   on `J17`.
2. **`F2` branch current limit:** `J11` Pin 3 (`FAN+`) is protected by `F2`
   (`mSMD110-33V`, `1.1 A` hold / `2.2 A` trip). For a high-current brushless
   ESC, supply power from `J11` Pin 1 (`+24V IN`) / Pin 2 (`GND`), not through
   `F2`.
3. **`J16` tach input is 3.3 V only:** `FAN_TACH_IN` (`J16` Pin 4) goes to
   `GPIO 47` with a `10 kΩ` pull-up to `+3V3` (`R40`). Do not feed a `5 V`
   tach signal directly.
4. **Silkscreen/order-guide note:** Some early order-guide revisions listed
   `J10`, `J13`, `J14`, `J15`, `J16` pin orders differently from the final PCB.
   The **PCB netlist and bottom silkscreen (`B.SilkS`)** are authoritative; see
   [`Pinout.md`](./Pinout.md).
5. **Component count:** The assembled board has `97` populated parts
   (`86` SMD + `11` through-hole connectors) plus `JP1`, `JP2`, `TP1`–`TP6`,
   `FID1`–`FID3` and `H1`–`H4` as non-populated PCB features.

---

## 1. CAN Bus `24V` Overvoltage & Spike Hardening (`U4` & `J17`)

- **Background / Issue in `v1.0`:**
  - `RoastVortex One` uses the **`TI SN65HVD230DR`** (`SOIC-8`, LCSC `C12084`) `3.3V` CAN transceiver, whose `CANH` and `CANL` bus pins have a DC fault rating of **`-7 V to +16 V`** (and transient pulse rating up to `±25 V`).
  - **Cascading `+3.3V` Rail Back-Feed Risk:** If a sustained `24 V DC` wire short or `>25 V` high-energy surge hits `CANH`/`CANL` (the exact failure mode seen on Cartographer v1–v3 and Voron toolhead boards), `SN65HVD230DR`'s internal upper ESD/output structure breaks down into **`Pin 3 (`+3.3 V` `VCC`)`** and **`Pins 1 & 4 (`CAN_TX`/`CAN_RX`)`**. Because the `+3.3 V` LDO (`U2`) cannot sink reverse current, `24 V` back-feeds the `+3.3 V` rail and `GPIO 38`/`GPIO 44`, which can destroy **`U1` (`ESP32-S3`)** and **`U3` (`ADS1220`)** alongside `U4`.
- **Action for `v1.1` (and Drop-In Rework Option on `v1.0` Boards):**
  - **1.1 (Drop-In BOM Swap — No PCB Change Needed):** Replace `U4` (`SN65HVD230DR`, `C12084`) with **`TI SN65HVD233DR`** (`SOIC-8`, LCSC **`C61643`**) or **`TI TCAN337GDR`** (`LCSC C191004`). `SN65HVD233DR` is 100% pin-compatible (`Pin 5 LBK` has an internal pull-down so leaving it floating/NC selects Normal Mode, and `Pin 8 RS` tied directly to `GND` selects `1 Mbps` High-Speed Mode) and upgrades `CANH`/`CANL` to **`±36 V` continuous DC bus-fault protection** (`-36 V to +36 V`), blocking `24 V` from ever back-feeding into `Pin 3 (+3.3 V)`.
  - **1.2 (Dedicated CAN TVS Diode on PCB in `v1.1`):** Add a dual `SOT-23` CAN bus TVS diode (**`NUP2105L` / `PESD2CAN`**, LCSC **`C15847`**, `24 V` standoff, `27.5 V` breakdown) directly across `J17` (`CANH` and `CANL` to `GND`) to clamp inductive harness spikes before they reach `U4`.
  - **1.3 (MCU GPIO Isolation & `+3.3V` Rail Overvoltage Clamp in `v1.1`):** Add `220 Ω` `0805` current-limiting series resistors on `/CAN_TX` (`GPIO 38`) and `/CAN_RX` (`GPIO 44`) between `U1` and `U4`, plus a `3.6 V` Zener/TVS clamp on the `+3.3 V` rail so even a catastrophic transceiver failure cannot lift `+3.3 V` above `3.6 V`.

---

## 2. Optional `Basic Part` Cost Optimizations for JLCPCB PCBA

- **2.1 (`+3.3V` LDO `U2`):**
  - `U2` currently uses `AZ1117CH-3.3TRG1` (`LCSC C92102`, Extended Part with `$3` feeder fee). If minimum PCBA setup cost is prioritized, `AMS1117-3.3` (`LCSC C6186`) is a JLCPCB **Basic Part** (`$0` feeder fee) with the exact same `SOT-223` pinout (`1=GND, 2=VOUT, 3=VIN`), provided ESR stability with ceramic output capacitors (`C5`, `C6`) is verified or a `0.47 Ω` series damping resistor is included.
- **2.2 (Footprint Origin Normalization in Native KiCad Library):**
  - In `v1.0`, the original RoastVortex PCBA exporter (`pcb_export_pcba.py`) automatically translates KiCad's off-center footprint origins (`U1` antenna-biased center, `Q1` tab-biased center, and `JST-XH`/`PH` Pin-1 origins) to EasyEDA's `c_origin` centroids. In `v1.1`, re-centering the native `.kicad_pcb` footprint anchors to match EasyEDA's `c_origin` will make raw KiCad `.pos` exports match without post-processing.

---

## 3. Audio & Connector Enhancements

- **3.1 (Optional Volume / Gain Select Pads for `U7` `NS4168`):**
  - `NS4168` (`2.5 W` Digital I2S Class-D amp) is very loud with a `4 Ω 3 W` enclosed speaker (`GSPK504522BOX`). While digital volume is easily scaled in ESP32 I2S firmware, adding optional series attenuation resistor pads (`0805` `0 Ω` default) on `/SPK_P` and `/SPK_N` would allow hardware-level volume capping if desired.
- **3.2 (Dedicated `24V` + `CAN` 4-Pin Umbilical Header Option):**
  - If `CAN` (`J17`) is used to daisy-chain external smart modules (e.g., an external display node, exhaust scrubber, or bean loader) that also need `+24 V` or `+5 V` power, upgrading `J17` from a 2-pin (`CANH`, `CANL`) header to a 4-pin (`+24V`/`+5V`, `GND`, `CANH`, `CANL`, e.g., `MicroFit 3.0` or `JST-XH 4P`) would allow single-cable power + data wiring.

---

## 4. `Economic PCBA` Bare-Silicon MCU Option (`ESP32-S3FH4R2` / `ESP32-S3FN8`)

- **Background / Issue in `v1.0`:**
  - `U1` (`ESP32-S3-WROOM-1-N16R8`, `18.0 × 25.5 mm` shielded module, `$5.35`) is classified by JLCPCB as a **Standard PCBA-only** component (requiring either the `+$22` Standard PCBA upgrade or hand-soldering `U1` after Economic PCBA delivery).
- **Action / Option for `v1.1` (Replicating the Wemos Lolin S3 Mini Core on the Main PCB):**
  - Replace the large `WROOM-1` module with the **`7 × 7 mm` `QFN-56` `ESP32-S3FH4R2` (`LCSC C3013940`, `$3.42`)** (which stacks **`4 MB` SPI Flash + `2 MB` Quad PSRAM inside the silicon package**, identical to the Lolin S3 Mini) or **`ESP32-S3FN8` (`LCSC C2913196`, `$3.35`, `8 MB` internal Flash)**.
  - Because `QFN-56` (`7 × 7 mm`) is a standard SMD IC package, **JLCPCB places and reflows it automatically on `$8` `Economic PCBA`** with zero hand-soldering required, while shrinking the MCU footprint from `459 mm²` down to `~95 mm²`:
    - **MCU (`U1`):** `ESP32-S3FH4R2` (`C3013940`, **`$3.42`**) or `ESP32-S3FN8` (`C2913196`, **`$3.35`**)
    - **`40 MHz` Crystal (`Y1`):** `YXC X322540MPB4SI` (`3.2 × 2.5 mm` `±10 ppm`, `LCSC C9010`, **`$0.11`**) + `2× 12 pF` `0805` Basic load capacitors (**`$0.002`**)
    - **`2.4 GHz` Antenna (`ANT1`):** Either a **free `$0.00` Inverted-F PCB trace antenna** etched directly on the top board edge (`0` part cost, `0` feeder fee) or a `3.2 × 1.6 mm` SMD ceramic chip antenna (`ZC-AN3216F0P2G45`, `LCSC C39832299`, **`$0.05`**).
  - **Net Cost for 5 Boards (on `Economic PCBA`):**
    - `5× ESP32-S3FH4R2` (`$17.10`) + `5× 40 MHz Crystal` (`$0.55` + `$3.00` feeder fee) + PCB trace antenna (`$0.00`) = **`$20.65` (`~19,15 €`) total for 5 factory-soldered boards** (saving **`~$9.10` in parts** vs. `5× WROOM-1` at `$26.75` AND saving the **`~22 €` Standard PCBA fee**).

---

## 5. DFM Baseline Accepted on `v1.0` (`../Source/RoastVortexOne.dfm.json`)

Because `v1.0` is already manufactured, its current DFM findings are recorded as an explicit **waiver baseline** in [`../Source/RoastVortexOne.dfm.json`](../Source/RoastVortexOne.dfm.json) so only _new_ regressions fail the check when the board is audited with the RoastVortex `pcb:dfm --fail-on error` tool.

- **5.1 Accepted baseline (`58` findings):**
  - **`3` non-thermal SMD vias-in-pad:** `TP4:1`, `U4:8`, `R21:1` — vias placed inside test point / SOIC / resistor pads for direct return-path stitching.
  - **`34` acute track angles (`< 85°`):** concentrated on the `+3V3`, `ADS_*`, `BT_AIN_*`, and display nets where tracks leave `0402`/`0603` pads at an angle. Cosmetic/manufacturability risk only; no functional impact observed.
  - **`21` signal vias farther than `5 mm` from a `/GND` via:** mostly `DISP_*`, `FAN_TACH`, `I2C_SDA`, `SK6812_DIN`, and `TC_VBIAS`, which are low-speed nets where the return-path distance is not electrically significant.
  - **`0` duplicate segments, `0` silkscreen table overflows, `0` `M3` screw-head collisions.**
- **5.2 For `v1.1`:** drive the acute-angle count to `0` by routing pad exits at `45°/90°`, and re-run the DFM config update only when a waiver is genuinely intentional (never to silence a new finding).

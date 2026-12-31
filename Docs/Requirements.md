# RoastVortex One — Hardware, Electrical & Manufacturing Requirements Specification

This document defines the complete functional, electrical, protection, mechanical, signal-integrity, and Design-for-Manufacturing (DFM / Turnkey PCBA) requirements for **`RoastVortex One`** (`../Source/`), the all-in-one SMD coffee roaster controller PCB.

---

## 1. System & Architectural Requirements (`REQ-SYS`)

- **`REQ-SYS-01` (Turnkey All-in-One SMD Integration):**
  - The board shall integrate the microcontroller (`ESP32-S3-WROOM-1-N16R8`), `24 V → 5.0 V` synchronous buck regulator (`LMR51430XDDCR`), `3.3 V` MLCC-stable LDO (`AZ1117CH-3.3TRG1`), 24-bit dual-channel thermocouple ADC (`ADS1220IPWR`), `1 Mbps` CAN transceiver (`SN65HVD230DR`), `2.5 W` Digital I2S Class-D audio amplifier (`NS4168`), `5.0 V` CMOS logic buffers (`SN74AHCT1G125DBVR`), and low-side MOSFET fan driver (`AOD4184A`) directly onto the PCB as surface-mount (SMD) components, eliminating all plug-in daughterboard breakout modules.
- **`REQ-SYS-02` (Zero Exposed `230 VAC` Mains on PCB):**
  - No `110–240 VAC` mains voltage tracks or AC/DC converter modules shall exist on the PCB. The board shall operate strictly from an external regulated **`24 VDC`** power supply (`Mean Well LRS-75-24`, `24 VDC / 3.2 A / 76.8 W`).
- **`REQ-SYS-03` (100% SMD Active/Passive Components — THT Used Strictly for Connectors & Speaker):**
  - **Every active IC, transistor, diode, LED, tactile switch, fuse, inductor, resistor, and capacitor on the board shall be a surface-mount (SMD) component.**
  - Through-hole (THT) mounting shall be used **exclusively** for the `LS1` speaker header (`S2B-PH-K-S`, mating with the loose `4 Ω / 3 W` enclosed cavity speaker), high-retention external wire connectors (`2 × 3.50 mm` thermocouple screw terminal blocks `J3, J4`, `1 × 5.08 mm` power screw terminal `J11`, and `5 × 2.50 mm` right-angle shrouded `JST-XH` headers `J10, J13, J14, J15, J16`), and the `4` slotted shield tabs of the hybrid SMD USB-C receptacle (`J1`).
  - **Zero Aluminum Electrolytic Capacitors:** The board shall use **100% surface-mount Class-II (`X7R`/`X5R`) and Class-I (`C0G/NP0`) ceramic MLCC capacitors** and **zero** liquid-electrolyte aluminum or tantalum capacitors that could dry out or age inside a coffee roaster.
  - **Single-Sided Top Assembly:** 100% of components (`SMD` + `THT`) shall be placed on the **Top (`F.Cu`)** side of the PCB (`0` bottom-side components) to minimize PCBA stencil and reflow costs.
- **`REQ-SYS-04` (RoHS Lead-Free & PCBWay Turnkey Stock Availability):**
  - Every populated component on the Bill of Materials (BOM) must be RoHS Lead-Free (`260 °C` reflow compatible) and verified in-stock in the LCSC / PCBWay supply-chain catalog with an explicit LCSC part number (`Cxxxxxx`).

---

## 2. Power Supply, Protection & Safe Operating Area Requirements (`REQ-PWR`)

- **`REQ-PWR-01` (`24 VDC` Input Rail & Ceramic Capacitor Voltage Derating):**
  - The board shall accept **`24 VDC` nominal** (`12–28 VDC` continuous operating range) via `J11` Pin 1 (`24V+`) and Pin 2 (`GND`).
  - **Mandatory Voltage Derating Rules:**
    1. All ceramic capacitors on the `+24V` / `BUCK_VIN` rail (`2 × 10 µF` `1206` `X7R` + `100 nF` `0805` `X7R`) shall be rated **`≥ 50 V`** (`> 2×` nominal DC voltage).
    2. All `0805` / `1206` `X5R`/`X7R` bulk decoupling capacitors on the `+5.0 V` and `+3.3 V` rails (`22 µF`, `10 µF`, `1 µF`) shall be rated **`≥ 25 V`**, and `100 nF` / `10 nF` capacitors shall be rated **`50 V`**, preserving effective capacitance under DC bias.
- **`REQ-PWR-02` (Multi-Stage Input Overcurrent, Surge & Reverse-Polarity Protection):**
  - **Stage 1 — Bidirectional Transient Surge Clamping (`D4`):**
    - An on-board **`SMBJ28CA` (`600 W`, `28 V` standoff, `V_BR = 31.1–34.4 V`, `V_C ≤ 45.4 V`, `DO-214AA / SMB`, LCSC `C115825`) bidirectional TVS diode (`D4`)** across `24V+` (`J11` Pin 1) and `GND` (`J11` Pin 2) shall clamp inductive blower turn-off and line-switching transients well below the `40 V` / `42 V` maximum ratings of `Q1` (`AOD4184A`) and `U5` (`LMR51430`).
    - Because `D4` (`SMBJ28CA`) is **bidirectional**, accidentally connecting `-24 VDC` in reverse polarity at `J11` Pins 1–2 will **not** forward-bias `D4` into a short circuit across the power supply.
  - **Stage 2 — Resettable Overcurrent PTC Polyfuses (`F1`, `F2`):**
    - A **`33 VDC` `500 mA` hold / `1.0 A` trip `1812` SMD resettable PTC polyfuse (`F1`, `TECHFUSE mSMD050-33V`, LCSC `C70112`, or `Brightking SMD1812B050TF/30`, LCSC `C269128`)** in series with the logic buck input (`J11` Pin 1 → `F1` → `D3`) shall protect the logic power stage against internal/peripheral `5V`/`3.3V` short circuits. At worst-case logic + audio + RGB load (`~5.2 W` on `+5V`), `24 VDC` input current is only `~240 mA` (`< 48%` of `F1`'s `500 mA` hold rating).
    - A second **`33 VDC` `1.1 A` hold / `2.2 A` trip `1812` SMD PTC (`F2`, `mSMD110-33V` / `SMD1812P110TF/33`, LCSC `C21000`)** in series with `J11` Pin 3 (`FAN+`) shall protect the brushed-motor branch against a locked-rotor stall while keeping the logic supply alive. A high-current brushless ESC must be powered from `J11` Pin 1 (`+24V IN`) / Pin 2 (`GND`), not through `F2`.
  - **Stage 3 — Reverse-Polarity Series Blocking (`D3`):**
    - An **`SS34` (`40 V / 3 A` `SMA`, LCSC `C8678`) series Schottky diode (`D3`)** after `F1` shall block reverse-polarity input wiring (`-24 VDC`) and prevent negative motor transients from discharging `BUCK_VIN`.
- **`REQ-PWR-03` (`+5.0 VDC` Synchronous All-Ceramic Step-Down Buck Converter — `U5`):**
  - **Synchronous Buck IC:** `U5` shall be a **`Texas Instruments LMR51430XDDCR` (`SOT-23-6`, `4.5–36 V` continuous / `42 V` abs. max input, `3.0 A` continuous output, `1.1 MHz` switching frequency, LCSC `C5185863`)** with integrated high-side (`75 mΩ`) and low-side (`40 mΩ`) MOSFETs (`> 91%` efficiency at `24 V → 5 V`, eliminating any external catch diode).
  - **Required External Passives (`SBVS921` Datasheet):**
    1. **Input Ceramic Bank (`BUCK_VIN`):** **`2 × 10 µF` (`50 V`, `1206` `X7R`, LCSC `C89632`)** + **`100 nF` (`50 V`, `0805` `X7R`, LCSC `C49678`)** placed within `2 mm` of `U5` Pin 3 (`VIN`) and Pin 1 (`GND`).
    2. **Bootstrap Capacitor (`CB`):** **`100 nF` (`50 V`, `0805` `X7R`, LCSC `C49678`)** between `U5` Pin 6 (`CB`) and Pin 2 (`SW`).
    3. **Enable Pin (`EN`):** `U5` Pin 5 (`EN`, `42 V`-tolerant) tied to `BUCK_VIN` for automatic startup.
    4. **Shielded Power Inductor (`L1`):** **`10 µH` (`4.0 × 4.0 × 3.0 mm`, `≥ 2.4 A` saturation, `Sunlord SWPA4030S100MT`, LCSC `C38117`)**.
    5. **Feedback Divider (`FB` = `0.60 V` reference):** Precision `1%` `0805` divider on `U5` Pin 4 (`FB`) setting $V_{\text{OUT}} = 0.60\text{ V} \times \left(1 + \frac{R_{\text{FBT}}}{R_{\text{FBB}}}\right) = \mathbf{5.08\text{ V}}$ using **$R\_{\text{FBT}} = 68\text{ k}\Omega$ (`LCSC C17801`)** and **$R\_{\text{FBB}} = 9.1\text{ k}\Omega$ (`LCSC C17855`)**.
    6. **Output Ceramic Bank (`+5V` / `VCC`):** **`2 × 22 µF` (`25 V`, `0805` `X5R`, LCSC `C45783`)** + **`100 nF` (`50 V`, `0805` `X7R`)** at `L1`'s output, plus an additional **`22 µF` (`25 V`, `0805` `X5R`)** local bulk capacitor at the `J14` (`SK6812`) / `U7` (`NS4168`) `+5V` load zone.
  - **Compact High-$dI/dt$ Hot Loop:** The input MLCCs and `U5` Pin 3 (`VIN`) / Pin 1 (`GND`) shall form a tight loop on `F.Cu` with short, wide traces, and the `FB` sense trace (`Pin 4`) shall tap `+5V` after the output capacitors away from `L1` and `SW` (`Pin 2`).
  - **`+5.0 V` (`VCC`) Current Budget:** Worst-case simultaneous load (`~380 mA` `+3.3V` LDO + `~100 mA` IPS display backlight + `~250 mA` `SK6812` RGB strip + `~220–500 mA` `NS4168` speaker amp during chimes + `~20 mA` `SSR`/buffers/LEDs $\approx \mathbf{0.97\text{–}1.25\text{ A}}$ peak; `~0.35 A` typical) is **`< 42%` of `U5`'s `3.0 A` continuous rating**.
- **`REQ-PWR-04` (`+3.3 VDC` MLCC-Stable Low-Noise LDO & Filtered Analog Supply `+3V3_A`):**
  - **MLCC-Stable `3.3 V` LDO (`U2`):** `U2` shall be a **Diodes Inc. `AZ1117CH-3.3TRG1` (`SOT-223-3`, `800 mA / 1 A`, LCSC `C92102`)** (or `TI TLV1117LV33DCYR`, LCSC `C15578`) internally compensated for unconditionally stable operation with low-ESR ceramic MLCCs — decoupled by `10 µF` + `100 nF` (`0805`) at `VIN` and `22 µF` + `10 µF` + `100 nF` (`0805`) at `VOUT`.
  - **`+3.3 V` Current & Thermal Budget:** Worst-case load (`~350 mA` `ESP32-S3` Wi-Fi TX bursts + `~30 mA` IPS display logic/touch + `~1 mA` `ADS1220` $\approx \mathbf{385\text{ mA}}$ peak; `~130 mA` average) dissipates only **`~0.22 W` average (`0.65 W` brief peak)** across `U2` (`(5.0 V - 3.3 V) × I`), keeping `U2` temperature rise `< 12 °C` in the forced-air `23 °C` compartment.
  - **Isolated Analog Supply (`+3V3_A`) for `ADS1220` (`U3`):** `U3` Pin 12 (`AVDD`) shall be fed from `+3V3` through a dedicated **`10 Ω` (`0805` `1%`) series RC filter resistor (`R22`)** decoupled to `AVSS` (`GND`) by local **`10 µF` (`0805`) + `100 nF` (`C8`, `0805`)** ceramic capacitors ($f_c \approx 1.6\text{ kHz}$), blocking `ESP32-S3` Wi-Fi transmit current bursts from modulating the thermocouple ADC reference.
- **`REQ-PWR-05` (USB-C `5V` OR-ing Isolation & `J16` ESC BEC Solder Jumper `JP1`):**
  - **USB-C `VBUS` Isolation (`D2`):** `USB-C` `VBUS` (`+5V`) shall feed the `+5V` (`VCC`) rail through an **`SS34` (`40 V / 3 A` `SMA`, LCSC `C8678`) Schottky OR-ing diode (`D2`)** so the MCU, display, and `ADS1220` can be powered and flashed over USB-C without `24 VDC` connected, while preventing `U5` (`+5.0 V`) from back-feeding a connected laptop USB port when `24 VDC` is active.
  - **`J16` (`ESC`) `+5V` BEC Isolation Jumper (`JP1`):** `J16` Pin 2 (`+5V`) shall be isolated from the board's `+5V` (`VCC`) rail by a **normally-open 2-pad SMD solder jumper (`JP1`, `SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm`)** on `F.Cu` so an external brushless ESC's built-in `5.0–5.5 V` BEC cannot back-feed `U5` if a 3-wire ESC servo cable is plugged in.
- **`REQ-PWR-06` (High-Current `+24V` Copper Bus & Motor Ground-Return Partitioning):**
  - The `+24V` (`J11` Pin 1) to `FAN+` (`J11` Pin 3) power path shall have a minimum copper cross-section of **`≥ 0.21 mm²`** (**`≥ 3.0–3.2 mm` trace width duplicated on both `F.Cu` and `B.Cu`** = `6.0–6.4 mm` effective `1 oz / 35 µm` copper width, `~11.2–15.8 A` continuous rating per IPC-2152) stitched with via arrays at both ends.
  - **Ground-Return Partitioning (`AVSS` vs. Power `GND`):** The source terminal of the low-side fan MOSFET (`Q1`) shall sit immediately adjacent to `J11` Pin 2 (`24V GND` return) at the bottom-right corner so high-current motor PWM return currents (`0.81 A` continuous / `4.59 A` stall) flow directly out `J11` Pin 2 without crossing the `U3` (`ADS1220IPWR`) analog ground plane.

---

## 3. Microcontroller, Memory & Zero-Crossing Pin Map (`REQ-MCU`)

- **`REQ-MCU-01` (`ESP32-S3-WROOM-1-N16R8` Module & Universal `WROOM-1` / `WROOM-1U` Footprint Compatibility):**
  - `U1` shall use the **`ESP32-S3-WROOM-1-N16R8`** module (`Dual-Core Xtensa LX7 @ 240 MHz`, **`16 MB` Quad SPI Flash**, **`8 MB` Octal SPI PSRAM**, on-board PCB antenna, LCSC **`C2913202`**, `~37,700` in stock, matching the external RoastVortex Core firmware target).
  - Operating in the forced-air `~23 °C` 3D-printed ABS electronics compartment provides `> 40 °C` thermal margin below the `+65 °C` ceiling of `R8` Octal PSRAM modules and full `2.4 GHz` RF transparency.
  - **Universal `WROOM-1` & `WROOM-1U` (`U.FL / IPEX`) Drop-In Compatibility:** By keeping `GPIO 35`, `GPIO 36`, `GPIO 37`, and `GPIO 45` unconnected on the PCB, the exact same `U1` footprint also accepts **`ESP32-S3-WROOM-1U-*`** external-antenna modules and any `N16R2` / `N8R8` / `N8` / `N4` memory variant without PCB changes.
- **`REQ-MCU-02` (Mandatory `ESP32-S3` Strapping Pin & Octal PSRAM Rules — Datasheet Section 2.2):**
  - **`GPIO 35`, `GPIO 36`, `GPIO 37` (Octal PSRAM Bus):** Must remain strictly `no_connect` externally.
  - **`GPIO 45` (`VDD_SPI = 1.8 V` Selector Strapping Pin):** Must remain `no_connect` and must never be pulled high at reset.
  - **`GPIO 46` (ROM Boot / Log Strapping Pin):** Must remain `no_connect` and must never be pulled high at reset.
  - **`GPIO 3` (JTAG Signal Source Strapping Pin):** Must remain `no_connect`.
  - **`GPIO 0` (SPI Boot / Download Boot Strapping Pin):** Connected only to the active-low `SW2` (`BOOT`) tactile pushbutton.
- **`REQ-MCU-03` (RF Antenna Keepout & Local RF Supply Decoupling):**
  - `U1` shall be placed along the top outer board edge using the `RF_Module:ESP32-S3-WROOM-1` footprint so its `6.3 mm` PCB antenna section sits at the top board edge over a dedicated **copper-free keepout zone** (`F.Cu` and `B.Cu` completely free of ground pours, traces, vias, and components) that **extends laterally beyond both the left and right edges of `U1` (`≥ 5–15 mm` clearance on each side per Espressif Datasheet Section 6)**.
  - Local ceramic bypass capacitors **`C5 = 10 µF` (`25 V`, `0805`)** and **`C6 = 100 nF` (`50 V`, `0805`)** shall be placed within `2–3 mm` of `U1` Pin 2 (`3V3`).
- **`REQ-MCU-04` (Protected Native USB-C Interface — `J1` & `U6`):**
  - `J1` shall be a 16-pin horizontal top-mount **USB 2.0 Type-C receptacle (`SHOU HAN TYPE-C 16PIN 2MD(073)` / `GCT USB4105-GF-A`, LCSC `C2765186`)** wired to `ESP32-S3` native USB (`GPIO 19 = USB_D-`, `GPIO 20 = USB_D+`).
  - `R4` and `R5` (`5.1 kΩ` `1%` `0805`, LCSC `C27834`) shall pull `CC1` and `CC2` to `GND` for USB-C PD `+5V` power delivery.
  - `U6` (**`USBLC6-2SC6`** `SOT-23-6`, LCSC `C7519`) shall provide ultra-low-capacitance (`< 3.5 pF`) ESD clamping on `USB_D+`, `USB_D-`, and `VBUS`.
- **`REQ-MCU-05` (`EN` / `CHIP_PU` Power-On Reset RC Delay & Tactile Controls):**
  - Per `ESP32-S3` Datasheet Section 2.4.1 (Table 2-3), an on-board **`R2 = 10 kΩ` pull-up to `+3V3` and `C7 = 1 µF` (`25 V`, `0805`, LCSC `C116352`) capacitor to `GND` ($\tau = 10\text{ ms} \gg 50\text{ }\mu\text{s}$)** on `EN` (`Pin 3`) shall guarantee clean power-on reset timing.
  - `SW1` (`RST` on `EN`) and `SW2` (`BOOT` on `GPIO 0`) shall be `5.1 × 5.1 mm` SMD tactile pushbuttons (`TS-1187A-B-A-B`, LCSC `C318884`).
- **`REQ-MCU-06` (Mathematically Zero-Crossing Counter-Clockwise Pin Map & Dual Hardware SPI Buses):**
  - To eliminate signal trace crossings and via jumps, peripheral connectors around the board perimeter (`West → South-West → South → South-East → East`) are mapped in the **exact counter-clockwise pin order of `U1` (`Pins 4 → 10 → 12/17 → 18..23 → 25 → 32..35`)**:
    1. **`SPI3` (`Pins 6–10` / `GPIO 6, 7, 15, 16, 17` on Left Edge):** Dedicated exclusively to the `ADS1220IPWR` (`U3`) thermocouple ADC, nested so `Pins 6–7` feed `U3`'s left pads (`~CS`, `SCLK`) and `Pins 8–10` feed `U3`'s right pads (`DIN`, `DOUT`, `~DRDY`) with **zero crossings**.
    2. **`SPI2` (`FSPI` Native `80 MHz` IOMUX on Bottom Edge `Pins 18–23` / `GPIO 10–14, 21`):** Dedicated exclusively to the `2.8"`/`3.5"` Color IPS TFT display (`J13`), turning `90°` into `J13` `Pins 3–8` as 6 parallel nested L-traces with **zero crossings**.

| `U1` Edge  | `U1` Pin # | `ESP32-S3` Pin / GPIO | Assigned Net / Signal | Target Component / Connector                      | Routing Direction & Hardware Function                            |
| :--------- | :--------: | :-------------------- | :-------------------- | :------------------------------------------------ | :--------------------------------------------------------------- |
| **Left**   |    `1`     | `GND`                 | `/GND`                | Ground Plane                                      | Top-left ground reference                                        |
| **Left**   |    `2`     | `3V3`                 | `/+3V3`               | `C5` (`10µF`), `C6` (`100nF`)                     | `+3.3 V` digital/RF supply (`≤ 3 mm` to bypass caps)             |
| **Left**   |    `3`     | `EN` (`CHIP_PU`)      | `/MCU_EN`             | `SW1` (`RST`), `R2` (`10k`), `C7` (`1µF`)         | Power-on reset (`τ = 10 ms`) & manual reset button               |
| **Left**   |    `4`     | `GPIO 4`              | `/I2S_LRCLK`          | `U7` (`NS4168` Pin 2 `LRCLK`)                     | **West:** Digital I2S Word Select / Left-Right Clock to `NS4168` |
| **Left**   |    `5`     | `GPIO 5`              | `/I2S_DIN`            | `U7` (`NS4168` Pin 4 `SDATA`)                     | **West:** Digital I2S Serial Data Out to `NS4168`                |
| **Left**   |    `6`     | `GPIO 6`              | `/ADS_CS`             | `U3` (`ADS1220` Pin 2 `~CS`), `R6` (`10k`)        | **South-West (Outer Left):** `SPI3` Chip Select (`10k` pull-up)  |
| **Left**   |    `7`     | `GPIO 7`              | `/ADS_SCLK`           | `U3` (`ADS1220` Pin 1 `SCLK`)                     | **South-West (Inner Left):** `SPI3` Clock (`SPI Mode 1`)         |
| **Left**   |    `8`     | `GPIO 15`             | `/ADS_DIN`            | `U3` (`ADS1220` Pin 16 `DIN`)                     | **South-West (Inner Right):** `SPI3` MOSI                        |
| **Left**   |    `9`     | `GPIO 16`             | `/ADS_DOUT`           | `U3` (`ADS1220` Pin 15 `DOUT/~DRDY`)              | **South-West (Mid Right):** `SPI3` MISO                          |
| **Left**   |    `10`    | `GPIO 17`             | `/ADS_DRDY`           | `U3` (`ADS1220` Pin 14 `~DRDY`)                   | **South-West (Outer Right):** Active-low Data Ready IRQ          |
| **Left**   |    `11`    | `GPIO 18`             | `/I2S_BCLK`           | `U7` (`NS4168` Pin 3 `BCLK`)                      | **West:** Digital I2S Bit Clock to `NS4168`                      |
| **Left**   |    `12`    | `GPIO 8`              | `/SSR_PWM`            | `U8` (`5V` Buffer) → `J10` (`SSR`), `D8`          | **West-South-West:** `5 Hz` time-proportioning heater SSR out    |
| **Left**   |    `13`    | `GPIO 19` (`USB_D-`)  | `/USB_DN`             | `U6` (`USBLC6`) → `J1` (`USB-C`)                  | **North-West:** Native USB 2.0 Differential `D-`                 |
| **Left**   |    `14`    | `GPIO 20` (`USB_D+`)  | `/USB_DP`             | `U6` (`USBLC6`) → `J1` (`USB-C`)                  | **North-West:** Native USB 2.0 Differential `D+`                 |
| **Bottom** |  `15–16`   | `GPIO 3, 46` (Strap)  | `no_connect`          | —                                                 | JTAG / ROM boot strapping pins kept strictly unconnected         |
| **Bottom** |    `17`    | `GPIO 9`              | `/FAN_PWM`            | `U9` (`5V` Buffer) → `Q1`, `J16`, `D9`            | **South (Right):** `250 Hz` blower fan & ESC PWM                 |
| **Bottom** |    `18`    | `GPIO 10` (`FSPICS0`) | `/DISP_CS`            | `J13` (`IPS Display` Pin 3 `CS`)                  | **South-East (Nested #1):** Native `80 MHz` `FSPI` Chip Select   |
| **Bottom** |    `19`    | `GPIO 11` (`FSPID`)   | `/DISP_MOSI`          | `J13` (`IPS Display` Pin 4 `MOSI`)                | **South-East (Nested #2):** Native `80 MHz` `FSPI` MOSI          |
| **Bottom** |    `20`    | `GPIO 12` (`FSPICLK`) | `/DISP_SCK`           | `J13` (`IPS Display` Pin 5 `SCK`)                 | **South-East (Nested #3):** Native `80 MHz` `FSPI` Clock         |
| **Bottom** |    `21`    | `GPIO 13` (`FSPIQ`)   | `/DISP_RST`           | `J13` (`IPS Display` Pin 6 `RST`)                 | **South-East (Nested #4):** Display hardware reset               |
| **Bottom** |    `22`    | `GPIO 14` (`FSPIWP`)  | `/DISP_DC`            | `J13` (`IPS Display` Pin 7 `DC`)                  | **South-East (Nested #5):** Display Data/Command select          |
| **Bottom** |    `23`    | `GPIO 21`             | `/DISP_BLK`           | `J13` (`IPS Display` Pin 8 `BLK`)                 | **South-East (Nested #6):** Display LEDC PWM backlight control   |
| **Bottom** |    `24`    | `GPIO 47`             | `/FAN_TACH`           | `R39` (`1k`) → `J16` Pin 4, `R40` (`10k` pull-up) | **Tachometer input** (3.3 V logic only; `J16` Pin 4)             |
| **Bottom** |    `25`    | `GPIO 48`             | `/SK6812_DIN`         | `U10` (`5V` Buffer) → `R1` → `J14`                | **East-South-East:** RMT addressable RGB status strip data       |
| **Bottom** |    `26`    | `GPIO 45` (Strap)     | `no_connect`          | —                                                 | `VDD_SPI` (`1.8 V` Octal PSRAM) strapping pin kept unconnected   |
| **Right**  |    `27`    | `GPIO 0` (Strap)      | `/BOOT_IO0`           | `SW2` (`BOOT`)                                    | Active-low firmware download button                              |
| **Right**  |  `28–30`   | `GPIO 35, 36, 37`     | `no_connect`          | —                                                 | Reserved internally by `8 MB` Octal SPI PSRAM                    |
| **Right**  |    `31`    | `GPIO 38`             | `/CAN_TX`             | `U4` (`SN65HVD230DR` Pin 1 `TXD`)                 | **CAN bus transmit** (`J17` via `U4`)                            |
| **Right**  |    `32`    | `GPIO 39`             | `/CTP_RST`            | `J15` (`Touch` Pin 3 `RST`)                       | **East (Row #1):** Capacitive touch controller reset             |
| **Right**  |    `33`    | `GPIO 40`             | `/CTP_INT`            | `J15` (`Touch` Pin 4 `INT`)                       | **East (Row #2):** Capacitive touch active-low IRQ               |
| **Right**  |    `34`    | `GPIO 41`             | `/CTP_SDA`            | `J15` (`Touch` Pin 5 `SDA`), `R13` (`4.7k`)       | **East (Row #3):** Capacitive touch (`FT6336`) / aux `I2C` SDA   |
| **Right**  |    `35`    | `GPIO 42`             | `/CTP_SCL`            | `J15` (`Touch` Pin 6 `SCL`), `R12` (`4.7k`)       | **East (Row #4):** Capacitive touch (`FT6336`) / aux `I2C` SCL   |
| **Right**  |    `36`    | `GPIO 44`             | `/CAN_RX`             | `U4` (`SN65HVD230DR` Pin 4 `RXD`)                 | **CAN bus receive** (`J17` via `U4`)                             |
| **Right**  |    `37`    | `GPIO 43`             | `no_connect`          | —                                                 | UART0 TX / spare                                                 |
| **Right**  |    `38`    | `GPIO 2`              | `/I2C_SDA`            | `J12` Pin 2, `R38` (`4.7k` pull-up)               | **Auxiliary I2C SDA** (`J12`)                                    |
| **Right**  |    `39`    | `GPIO 1`              | `/I2C_SCL`            | `J12` Pin 1, `R37` (`4.7k` pull-up)               | **Auxiliary I2C SCL** (`J12`)                                    |
| **Right**  |  `40–41`   | `GND` / `Thermal Pad` | `/GND`                | Ground Plane (`12` thermal vias)                  | RF & thermal ground return                                       |

---

## 4. Dual K-Type Thermocouple Front-End Requirements (`REQ-TC`)

- **`REQ-TC-01` (Single 24-Bit Dual-Channel `TI ADS1220IPWR` Thermocouple ADC & PGA Gain Window):**
  - `U3` shall be a **`Texas Instruments ADS1220IPWR` (`TSSOP-16`, `4.4 × 5.0 mm`, `0.65 mm` pitch, LCSC `C48263`)** 24-bit delta-sigma ADC configured for two independent differential thermocouple channels via its internal input multiplexer:
    - **Channel 1 (Beans Temperature `BT`, `J3`):** `AIN2 = BT+` (Pin 7), `AIN3 = BT-` (Pin 6) (`MUX = 0101b`).
    - **Channel 2 (Exhaust/Environment Temperature `ET`, `J4`):** `AIN0 = ET+` (Pin 11), `AIN1 = ET-` (Pin 10) (`MUX = 0000b`).
  - **Internal Reference & PGA Gain Constraint (`SBAS501E` Section 8.3.2.1):**
    - The ADC shall use its **internal `2.048 V` precision voltage reference** (`VREF = 00b`) and **internal low-noise PGA (`PGA_BYPASS = 0`) at `Gain = 32` (`±64 mV` full-scale) or `Gain = 64` (`±32 mV` full-scale)** so a `300 °C` K-type thermocouple signal (`~12.2 mV`) stays strictly within the `ADS1220` PGA input common-mode operating window at `AVDD = 3.3 V`:
      $$AVSS + 0.2\text{ V} + \frac{\text{Gain} \cdot |V_{IN}|}{2} \le V_{CM} \le AVDD - 1.5\text{ V} - \frac{\text{Gain} \cdot |V_{IN}|}{2} \quad ([0.2\text{ V} \dots 1.8\text{ V}])$$
    - If grounded-tip thermocouples tied to `0 V` (`AVSS`) are used, firmware shall also support **`PGA_BYPASS = 1` (`Gain = 1, 2, 4`)**, which extends the legal input range rail-to-rail (`AVSS - 0.1 V` to `AVDD + 0.1 V`).
  - **Built-In Cold-Junction Sensor & Mains Rejection Filter:**
    - Internal **14-bit precision cold-junction temperature sensor (`±0.25 °C` accuracy, `0.03125 °C` resolution)** enabled via the `TS` bit in Configuration Register 1 to compensate both `BT` and `ET` cold junctions.
    - **Simultaneous `50 Hz` and `60 Hz` digital FIR rejection filter** (`50/60 Hz` mode at `20 SPS`) to reject AC heater/SSR line-frequency pickup.
- **`REQ-TC-02` (Independent Channel Biasing & Ground-Loop Prevention):**
  - **`BT-` (`J3` Pin 1) and `ET-` (`J4` Pin 1) shall NOT be hard-shorted together on the PCB**, preventing ground loops when stainless-steel probe sheaths contact the grounded metal roaster drum or chassis.
  - A quiet **`V_BIAS = +1.03 V` reference node** (generated from `+3V3_A` via `R7 = 22 kΩ` (`0805` `1%`, LCSC `C17560`) to `+3V3_A` and `R3 = 10 kΩ` (`0805` `1%`, LCSC `C17414`) to `GND`, bypassed by `C10 = 100 nF` to `GND`, sitting dead-center in the `[0.20 V .. 1.80 V]` PGA window) shall feed `BT-` and `ET-` through **two independent `10 kΩ` (`0805`) bias isolation resistors (`R23` to `BT-`, `R24` to `ET-`)** so a grounded probe on one channel cannot pull the other channel's common-mode voltage out of range.
- **`REQ-TC-03` (Differential RC Anti-Aliasing Filter, Fault Current Limiting & ESD Protection):**
  - Per `SBAS501E` Sections 6.1, 8.3.2.3, and 9.2.1.2, each thermocouple channel (`J3` for `BT`, `J4` for `ET`) shall include:
    1. **A `PESD5V0S1BA,115` (`SOD-323`, LCSC `C19224`) Bidirectional Low-Capacitance ESD/TVS Diode (`D10`, `D11`)** directly across the `J3` and `J4` screw terminal pins to clamp electrostatic discharge from probes in the chaff/air stream.
    2. **Matched Series Filter / Current-Limiting Resistors ($R\_{\text{FILTER}} = 470\text{ }\Omega$, `0805` `1%`, LCSC `C17710`: `R18`/`R19` on `BT`, `R20`/`R21` on `ET`)** in both the `T+` and `T-` signal paths between the TVS diodes and `U3`'s `AIN0–AIN3` pins to:
       - Form a true differential RC anti-aliasing filter ahead of the `256 kHz` modulator, and
       - Limit pin fault current to $< 5\text{ mA}$ (well below the `ADS1220` absolute maximum rating of **`±10 mA`** in `SBAS501E` Section 6.1) even if a probe wire accidentally contacts `24 VDC`.
    3. **A `10 nF` (`50 V`, `0805` `X7R`, LCSC `C1710`) Differential Filter Capacitor (`C9`, `C11`)** placed across `AINP`/`AINN` (after the `470 Ω` series resistors) setting the differential anti-aliasing cutoff at $f_c = \frac{1}{2\pi (2 \times 470\text{ }\Omega)(10\text{ nF})} \approx \mathbf{16.9\text{ kHz}}$.
- **`REQ-TC-04` (Mandatory `ADS1220` Pin Termination, Supply Decoupling & SPI Mode 1 Protocol):**
  - **Pin 3 (`CLK`):** Hard-tied directly to `DGND` (Pin 4) to enable the internal `4.096 MHz` oscillator (`SBAS501E` Section 8.3.7).
  - **Pin 4 (`DGND`) & Pin 5 (`AVSS`):** Connected to the unbroken `GND` plane adjacent to `U3`.
  - **Pin 8 (`REFN0`) & Pin 9 (`REFP0`):** Left unconnected (`no_connect`) when using the internal `2.048 V` reference, with no switching traces routed beneath them.
  - **Pin 12 (`AVDD`) & Pin 13 (`DVDD`):** `DVDD` powered from `+3V3` and `AVDD` powered from the RC-filtered `+3V3_A` rail (`R22 = 10 Ω` + `10 µF` + `C8 = 100 nF` within `2 mm` of Pins 12–13).
  - **SPI3 Bus & `~{DRDY}` Handshake (`SBAS501E` Section 8.5.1):**
    - Wired to `GPIO 6` (`~CS` with `10 kΩ` pull-up `R6`), `GPIO 7` (`SCLK`), `GPIO 15` (`DIN`), `GPIO 16` (`DOUT/~DRDY`), and `GPIO 17` (`~DRDY`).
    - Firmware SPI communication **must use `SPI Mode 1` (`CPOL = 0, CPHA = 1`)** with `~{CS}` held active-low across entire multi-byte command/read transactions.
  - **Open-Thermocouple (Burnout) Detection (`SBAS501E` Section 8.3.2.4):**
    - Enabling the `ADS1220`'s internal `10 µA` burnout current sources (`BCS = 1`) drives an unplugged or broken probe to full-scale saturation so firmware immediately detects a fault and forces heater SSR duty to `0%`.
- **`REQ-TC-05` (Isothermal Cold-Junction Layout Between `U3`, `J3`, and `J4`):**
  - Per `SBAS501E` Section 10.1 (Figure 77), `U3` shall be positioned symmetrically between and immediately above `J3` and `J4` (`≤ 15 mm` distance) over a continuous copper ground pour, and thermally isolated from `U5` (`LMR51430`), `U2` (`AZ1117CH-3.3`), and `Q1` (`AOD4184A`).

---

## 5. Blower Motor Drive Requirements — Brushed DC & Brushless ESC (`REQ-FAN`)

- **`REQ-FAN-01` (Stock `24 VDC` Brushed DC Blower Support — `Mabuchi RS-385SH-2270`):**
  - The board shall directly drive the stock **`Mabuchi RS-385SH-2270`** (`24 VDC` nominal, `12–28 V` range, `0.81 A` @ max efficiency, `4.59 A` stall) or equivalent `24 VDC` brushed blower motor connected across **`J11` Pin 3 (`FAN+`)** and **`J11` Pin 4 (`FAN-`)** using **`250 Hz` low-side PWM** (`FAN_FREQUENCY = 250`) from `GPIO 9` (`FAN_PWM`).
  - **Single `5.0 V`-Gate-Driven `AOD4184A` Power MOSFET (`Q1`):**
    - A single **`AOD4184A` (`40 V`, `50 A`, `TO-252-2 / DPAK`, LCSC `C99124`)** N-channel power MOSFET (`Q1`) shall switch `FAN-` (`FAN_OUT_N`) to `GND`.
    - `Q1`'s gate shall be driven at **`5.0 V` (`V_GS = 5.0 V`) via a `3.3 V → 5.0 V` CMOS buffer (`U9`, `TI SN74AHCT1G125DBVR` `SOT-23-5`, LCSC `C7484`, `Pin 1 ~{OE} = GND`)** through a `100 Ω` (`0805`) gate damping resistor (`R8`), with a `10 kΩ` (`0805`) safety pull-down resistor (`R10`) on the buffer input so the fan remains strictly OFF during MCU reset.
    - At $V_{GS} = 5.0\text{ V}$ ($R_{DS(on)} \le 8.0\text{ m}\Omega$) and `250 Hz` PWM, switching losses are negligible (`< 0.1 mW`) and DC conduction dissipates only **`5.2 mW` at `0.81 A` continuous** and **`0.17 W` at `4.59 A` stall**.
  - **Inductive Flyback Clamping (`D1`) — Zero Parallel Snubber Capacitor Across `FAN+`/`FAN-`:**
    - An on-board **`SS34` (`40 V / 3 A` `SMA`, LCSC `C8678`) Schottky flyback diode (`D1`)** shall be connected directly across `FAN-` (anode) and `FAN+` (cathode) at `J11` Pins 3–4 to clamp inductive kickback when PWM switches off, with **no parallel capacitor across `FAN+`/`FAN-`** (avoiding capacitive discharge current spikes through `Q1` on each `250 Hz` turn-on edge).
- **`REQ-FAN-02` (`24 VDC` / `6S` Brushless Drone Motor + ESC Support — `J16`):**
  - The board shall also support 3-phase brushless blower motors (`2204` / `2206` / `2212` `6S` `24 V`) driven by an external Electronic Speed Controller (`BLHeli_S`, `BLHeli_32`, `AM32`, or servo-PWM ESC):
    - **Control Signal (`J16` `ESC`):** A 4-pin right-angle outward-facing **`JST-XH` (`S4B-XH-A`, LCSC `C157925`)** header (`J16`) placed at the bottom actuator zone providing:
      1. **`Pin 1 (▽)`:** `GND` (Signal Ground return).
      2. **`Pin 2`:** `ESC_VCC` — `+5V` (`VCC`) isolated via **normally-open 2-pad SMD solder jumper `JP1`** (per `REQ-PWR-05`); bridge `JP1` only for an opto-isolated ESC.
      3. **`Pin 3`:** `5.0 V` buffered `FAN_PWM` output passed through a **`100 Ω` (`0805`, LCSC `C17408`) series protection resistor** (`R9`) to protect against external ESC signal shorts.
      4. **`Pin 4`:** `FAN_TACH_IN` — `GPIO 47` via `R39` `1 kΩ`, with `R40` `10 kΩ` pull-up to `+3V3` (**3.3 V logic only**).
    - **Power for ESC:** For a high-current brushless ESC, connect `BAT+` to `J11` Pin 1 (`+24V IN`) and `BAT-` to `J11` Pin 2 (`GND`). `J11` Pin 3 (`FAN+`) is protected by `F2` (`1.1 A` hold / `2.2 A` trip) and is intended for the brushed blower; leave `J11` Pin 4 (`FAN-`) unconnected in ESC mode.
- **`REQ-FAN-03` (Mandatory Copper Cross-Section & Trace Width Constraints — IPC-2152, `1 oz / 35 µm` Cu):**
  - **Unswitched `+24 V` / `FAN+` Bus (`J11` Pin 1 ↔ `J11` Pin 3) & `GND` Return (`J11` Pin 2):**
    - Minimum copper cross-section **`≥ 0.21 mm²`** (**`≥ 3.0–3.2 mm` trace width duplicated on both `F.Cu` and `B.Cu`** = `6.0–6.4 mm` total width, rated `~11.2–15.8 A` continuous at `ΔT ≤ 10–20 °C`).
  - **Switched Low-Side Drain & Source Path (`J11` Pin 4 `FAN-` → `Q1` Drain & `Q1` Source → `J11` Pin 2 `GND`):**
    - Minimum copper cross-section **`≥ 0.070 mm²`** (**`≥ 2.0 mm` wide trace/polygon on `F.Cu`** or **`≥ 1.5 mm` duplicated on `F.Cu` + `B.Cu` = `0.105 mm²`**), rated for **`≥ 5.5–7.5 A` continuous** (`< 10 °C` rise even at `4.59 A` rotor stall).
  - **Flyback Diode (`D1`) Freewheeling Loop (`FAN-` → `D1` → `FAN+`):**
    - Minimum copper cross-section **`≥ 0.035 mm²`** (**`≥ 1.0 mm` trace width**), routed with minimal loop area across `J11` Pins 3–4 and `Q1` Drain.

---

## 6. Heater SSR, Color IPS Touchscreen, Audio Amp & Peripheral Requirements (`REQ-PER`)

- **`REQ-PER-01` (Heater SSR `5.0 V` Buffered Output — `J10`):**
  - A 2-pin right-angle outward-facing **`JST-XH` (`S2B-XH-A`, LCSC `C157931`)** connector (`J10`) placed on the bottom-left board edge shall provide:
    1. **`Pin 1 (▽)`:** `GND` (SSR DC Return).
    2. **`Pin 2`:** `5.0 V` buffered `SSR_PWM` (`5 Hz` time-proportioning PID output from `GPIO 8`).
  - The MCU's `SSR_PWM` output (`GPIO 8`) shall be buffered to **`5.0 V` (`24 mA` drive) via a `TI SN74AHCT1G125DBVR` (`U8`, `SOT-23-5`, LCSC `C7484`, `Pin 1 ~{OE} = GND`)** powered from `+5V` (`VCC`), with a **`10 kΩ` (`0805`) safety pull-down resistor (`R11`)** at the buffer input (ensuring the heater SSR is strictly OFF during MCU reset) and a **`33 Ω` (`0805` `1%`, LCSC `C17561`) series protection resistor** at the `J10` output pin so the SSR receives `~4.5 V` at `15 mA` load (consolidating BOM lines with the `33 Ω` `FSPI` damping resistors on `J13`).
- **`REQ-PER-02` (Addressable RGB Status Strip with `5.0 V` Level Shifter — `J14`):**
  - A 3-pin right-angle outward-facing **`JST-XH` (`S3B-XH-A`, LCSC `C157928`)** connector (`J14`) on the top edge shall provide:
    1. **`Pin 1 (Bottom, ▽)`:** `GND`.
    2. **`Pin 2 (Center)`:** `5.0 V` buffered `LED_DOUT` (`SK6812` / `WS2812B` data from `GPIO 48`).
    3. **`Pin 3 (Top)`:** `+5V` (`VCC`), decoupled locally by a **`22 µF` (`25 V`, `0805` `X5R`, LCSC `C45783`) ceramic bulk capacitor** right at `J14`.
  - To satisfy the `SK6812` logic-high threshold ($V_{IH(\min)} = 0.7 \times V_{DD} = 3.50\text{ V}$ at `V_DD = 5.0 V`), `GPIO 48` shall be shifted to **`5.0 V` via a `TI SN74AHCT1G125DBVR` (`U10`, `SOT-23-5`, LCSC `C7484`, `Pin 1 ~{OE} = GND`)** followed by an **`R1 = 330 Ω` (`0805`, LCSC `C17630`) series data termination resistor**.
- **`REQ-PER-03` (High-Speed `80 MHz` `FSPI` Color IPS TFT Display Interface — `J13`):**
  - To drive a **`2.8"` (`320×240`) or `3.5"` (`480×320`) Color IPS TFT Display (`ST7789` / `ILI9341` / `ILI9488`)** rendering live color `BT`/`ET`/`RoR` roast curves, `J13` shall be an **8-pin right-angle outward-facing `JST-XH` (`S8B-XH-A(LF)(SN)`, `2.50 mm` pitch, LCSC `C157914`)** on the right edge wired directly to `U1`'s bottom-edge `FSPI` (`SPI2` IOMUX) pins (`Pins 18–23`) in nested zero-crossing order:
    1. **`Pin 1 (Bottom, ▽)`:** `GND` (Display Ground).
    2. **`Pin 2`:** `+3V3` (Display Logic/Backlight Supply, decoupled by local `10 µF` + `100 nF` MLCC).
    3. **`Pin 3`:** `DISP_CS` (`GPIO 10` / `FSPICS0`, pulled high via `10 kΩ` to `+3V3`).
    4. **`Pin 4`:** `DISP_MOSI` (`GPIO 11` / `FSPID` via `33 Ω` series damping resistor).
    5. **`Pin 5`:** `DISP_SCK` (`GPIO 12` / `FSPICLK` via `33 Ω` series damping resistor).
    6. **`Pin 6`:** `DISP_RST` (`GPIO 13`, Hardware Reset).
    7. **`Pin 7`:** `DISP_DC` (`GPIO 14`, Data/Command select).
    8. **`Pin 8 (Top)`:** `DISP_BLK` (`GPIO 21`, LEDC PWM Backlight brightness control).
- **`REQ-PER-04` (Capacitive Touchscreen `I2C` (`FT6336`) / Auxiliary Interface — `J15`):**
  - A 6-pin right-angle outward-facing **`JST-XH` (`S6B-XH-A`, LCSC `C157919`)** connector (`J15`) on the top-right edge aligned 1:1 with `U1`'s right-edge pins (`Pins 32–35` / `GPIO 39–42`) shall provide the **`I2C` + Interrupt/Reset interface for the `2.8"`/`3.5"` display's `FT6336U` / `CST816S` glass capacitive touch controller** (and remain backward-compatible with 4-pin `I2C` displays/sensors):
    1. **`Pin 1 (Bottom, ▽)`:** `GND`.
    2. **`Pin 2`:** `+3V3` (decoupled by local `100 nF` MLCC).
    3. **`Pin 3`:** `CTP_RST` (`GPIO 39` via `470 Ω` series protection resistor; capacitive touch reset).
    4. **`Pin 4`:** `CTP_INT` (`GPIO 40` via `470 Ω` series protection resistor; active-low touch interrupt input).
    5. **`Pin 5`:** `CTP_SDA` / `I2C_SDA` (`GPIO 41`, pulled up to `+3V3` via **`R13 = 4.7 kΩ` `0805`**, LCSC `C17673`).
    6. **`Pin 6 (Top)`:** `CTP_SCL` / `I2C_SCL` (`GPIO 42`, pulled up to `+3V3` via **`R12 = 4.7 kΩ` `0805`**, LCSC `C17673`).
- **`REQ-PER-05` (`NS4168` `2.5 W` Digital I2S Class-D Audio Amplifier & Speaker Header — `LS1` & `U7`):**
  - Instead of a narrow-band piezo/magnetic buzzer or analog PWM amplifier, the board shall integrate a **`2.00 mm` `JST-PH` speaker header (`LS1`, `S2B-PH-K-S`, paired with the loose pre-wired `4 Ω / 3 W` enclosed cavity speaker `SPK-4028-4R3W-PH2.0`)** on the left side of the PCB driven by an on-board **`NS4168` (`U7`, `ESOP-8-EP`, `2.5 W` Digital I2S Class-D Audio Power Amplifier, LCSC `C910588`)** powered from `+5.0 V` (`VCC`):
    1. **True 16/24-Bit Digital I2S Audio (`8 kHz – 96 kHz`):** Eliminates all analog input RC filter passives (`R27`, `R28`, `R29`, `C21`) and immunity to fan/ESC PWM and buck switching noise.
    2. **3-Wire I2S Bus:** Driven from `GPIO 4` (`I2S_LRCLK` on `U1.4`), `GPIO 5` (`I2S_DIN` on `U1.5`), and `GPIO 18` (`I2S_BCLK` on `U1.11`), with `10 µF` (`C18`) + `1 µF` (`C19`) supply decoupling on Pin 6 (`VDD`) and thermal Pad 9 (`EP`) stitched directly to `/GND`.
    3. **Zero Idle Hum/Current:** `NS4168` Pin 1 (`CTRL`) is pulled up to `+5V` (`VCC`) via `R30 = 10 kΩ` (`0805`) to select the Left I2S channel and automatically enters `< 1 µA` sleep whenever the ESP32-S3 stops the I2S clocks (`I2S_BCLK` / `I2S_LRCLK`).
    4. **Direct Differential `BTL` Speaker Connection:** `NS4168` Pin 5 (`VoN`) and Pin 8 (`VoP`) connect directly across `LS1` (`4 Ω`) with **`≥ 0.50 mm` trace width** (filterless Class-D output requiring no external LC filter or DC-blocking capacitors).
    5. **Permanent-Magnet Keepout Rule (`≥ 10–15 mm` Clearance from `L1` & `U3`):** Because the loose `LS1` speaker contains a permanent magnet and generates an AC voice-coil magnetic field during playback, the speaker **must** maintain **`≥ 10–15 mm` edge-to-edge clearance** from the buck power inductor **`L1`** (preventing DC magnetic bias/saturation of `L1`'s ferrite core) and from the **`U3` (`ADS1220IPWR`)** differential thermocouple traces (preventing magnetic induction into microvolt thermocouple loops).
- **`REQ-PER-06` (On-Board `0805` Diagnostic Status LEDs — `D6`–`D9`):**
  - Four `0805` status LEDs with `2.2 kΩ` current-limiting resistors (`R14`–`R17`, LCSC `C17520`) shall provide immediate visual diagnostics (each using a distinct JLCPCB Basic color):
    - **`D6` (Green — `5V`, LCSC `C2297`):** `+5.0 VDC` synchronous buck converter (`U5`) output good.
    - **`D7` (Yellow/Amber — `3V3`, LCSC `C2296`):** `+3.3 VDC` LDO regulator (`U2`) output good.
    - **`D8` (Red — `SSR`, LCSC `C84256`):** Driven from `GPIO 8` (`SSR_PWM`) via `U8` (`SSR_5V`) to indicate heater `SSR` activity (red = heat).
    - **`D9` (White — `FAN`, LCSC `C34499`):** Driven from `GPIO 9` (`FAN_PWM`) via `U9` (`FAN_5V`) to indicate `FAN` / `ESC` PWM duty cycle (white = airflow).

---

## 7. Connector Perimeter Zoning, Mechanical & DFM Requirements (`REQ-MECH`)

- **`REQ-MECH-01` (Zero-Crossing 4-Edge Functional Connector Perimeter Zoning):**
  - The board shall use **zero** unshrouded `2.54 mm` pin headers. Every external wire connection shall use heavy **`5.08 mm` power screw terminals (`Kangnex WJ500V-5.08`)**, compact **`3.50 mm` thermocouple screw terminals (`KF350-3.5-2P` / `WJ126V-3.5-2P`)**, or keyed, polarized **Right-Angle Outward-Facing `JST-XH` (`S*B-XH-A`, `2.50 mm` pitch) Shrouded Headers**, distributed by functional zone around the board perimeter so that **zero signal traces cross**:
    1. **Top Edge (USB-C & RF Zone):**
       - **`J1` (`USB-C` 16P):** Top-left edge (`GPIO 19/20`).
       - **`U1` (`ESP32-S3-WROOM-1-N16R8`):** Top-center/right edge with lateral antenna keepout.
       - **`J14` (`SK6812` `S3B-XH-A` 3P, outward-facing Up):** Addressable RGB Status Strip on the top edge (fed by `U1` `Pin 25` / `GPIO 48` via `U10`).
    2. **Left Edge & Left Zone (Audio, SSR & Power Regulation Zone):**
       - **`LS1` (`S2B-PH-K-S` `2.00 mm` `JST-PH` Speaker Header) & `U7` (`NS4168` Digital I2S Class-D Amp):** Placed in the upper-left zone (`≥ 15 mm` clear of `L1` and `U3`), fed directly by `U1` Left-Edge `Pins 4, 5, 11` (`GPIO 4, 5, 18`).
       - **`J10` (`SSR` `S2B-XH-A` 2P, outward-facing Down):** Placed on the bottom-left edge adjacent to `U8`, fed from `U1` `Pin 12` (`GPIO 8 = SSR_PWM`) via `U8`.
       - **`U5` (`LMR51430` `24V→5V` Buck) & `U2` (`AZ1117CH-3.3` LDO):** Placed in the upper-left / lower-left power regulation zone.
    3. **Bottom Edge (Thermocouple Sensor & Fan/ESC Actuator Zone — Left to Right):**
       - **`J3` (`BT` `KF350-3.5-2P`):** Beans Thermocouple (`BT-`, `BT+` directly below `U3` `ADS1220` left inputs `AIN3/AIN2`).
       - **`J4` (`ET` `KF350-3.5-2P`):** Exhaust Thermocouple (`ET-`, `ET+` directly below `U3` `ADS1220` right inputs `AIN1/AIN0`).
       - **`J16` (`ESC` `S4B-XH-A` 4P, outward-facing Down):** Placed along the bottom edge between `J10` and `J11` adjacent to `U9` and `Q1`, fed from `U1` `Pin 17` (`GPIO 9 = FAN_PWM`) via `U9`.
       - **`J11` (`24V/FAN` `WJ500V-5.08-04P`):** Bottom-right edge (`24V+`, `GND`, `FAN+`, `FAN-`), immediately adjacent to `Q1` and `J16`.
    4. **Right Edge (Front-Panel UI Harness Zone — Bottom to Top):**
       - **`J13` (`DISPLAY` `S8B-XH-A` 8P, outward-facing Right):** `80 MHz` `FSPI` Color IPS TFT Display (fed by `U1` Bottom-Edge `Pins 18–23`).
       - **`J15` (`TOUCH` `S6B-XH-A` 6P, outward-facing Right):** `FT6336` Capacitive Touchscreen `I2C` + `INT`/`RST` (fed horizontally by `U1` Right-Edge `Pins 32–35`).
       - **`J17` (`CAN BUS` `B2B-PH-K` 2P, vertical top-entry):** `CANH`/`CANL` CAN bus header between `J15` and `J13` (fed by `U4` `SN65HVD230DR`, `GPIO 38/44`).
- **`REQ-MECH-02` (Compact Board Outline `66.0 mm × 62.0 mm` (`40.92 cm²`) & 4 Corner `M3` Mounting Holes):**
  - The board outline shall be **`66.0 mm × 62.0 mm`** (`40.92 cm²` — `22%` smaller area than `75.0 × 70.0 mm` and `38%` smaller than the `80.8 × 81.2 mm` `legacy V01` carrier, while providing full mechanical clearance for the bottom-edge connectors `J10, J16, J11`, the right-edge UI connectors `J13, J15`, the top-edge `J1, J14` connectors, the left-edge `LS1, J12, J3, J4` connectors, and the 4 corner `M3` mounting holes on `59.0 × 55.0 mm` centers) with `R = 2.0 mm` rounded corners on `Edge.Cuts`.
  - Four **`3.2 mm` non-plated `M3` mounting holes (`H1`–`H4`)** with `6.4 mm` keepout pads **must** be placed at the four corners of the PCB (`3.50 mm` inset from the corner edges).
- **`REQ-MECH-03` (PCBA Optical Alignment Fiducials, Silkscreen Polarity & PCBWay `B.SilkS` Serial Placeholder):**
  - Three **`1.0 mm` bare-copper SMT fiducial markers (`FID1`–`FID3` with `2.0 mm` solder-mask opening and keepout)** shall be placed near three corners on `F.Cu` for automated pick-and-place vision alignment.
  - Every connector pin (`J3`, `J4`, `J10`, `J11`, `J13`, `J14`, `J15`, `J16`), speaker polarity (`LS1` `+`/`-`), polarized diode/LED cathode (`D1`–`D3`, `D6`–`D9`), IC Pin 1 (`U1`–`U3`, `U5`–`U10`), and solder jumper (`JP1`) shall have an explicit, unambiguous silkscreen legend on `F.SilkS` unobscured by solder mask openings.
  - **PCBWay Bottom-Silkscreen Production Code Placeholder (`WWYY-XXXXXX` on `B.SilkS`):** Per PCBWay manufacturing guidelines for the _"Remove Product No. → Specify a location"_ option, the **Bottom Silkscreen (`B.SilkS`)** shall include an explicit **`WWYY-XXXXXX` serial/batch number placeholder text string** inside a clear unobstructed area on the back of the board so PCBWay stamps their internal production tracking number on `B.SilkS` rather than on the top silkscreen (`F.SilkS`).

---

## 8. Component Safe Operating Area (SOA) & Derating Verification Matrix (`REQ-SOA`)

Every component on `RoastVortex One` is verified to operate well within its absolute maximum voltage, current, and power ratings:

| Ref         | Part Number (`LCSC`)                                          | Parameter         |   Max Rating (Datasheet)   |  Actual Operating Stress on `RoastVortex One`  | Safety Margin  |
| :---------- | :------------------------------------------------------------ | :---------------- | :------------------------: | :---------------------------------------: | :------------: |
| **`U1`**    | `ESP32-S3-WROOM-1-N16R8` (`C2913202`)                         | Supply / Temp     |     `3.6 V` / `+65 °C`     |  `3.30 V` / `~23 °C` forced-air ambient   |  **`+42 °C`**  |
| **`U5`**    | `TI LMR51430XDDCR` (`C5185863`)                               | $V_{IN}$ / $I_O$  | `42 V` abs (`36 V`) / `3A` | `24.0 V` (`≤ 31 V` clamped) / `≤ 0.93 A`  | **`> 3.2× I`** |
| **`L1`**    | `SWPA4030S100MT` `10 µH` (`C38117`)                           | $I_{\text{sat}}$  |    `2.40 A` saturation     |       `0.93 A` peak (`~0.35 A` avg)       | **`> 2.5× I`** |
| **`U2`**    | `AZ1117CH-3.3TRG1` (`C92102`)                                 | $I_O$ / $P_D$     | `1.0 A` / `~1.5 W` (`SOT`) |  `0.38 A` peak (`0.13 A` avg) / `0.22 W`  | **`> 4.5× P`** |
| **`U3`**    | `TI ADS1220IPWR` (`C48263`)                                   | $I_{\text{IN}}$   |  `±10 mA` max pin current  | `< 5 mA` fault (`470 Ω` + `PESD5V0S1BA`)  | **`> 2.0× I`** |
| **`U7`**    | `NS4168` I2S Class-D Amp (`C910588`)                          | $V_{DD}$ / $P_O$  | `5.5 V` / `2.5 W` (`4 Ω`)  |  `5.0 V` / `≤ 0.5 W` into `LS1` (`4 Ω`)   | **`> 3.0× P`** |
| **`LS1`**   | `S2B-PH-K-S` header + loose `SPK-4028-4R3W-PH2.0` (`C173752`) | $P_{\max}$ / Temp |      `3 W` / `85 °C`       | `≤ 0.5 W` brief chime / `~23 °C` ambient  | **`> 6.0× P`** |
| **`U8–10`** | `TI SN74AHCT1G125DBVR` (`C7484`)                              | $V_{CC}$ / $I_O$  |     `5.5 V` / `±25 mA`     |   `5.0 V` / `≤ 15 mA` (`SSR`), `< 1 mA`   | **`> 1.6× I`** |
| **`Q1`**    | `AOD4184A` MOSFET (`C99124`)                                  | $V_{DS}$ / $I_D$  |  `40 V` / `50 A` (`8 mΩ`)  |  `24 V` / `0.81 A` cont (`4.59 A` stall)  | **`> 10× I`**  |
| **`F1`**    | `mSMD050-33V` PTC (`C70112`)                                  | $V_{\max}$/$I_H$  |  `33 VDC` / `500 mA` hold  |   `24.0 VDC` / `~240 mA` max buck input   | **`> 2.0× I`** |
| **`D4`**    | `SMBJ28CA` Bi-Dir TVS (`C115825`)                             | $P_{PP}$ / $V_R$  | `600 W` / `28 V` (`31V` B) |  `24.0 VDC` (`0 mA` in reverse polarity)  |  **`600 W`**   |
| **`D1–D3`** | `SS34` Schottky (`C8678`)                                     | $V_R$ / $I_F$     |      `40 V` / `3.0 A`      | `24 V` / `0.81 A` (`D1`), `0.24 A` (`D3`) | **`> 3.7× I`** |
| **`C_24V`** | `10 µF 50V 1206 X7R` (`C89632`)                               | $V_{\text{DC}}$   |          `50 VDC`          |                `24.0 VDC`                 | **`> 2.0× V`** |
| **`C_5V`**  | `22 µF 25V 0805 X5R` (`C45783`)                               | $V_{\text{DC}}$   |          `25 VDC`          |           `5.0 VDC` / `3.3 VDC`           | **`≥ 5.0× V`** |

---

## 9. Hardware Verification & Manufacturing Plan (`REQ-VER`)

- **`REQ-VER-01` (Hardware Reference for External Firmware):**
  - Firmware is maintained separately in the main RoastVortex project. The pin map in `REQ-MCU-06` and [`Pinout.md`](./Pinout.md) is the authoritative hardware reference for the RoastVortex Core firmware target, including:
    1. `SPI3` driver for the 24-bit `ADS1220IPWR` (`U3`) in `SPI Mode 1` (`20 SPS` `50/60 Hz` FIR rejection + internal cold-junction compensation + `10 µA` `BCS` open-probe safety cutoff).
    2. `FSPI` (`SPI2` `80 MHz` IOMUX) display driver (`ST7789` / `ILI9341` / `ST7796S`) + `I2C` (`FT6336U`) capacitive touch driver.
    3. 3-wire Digital I2S (`I2S_LRCLK` `GPIO 4`, `I2S_DIN` `GPIO 5`, `I2S_BCLK` `GPIO 18`) driver for the `NS4168` Class-D speaker amplifier (`U7`).
- **`REQ-VER-02` (Automated KiCad 10 DRC & Schematic Parity Gate):**
  - Running `kicad-cli pcb drc --schematic-parity --severity-error --exit-code-violations Source/RoastVortexOne.kicad_pcb` must exit with code `0` and report:
    - **`0 DRC violations`** (`clearance ≥ 0.20 mm`, `track width ≥ 0.25 mm`, `hole clearance ≥ 0.25 mm`, `0 crossing tracks`, `0 courtyard overlaps`).
    - **`0 unconnected items`**.
    - **`0 schematic parity issues`** between `Source/RoastVortexOne.kicad_sch` and `Source/RoastVortexOne.kicad_pcb`.
- **`REQ-VER-03` (Copper Cross-Section & Netlist Audit):**
  - All power and actuator nets (`+24V`, `FAN+`, `FAN-`, `GND`, `+5V`, `+3V3`, `+3V3_A`, `SPK_P`, `SPK_N`) are verified in the original design flow to meet their minimum trace widths (`REQ-FAN-03` & `REQ-PER-05`) and zero-crossing routing constraints (`REQ-MCU-06`).
- **`REQ-VER-04` (Manufacturing Bundle Generation):**
  - Running `./scripts/export-manufacturing.sh` regenerates the manufacturing package in `Gerbers/` and `Docs/`:
    1. `Gerbers/RoastVortexOne-gerbers.zip` (9 Gerber layers + separated `PTH`/`NPTH` Excellon drill files), plus `Gerbers/RoastVortexOne-drl.rpt` drill report.
    2. `Gerbers/RoastVortexOne-pcbway-bom.csv` and `Gerbers/RoastVortexOne-jlcpcb-bom.csv` (verified in-stock LCSC part numbers matching each fabricator's BOM template).
    3. `Gerbers/RoastVortexOne-pos.csv`, `Gerbers/RoastVortexOne-pos-all.csv`, and `Gerbers/RoastVortexOne-jlcpcb-cpl.csv` (top-side centroid / pick-and-place coordinates in `mm`).
    4. `Docs/RoastVortexOne-Schematic.pdf`, `Images/pcb-top.png`, `Images/pcb-bottom.png`, `Images/pcb-iso.png`.

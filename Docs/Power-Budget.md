# RoastVortex One — 24 V Power-Budget & Power-Tree Architecture

This document details every power stage on the **`RoastVortex One` All-in-One `24 VDC` SMD Controller PCB** (`../Source/`), the hierarchical power tree (`+24V` → `/BUCK_VIN` → `/VCC (+5.0V)` → `/+3V3` → `/+3V3_A`), every individual consumer attached to each stage, and their expected **idle, typical roasting, and worst-case peak current and power draw**.

---

## 1. Power-Tree Overview

```text
External Mean Well LRS-75-24 (24.0 VDC / 3.2 A / 76.8 W)
  │
  ├─► [Stage 1: +24V Primary High-Current Bus] (J11 Pin 1 -> Pin 3 via F2 mSMD110-33V 1.1A PTC, clamped by D4 SMBJ28CA 600W TVS)
  │     ├──► J11 Pins 3–4 (FAN+ / FAN- via Q1 AOD4184A + D1 SS34): Mabuchi RS-385SH-2270 24V Blower (or 6S ESC powered from J11 Pins 1–2)
  │     └──► F1 (mSMD050-33V 500 mA PTC) ──► D3 (SS34 Schottky) ──► [Stage 2: /BUCK_VIN (~23.6V Protected Logic Input)]
  │                                                                     │
  │                                                                     ▼
  │                                                   U5: TI LMR51430XDDCR (24V -> 5.0V, 3.0A, 1.1 MHz Sync Buck, ~91% eff.)
  │                                                                     │
  ├─► J1 (USB-C VBUS +5V) ──► D2 (SS34 OR-ing Schottky) ────────────────┴──► [Stage 3: /VCC (+5.0 VDC) Rail] (TP3)
                                                                               ├──► D6 (5V Green Status LED + R14 2.2kΩ)
                                                                               ├──► U7 (NS4168 2.5W I2S Class-D Amp) ──► LS1 (4Ω 3W Speaker)
                                                                               ├──► U8 (SN74AHCT1G125) ──► J10 (SSR-25DA) + D8 (SSR Red LED)
                                                                               ├──► U9 (SN74AHCT1G125) ──► Q1 Gate + J16 (ESC PWM) + D9 (FAN White LED)
                                                                               ├──► U10 (SN74AHCT1G125) + J14 Pin 3 ──► 8× SK6812 RGB LED Strip
                                                                               ├──► JP1 (Normally-Open Solder Jumper) ──► J16 Pin 2 (Opto ESC 5V)
                                                                               └──► U2: Diodes Inc. AZ1117CH-3.3TRG1 (5.0V -> 3.3V, 1.0A LDO)
                                                                                      │
                                                                                      ▼
                                                                             [Stage 4: /+3V3 (+3.3 VDC Digital/RF Rail)] (TP4)
                                                                               ├──► D7 (3V3 Amber Status LED + R15 2.2kΩ)
                                                                               ├──► U1 (ESP32-S3-WROOM-1-N16R8 MCU + Wi-Fi + 16MB Flash + 8MB PSRAM)
                                                                               ├──► J13 Pin 2 (80 MHz FSPI 2.8"/3.5" Color IPS TFT Display + Backlight)
                                                                               ├──► J15 Pin 2 (FT6336U / CST816S Capacitive Touch Controller / I2C)
                                                                               ├──► U3 Pin 13 (ADS1220IPWR DVDD Digital Core + SPI3 Interface)
                                                                               └──► R22 (10 Ω RC Filter) + C17 (10 µF) + C8 (100 nF)
                                                                                      │
                                                                                      ▼
                                                                             [Stage 5: /+3V3_A (+3.3 VDC Filtered Analog Rail)] (TP5)
                                                                               ├──► U3 Pin 12 (ADS1220IPWR AVDD 24-Bit Analog Modulator & 32× PGA)
                                                                               └──► R7 (22 kΩ) + R3 (10 kΩ) ──► /TC_VBIAS (+1.031V Bias, TP6)
```

---

## 2. Stage-by-Stage Consumer Breakdown

### Stage 1 — `+24V` Primary High-Current Actuator Bus (`J11` Pin 1 → `J11` Pin 3)

- **Source:** External **`Mean Well LRS-75-24`** (`24.0 VDC`, `3.2 A` continuous / `76.8 W` rated).
- **On-Board Protection:** `D4` (`SMBJ28CA` `600 W` bidirectional TVS diode across `24V+` and `GND`), plus `F2` (`mSMD110-33V`, `1.1 A` hold / `2.2 A` trip `1812` PTC) in series with `J11` Pin 3 (`FAN+`) to protect the brushed-motor branch against a locked-rotor stall. For a high-current brushless ESC, feed power from `J11` Pin 1 (`+24V IN`) / Pin 2 (`GND`) rather than through `F2`.
- **Low-Side Switch:** `Q1` (`AOD4184A` `40 V / 50 A` `8 mΩ` MOSFET) + `D1` (`SS34` `40 V / 3 A` flyback Schottky).

| Consumer / Sub-Circuit                                              |               Ref / Connector                | Operating Condition                                                 |   Idle Draw (`@ 24V`)   |     Typical Roast Draw (`@ 24V`)      |                Peak / Stall Draw (`@ 24V`)                |                   Power (`Typ / Peak`)                    |
| :------------------------------------------------------------------ | :------------------------------------------: | :------------------------------------------------------------------ | :---------------------: | :-----------------------------------: | :-------------------------------------------------------: | :-------------------------------------------------------: |
| **Brushed 24V Blower Motor** (`Mabuchi RS-385SH-2270`, Option A)    | `J11` Pins 3–4 (`FAN+` / `FAN-`), `Q1`, `D1` | `250 Hz` PWM (`45–85%` duty during roast; brief spin-up stall)      |         `0 mA`          |          **`450 – 810 mA`**           |   **`4,590 mA`** _(brief `< 150 ms` rotor start/stall)_   |          `10.8–19.4 W` typ / `110 W` brief stall          |
| **Brushless 6S Blower ESC** (Option B alternative to brushed motor) |      `J11` Pins 3 & 2 (`FAN+` / `GND`)       | External 3-phase `BLHeli_S` / `AM32` ESC + `2206`/`2212` motor      |        `~15 mA`         |         **`500 – 1,200 mA`**          |                      **`3,000 mA`**                       |              `12.0–28.8 W` typ / `72 W` peak              |
| **Bidirectional TVS Clamp** (`SMBJ28CA`)                            |                     `D4`                     | Standby leakage at `24.0 VDC`                                       | `< 0.005 mA` (`< 5 µA`) |             `< 0.005 mA`              |                 Clamps `> 31.1 V` spikes                  |                        `< 0.1 mW`                         |
| **Downstream Logic Buck Input** (`Stage 2` via `F1` & `D3`)         |              `F1` → `D3` → `U5`              | Reflected `24 VDC` current feeding `U5` (`LMR51430` at `~91%` eff.) |      **`~30 mA`**       |             **`~80 mA`**              |     **`~235 mA`** _(all `5V` + `3.3V` loads at max)_      |       `0.72 W` idle / `1.92 W` typ / `5.64 W` peak        |
| **STAGE 1 TOTAL (`+24V` Rail)**                                     |               **`J11` Pin 1**                | **Combined System `24 VDC` Input**                                  | **`~30 mA` (`0.72 W`)** | **`~530 – 890 mA` (`12.7 – 21.4 W`)** | **`~4.83 A` brief start / `1.05 A` cont. max (`25.2 W`)** | **`< 33%` of `LRS-75-24` (`76.8 W`) continuous capacity** |

---

### Stage 2 — `/BUCK_VIN` Protected Buck Input Stage (`~23.6 VDC`, `TP2`)

- **Path:** `J11` Pin 1 (`+24V`) → `F1` (`TECHFUSE mSMD050-33V`, `500 mA` hold / `1.0 A` trip `1812` PTC) → `D3` (`SS34` `40 V / 3 A` reverse-polarity Schottky) → `/BUCK_VIN` (`C13`, `C15` `2 × 10 µF 50V 1206` + `C14` `100 nF`) → `U5` Pin 3 (`VIN`).
- **Purpose:** Isolates all logic, audio, display, and LED stages from motor transients and reverse-polarity wiring, and trips `F1` if an external `5V` or `3.3V` peripheral cable is shorted.

| Consumer / Element                                        |          Ref          | Voltage Drop / Efficiency        |        Idle Current (`@ 24V`)        |   Typical Roast Current (`@ 24V`)    |          Max Peak Current (`@ 24V`)           |                Component Dissipation                |
| :-------------------------------------------------------- | :-------------------: | :------------------------------- | :----------------------------------: | :----------------------------------: | :-------------------------------------------: | :-------------------------------------------------: |
| **Resettable PTC Fuse** (`mSMD050-33V`, `R ≈ 0.7 Ω`)      |         `F1`          | `ΔV ≈ 56 mV` typ (`165 mV` peak) |               `~30 mA`               |               `~80 mA`               |    **`~235 mA`** (`47%` of `500 mA` hold)     |             `4.5 mW` typ / `39 mW` peak             |
| **Reverse-Polarity Schottky** (`SS34`)                    |         `D3`          | `V_F ≈ 0.38 V`                   |               `~30 mA`               |               `~80 mA`               |   **`~235 mA`** (`7.8%` of `3.0 A` rating)    |             `30 mW` typ / `89 mW` peak              |
| **Synchronous Buck Converter Input** (`TI LMR51430XDDCR`) | `U5` + `L1` (`10 µH`) | `23.6 V → 5.08 V` (`η ≈ 90–92%`) | `~30 mA` (delivering `~130 mA @ 5V`) | `~80 mA` (delivering `~350 mA @ 5V`) | **`~235 mA`** (delivering **`~965 mA @ 5V`**) | `~0.17 W` typ / `~0.48 W` peak (across `U5` + `L1`) |

---

### Stage 3 — `/VCC` (`+5.0 VDC`) Synchronous Buck Stage (`U5` Output / `D2` USB-C OR-ing, `TP3`)

- **Regulator:** **`U5` (`TI LMR51430XDDCR`)** (`3.0 A` continuous rating, `1.1 MHz`, $V_{\text{OUT}} = 0.60\text{ V} \times (1 + 68\text{ k}\Omega / 9.1\text{ k}\Omega) = \mathbf{5.08\text{ V}}$) or USB-C `VBUS` via **`D2` (`SS34`)** when flashing over USB without `24V`.
- **Output Capacitance:** `C1`, `C16`, `C12` (`3 × 22 µF 25V X5R 0805`) + local `100 nF` bypass caps (`C2`, `C6`, `C8`, `C14`, `C18`, `C19`, `C20`, `C22`).

| Consumer / Sub-Circuit                                     |                                              Ref / Connector                                              | Operating Condition                                                                                          |      Idle Draw (`@ 5.0V`)      |            Typical Roast Draw (`@ 5.0V`)             |            Peak Draw (`@ 5.0V`)            |                   Power (`Typ / Peak @ 5.0V`)                   |
| :--------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------: | :----------------------------------------------------------------------------------------------------------- | :----------------------------: | :--------------------------------------------------: | :----------------------------------------: | :-------------------------------------------------------------: |
| **Downstream `+3.3V` LDO Input** (`Stage 4`)               |                                   `U2` (`AZ1117CH-3.3TRG1` Pin 3 `VIN`)                                   | `I_IN(U2) = I_OUT(+3V3) + I_Q(5 mA)`                                                                         |            `~95 mA`            |                    **`~165 mA`**                     | **`~425 mA`** _(Wi-Fi TX burst + IPS TFT)_ |                  `0.83 W` typ / `2.13 W` peak                   |
| **`5V` Power-Good Status LED** (Green `0805`)              |                                          `D6` + `R14` (`2.2 kΩ`)                                          | Continuous when `+5V` active ($V_F \approx 2.1\text{ V}$)                                                    |          **`1.3 mA`**          |                     **`1.3 mA`**                     |                **`1.3 mA`**                |                            `6.5 mW`                             |
| **Heater SSR `5V` CMOS Buffer + `SSR` LED**                |                  `U8` (`SN74AHCT1G125`), `J10` (`SSR`), `D8` (Red LED + `R16 = 2.2 kΩ`)                   | Drives `SSR-25DA` input (`~12 mA @ 5V`) + `D8` (`1.4 mA`) at `0–85%` duty                                    |           `0.01 mA`            |          **`~10 mA`** _(avg at `75%` duty)_          |          **`~15 mA`** _(100% ON)_          |                   `50 mW` typ / `75 mW` peak                    |
| **Fan/ESC `5V` CMOS Buffer + `FAN` LED**                   | `U9` (`SN74AHCT1G125`), `Q1` Gate (`R8 = 100 Ω`), `J16` (`R9 = 100 Ω`), `D9` (White LED + `R17 = 2.2 kΩ`) | `250 Hz` gate drive into `Q1` (`< 0.1 mA` avg) + `D9` (`1.0 mA`) + `J16` ESC signal (`< 1 mA`)               |           `0.01 mA`            |                    **`~1.2 mA`**                     |               **`~2.5 mA`**                |                   `6 mW` typ / `12.5 mW` peak                   |
| **Addressable RGB LED Strip + `5V` Buffer** (`8 × SK6812`) |                         `U10` (`SN74AHCT1G125`), `R1` (`330 Ω`), `J14` (`SK6812`)                         | 8 LEDs on `J14`: dim idle blue (`~30 mA`), phase progress bar (`~120 mA`), or full white/rainbow (`~280 mA`) |          **`~30 mA`**          |                    **`~120 mA`**                     |  **`~280 mA`** _(8 LEDs max brightness)_   |                  `0.60 W` typ / `1.40 W` peak                   |
| **`2.5 W` Digital I2S Class-D Audio Amplifier & Speaker**  |                  `U7` (`NS4168` `ESOP-8-EP`) + `LS1` (`SPK-4028-4R3W-PH2.0` `4 Ω / 3 W`)                  | Auto-shutdown (`< 1 µA`) when I2S clocks stop; active only during milestone chimes (`~0.5 W` into `4 Ω`)     | **`< 0.01 mA`** _(auto-sleep)_ | **`~45 mA`** _(during alert tone; `0 mA` otherwise)_ | **`~220 mA`** _(peak `0.9 W` chime crest)_ |            `0 W` silent / `1.10 W` brief chime peak             |
| **External ESC Opto `+5V` Jumper**                         |                                            `JP1` → `J16` Pin 2                                            | Normally **OPEN** (`0 mA`); only bridged if an opto-isolated ESC requires `+5V`                              |             `0 mA`             |                        `0 mA`                        |     `0 mA` _(or `~15 mA` if bridged)_      |                              `0 W`                              |
| **STAGE 3 TOTAL (`/VCC` `+5.0V` Rail)**                    |                                          **`U5` Output (`TP3`)**                                          | **Total `+5.0 VDC` Load**                                                                                    |    **`~126 mA` (`0.63 W`)**    |               **`~348 mA` (`1.74 W`)**               |          **`~964 mA` (`4.82 W`)**          | **`32.1%` of `U5`'s `3.0 A` continuous rating (`> 3×` margin)** |

---

### Stage 4 — `/+3V3` (`+3.3 VDC`) MLCC-Stable Digital & RF LDO Stage (`U2` Output, `TP4`)

- **Regulator:** **`U2` (`Diodes Inc. AZ1117CH-3.3TRG1`)** (`SOT-223-3`, `800 mA – 1.0 A` continuous rating, internally compensated for low-ESR ceramic MLCCs `C2`, `C3`, `C4`).
- **Thermal Dissipation Across `U2`:** $P_D = (5.0\text{ V} - 3.3\text{ V}) \times I_{\text{+3V3}} = 1.7\text{ V} \times I_{\text{+3V3}}$.

| Consumer / Sub-Circuit                                                   |                   Ref / Connector                    | Operating Condition                                                                                             |            Idle Draw (`@ 3.3V`)             |          Typical Roast Draw (`@ 3.3V`)          |           Peak Draw (`@ 3.3V`)            |               Power (`Typ / Peak @ 3.3V`)                |
| :----------------------------------------------------------------------- | :--------------------------------------------------: | :-------------------------------------------------------------------------------------------------------------- | :-----------------------------------------: | :---------------------------------------------: | :---------------------------------------: | :------------------------------------------------------: |
| **`ESP32-S3-WROOM-1-N16R8` MCU + Wi-Fi + PSRAM**                         |            `U1` Pin 2 (`3V3`), `C5`, `C6`            | Dual-core `240 MHz` + `8 MB` Octal PSRAM + active Wi-Fi STA (`10 Hz` WebSocket + `0.5 Hz` MQTT)                 | **`~85 mA`** _(Wi-Fi modem-sleep / listen)_ | **`~115 mA`** _(continuous Wi-Fi + `10 Hz` WS)_ | **`~340 mA`** _(802.11n TX packet burst)_ |               `0.38 W` typ / `1.12 W` peak               |
| **`3V3` Power-Good Status LED** (Amber `0805`)                           |               `D7` + `R15` (`2.2 kΩ`)                | Continuous when `+3.3V` active ($V_F \approx 2.0\text{ V}$)                                                     |                **`0.6 mA`**                 |                  **`0.6 mA`**                   |               **`0.6 mA`**                |                         `2.0 mW`                         |
| **SPI Color IPS TFT Display (`2.8"` / `3.5"`) or OLED**                  |                 `J13` Pin 2 (`+3V3`)                 | `80 MHz` `FSPI` logic (`~8 mA`) + LED backlight via `DISP_BLK` (`~35–65 mA` on IPS TFT; `~12 mA` if `I2C` OLED) |                **`~25 mA`**                 |                  **`~40 mA`**                   |  **`~70 mA`** _(100% IPS TFT backlight)_  |               `0.13 W` typ / `0.23 W` peak               |
| **Capacitive Touch Controller (`FT6336U` / `CST816S`) & `I2C` Pull-Ups** |   `J15` Pin 2 (`+3V3`), `R12`/`R13` (`2 × 4.7 kΩ`)   | Active touch scanning (`~3 mA`) + `I2C` bus pull-ups (`~0.7 mA` active)                                         |                **`~1.5 mA`**                |                  **`~3.5 mA`**                  |               **`~6.0 mA`**               |               `11.5 mW` typ / `20 mW` peak               |
| **`ADS1220IPWR` Digital Interface (`DVDD`) & Pull-Ups**                  | `U3` Pin 13 (`DVDD`), `R6` (`10 kΩ`), `R2` (`10 kΩ`) | `SPI3` digital core (`~70 µA`) + reset/CS pull-ups                                                              |                **`~0.1 mA`**                |                  **`~0.2 mA`**                  |               **`~0.5 mA`**               |                        `< 1.7 mW`                        |
| **Downstream Filtered Analog Rail** (`Stage 5` via `R22 = 10 Ω`)         |                  `R22` → `/+3V3_A`                   | Feeds `U3` `AVDD` + `/TC_VBIAS` divider                                                                         |               **`~0.55 mA`**                |                 **`~0.55 mA`**                  |              **`~0.65 mA`**               |                         `1.8 mW`                         |
| **STAGE 4 TOTAL (`/+3V3` Rail)**                                         |               **`U2` Output (`TP4`)**                | **Total `+3.3 VDC` Load**                                                                                       |          **`~113 mA` (`0.37 W`)**           |            **`~160 mA` (`0.53 W`)**             |         **`~418 mA` (`1.38 W`)**          | **`U2` LDO Heat: `0.27 W` typ (`0.71 W` brief TX peak)** |

---

### Stage 5 — `/+3V3_A` (`+3.3 VDC`) RC-Filtered Precision Analog Stage (`R22` Output, `TP5`)

- **Filter Network:** `R22 = 10 Ω` (`0805` `1%`) series resistor fed from `/+3V3`, decoupled to `AVSS` (`GND`) by `C17 = 10 µF` (`0805`) + `C8 = 100 nF` (`0805`), forming a $f_c \approx 1.6\text{ kHz}$ low-pass filter that attenuates `ESP32-S3` Wi-Fi packet-burst ripple before `U3` Pin 12 (`AVDD`).
- **Voltage Drop Across `R22` (`10 Ω`):** At `0.55 mA` total analog current, $\Delta V = 10\text{ }\Omega \times 0.55\text{ mA} = \mathbf{5.5\text{ mV}}$ (`V_AVDD = 3.294 V`).

| Consumer / Sub-Circuit                                                    |                                    Ref                                     | Operating Condition                                                                                                                 | Continuous Draw (`@ 3.3V_A`) |                 Peak / Fault Draw (`@ 3.3V_A`)                  |               Power               |
| :------------------------------------------------------------------------ | :------------------------------------------------------------------------: | :---------------------------------------------------------------------------------------------------------------------------------- | :--------------------------: | :-------------------------------------------------------------: | :-------------------------------: |
| **`ADS1220IPWR` Analog Modulator & `32×` PGA (`AVDD`)**                   |                            `U3` Pin 12 (`AVDD`)                            | Normal Mode, `PGA` enabled (`Gain = 32`), internal `2.048 V` reference (`SBAS501E` Section 6.5)                                     |   **`0.42 mA` (`420 µA`)**   | **`0.44 mA`** _(with `2 × 10 µA` `BCS` burnout sources active)_ |             `1.4 mW`              |
| **Thermocouple Common-Mode Bias Divider (`/TC_VBIAS = +1.031 V`, `TP6`)** | `R7` (`22 kΩ`) + `R3` (`10 kΩ`) + `C10` (`100 nF`) → `R23`/`R24` (`10 kΩ`) | Continuous reference divider: $I = \frac{3.30\text{ V}}{22\text{ k}\Omega + 10\text{ k}\Omega} = \mathbf{103.1\text{ }\mu\text{A}}$ |  **`0.103 mA` (`103 µA`)**   |   **`0.15 mA`** _(if `BT-` or `ET-` is grounded to chassis)_    |             `0.34 mW`             |
| **STAGE 5 TOTAL (`/+3V3_A` Rail)**                                        |                          **`R22` Output (`TP5`)**                          | **Total Filtered Analog Load**                                                                                                      |   **`0.52 mA` (`523 µA`)**   |                    **`0.59 mA` (`590 µA`)**                     | **`1.73 mW` (`ΔV_R22 = 5.2 mV`)** |

---

## 3. End-to-End Power & Thermal Summary Matrix

| Power Stage / Rail                | Test Point  | Regulator / Source                       |          Rated Capacity          |      Idle Draw       |        Typical Roast Draw        |                    Peak Draw                    |   Utilization (`Typ / Peak`)   |                    Regulator Thermal Dissipation                     |
| :-------------------------------- | :---------: | :--------------------------------------- | :------------------------------: | :------------------: | :------------------------------: | :---------------------------------------------: | :----------------------------: | :------------------------------------------------------------------: |
| **1. `+24V` Primary Bus**         | `J11` Pin 1 | `Mean Well LRS-75-24`                    |    **`3,200 mA` (`76.8 W`)**     |  `30 mA` (`0.72 W`)  | **`530–890 mA` (`12.7–21.4 W`)** | **`1,050 mA` cont.** (`4.83 A` `<150 ms` start) |  **`28%` typ / `33%` cont.**   |          External PSU; `Q1` MOSFET dissipates **`5.2 mW`**           |
| **2. `/BUCK_VIN` (`~23.6V`)**     |    `TP2`    | `F1` (`mSMD050-33V` PTC) + `D3` (`SS34`) | **`500 mA` hold** (`1.0 A` trip) |       `30 mA`        |           **`80 mA`**            |                  **`235 mA`**                   |   **`16%` typ / `47%` peak**   |  `F1`: `4.5 mW` typ (`39 mW` pk)<br>`D3`: `30 mW` typ (`89 mW` pk)   |
| **3. `/VCC` (`+5.0V`)**           |    `TP3`    | `U5` (`TI LMR51430XDDCR` Sync Buck)      |    **`3,000 mA` (`15.0 W`)**     | `126 mA` (`0.63 W`)  |     **`348 mA` (`1.74 W`)**      |             **`964 mA` (`4.82 W`)**             | **`11.6%` typ / `32.1%` peak** |    `U5` + `L1`: **`~0.17 W` typ** (`~0.48 W` peak at `91%` eff.)     |
| **4. `/+3V3` (`+3.3V` Digital)**  |    `TP4`    | `U2` (`AZ1117CH-3.3TRG1` LDO)            |     **`1,000 mA` (`3.3 W`)**     | `113 mA` (`0.37 W`)  |     **`160 mA` (`0.53 W`)**      |             **`418 mA` (`1.38 W`)**             | **`16.0%` typ / `41.8%` peak** | `U2`: **`0.27 W` typ** (`ΔT ≈ +10 °C`; `0.71 W` brief Wi-Fi TX peak) |
| **5. `/+3V3_A` (`+3.3V` Analog)** |    `TP5`    | `R22` (`10 Ω`) + `C17`/`C8` RC Filter    |    **`50 mA`** (`ΔV < 0.5V`)     | `0.52 mA` (`1.7 mW`) |     **`0.52 mA` (`1.7 mW`)**     |            **`0.59 mA` (`1.9 mW`)**             |           **`1.0%`**           |                 `R22`: **`2.7 µW`** (`5.2 mV` drop)                  |

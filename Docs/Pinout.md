# RoastVortex One — Pinout, Connector & ESP32-S3 GPIO Reference

All connector pinouts below are taken from the **RoastVortex One** KiCad PCB
(`Source/RoastVortexOne.kicad_pcb`). The same pinout tables are printed on the
**bottom silkscreen (`B.SilkS`)** of the board.

![RoastVortex One ESP32-S3 coffee roaster controller PCB — pin and connector reference top view](../Images/pcb-top.png)

> **Board orientation:** Top view, USB-C (`J1`) at the top-left, the ESP32-S3
> antenna at the top edge, the `24V & FAN` screw terminal (`J11`) at the bottom
> edge, and the display/touch/CAN headers on the right edge.

---

## 1. Connector Quick Reference

| Ref       | Silkscreen / Function | Connector / Pitch                                  | Edge / Mating Direction          | Mates With                                     |
| :-------- | :-------------------- | :------------------------------------------------- | :------------------------------- | :--------------------------------------------- |
| **`J1`**  | USB-C                 | 16-pin USB 2.0 Type-C receptacle (`USB4105-GF-A`)  | Top edge, mouth faces **up**     | USB-C cable (5 V, USB 2.0 only)                |
| **`J3`**  | `BT` Beans TC         | 2-pin `3.50 mm` screw terminal (`KF350-3.5-2P`)    | Left edge, wires face **left**   | K-type thermocouple (BT), `-` / `+`            |
| **`J4`**  | `ET` Exhaust TC       | 2-pin `3.50 mm` screw terminal (`KF350-3.5-2P`)    | Left edge, wires face **left**   | K-type thermocouple (ET), `-` / `+`            |
| **`J10`** | `SSR`                 | 2-pin `2.50 mm` JST-XH (`S2B-XH-A`)                | Bottom edge, faces **down**      | SSR DC control input (5 V buffered PWM)        |
| **`J11`** | `24V & FAN`           | 4-pin `5.08 mm` screw terminal (`WJ500V-5.08-04P`) | Bottom edge, wires face **down** | `24 VDC` supply + brushed fan / ESC power      |
| **`J12`** | `I2C AUX`             | 4-pin `2.00 mm` JST-PH (`S4B-PH-K`)                | Left edge, faces **left**        | 3.3 V I²C peripherals                          |
| **`J13`** | `SPI DISPLAY`         | 8-pin `2.50 mm` JST-XH (`S8B-XH-A`)                | Right edge, faces **right**      | SPI IPS display (`ST7789`/`ILI9341`/`ST7796S`) |
| **`J14`** | `SK6812 RGB`          | 3-pin `2.50 mm` JST-XH (`S3B-XH-A`)                | Top edge, faces **up**           | 5 V addressable RGB/RGBW LED strip             |
| **`J15`** | `TOUCH / I2C`         | 6-pin `2.50 mm` JST-XH (`S6B-XH-A`)                | Right edge, faces **right**      | Capacitive touch panel (`FT6336U` / `CST816S`) |
| **`J16`** | `ESC / TACH`          | 4-pin `2.50 mm` JST-XH (`S4B-XH-A`)                | Bottom edge, faces **down**      | Brushless ESC PWM + optional tach feedback     |
| **`J17`** | `CAN BUS`             | 2-pin `2.00 mm` vertical JST-PH (`B2B-PH-K`)       | Right edge, top-entry            | CAN bus harness (`CANH`, `CANL`)               |
| **`LS1`** | `SPEAKER`             | 2-pin `2.00 mm` JST-PH (`S2B-PH-K`)                | Left edge, faces **left**        | 4 Ω / 3 W speaker (pre-wired PH2.0 plug)       |

---

## 2. Connector Pinouts

### 2.1 `J1` — USB-C (Native ESP32-S3 USB 2.0)

| Pin(s)                   | Net         | Function / Notes                                                          |
| :----------------------- | :---------- | :------------------------------------------------------------------------ |
| `A1`, `B1`, `A12`, `B12` | `/GND`      | USB ground                                                                |
| `A4`, `B4`, `A9`, `B9`   | `/VBUS_RAW` | USB 5 V input → `D2` (`SS34`) → `+5V` rail (`VCC`); ESD-protected by `U6` |
| `A5`                     | `/USB_CC1`  | 5.1 kΩ pull-down `R4` to `GND` (USB-C sink)                               |
| `B5`                     | `/USB_CC2`  | 5.1 kΩ pull-down `R5` to `GND` (USB-C sink)                               |
| `A6`, `B6`               | `/USB_DP`   | USB D+ → `GPIO 20` via `U6` (`USBLC6-2SC6`)                               |
| `A7`, `B7`               | `/USB_DN`   | USB D− → `GPIO 19` via `U6` (`USBLC6-2SC6`)                               |
| `A8`, `B8`               | —           | SBU1/SBU2 not connected                                                   |
| `S1` (4 tabs)            | `/GND`      | Shield tabs, plated through-hole                                          |

> USB-C powers the `+5 V` (`VCC`) rail through `D2`; `D2` prevents the on-board
> `24 V → 5 V` buck converter from back-feeding a connected USB host. The
> `24 V` input and buck converter are **not** powered from USB.

---

### 2.2 `J3` — Beans Thermocouple (`BT`)

| Pin | Net         | Back Silkscreen | Signal Path                                                                                 |
| :-: | :---------- | :-------------- | :------------------------------------------------------------------------------------------ |
| `1` | `/BT_RAW_N` | `1: BT- (Red)`  | `D10` ESD → `R18` 470 Ω → `C9` 10 nF → `U3` `AIN3` (pin 6); `R23` 10 kΩ bias to `/TC_VBIAS` |
| `2` | `/BT_RAW_P` | `2: BT+ (Yel)`  | `D10` ESD → `R19` 470 Ω → `C9` 10 nF → `U3` `AIN2` (pin 7)                                  |

- `J3` and `J4` are independent channels; **`BT-` and `ET-` are not shorted
  together** on the PCB. Use ungrounded probes where possible to avoid ground
  loops through the roaster chassis.
- K-type wire colors vary by manufacturer; follow the `1: BT-` / `2: BT+`
  legends printed on `B.SilkS`, not a fixed wire-color assumption.

### 2.3 `J4` — Exhaust Thermocouple (`ET`)

| Pin | Net         | Back Silkscreen | Signal Path                                                                                   |
| :-: | :---------- | :-------------- | :-------------------------------------------------------------------------------------------- |
| `1` | `/ET_RAW_N` | `1: ET- (Red)`  | `D11` ESD → `R20` 470 Ω → `C11` 10 nF → `U3` `AIN1` (pin 10); `R24` 10 kΩ bias to `/TC_VBIAS` |
| `2` | `/ET_RAW_P` | `2: ET+ (Yel)`  | `D11` ESD → `R21` 470 Ω → `C11` 10 nF → `U3` `AIN0` (pin 11)                                  |

---

### 2.4 `J10` — Heater SSR Output (`SSR`)

| Pin | Net        | Back Silkscreen | Function                                                       |
| :-: | :--------- | :-------------- | :------------------------------------------------------------- |
| `1` | `/GND`     | `1: GND (-)`    | SSR control input negative / DC return                         |
| `2` | `/SSR_OUT` | `2: PWM (+)`    | 5 V buffered PWM from `GPIO 8` (`SSR_PWM`) → `U8` → `R31` 33 Ω |

- `U8` (`SN74AHCT1G125DBVR`) converts the 3.3 V MCU output to a 5 V CMOS
  output; `R11` 10 kΩ pulls the buffer input low during reset so the heater is
  off while the MCU is in reset.
- `D8` (red LED) follows the buffered SSR drive (`/SSR_5V`).
- `J10` only drives the **low-voltage DC control input** of an external
  solid-state relay. Mains/AC heater wiring is external and must be isolated
  and fused separately.

---

### 2.5 `J11` — `24V` Power & Fan (`24V & FAN`)

| Pin | Net          | Front Silkscreen | Back Silkscreen | Function / Notes                                                                                    |
| :-: | :----------- | :--------------- | :-------------- | :-------------------------------------------------------------------------------------------------- |
| `1` | `/VIN_24V`   | `24V+`           | `1: +24V IN`    | Main `24 VDC` input (12–28 VDC operating range); clamped by `D4` (`SMBJ28CA`)                       |
| `2` | `/GND`       | `GND`            | `2: GND`        | Main power ground return                                                                            |
| `3` | `/FAN_VIN`   | `FAN+`           | `3: FAN+ (24V)` | `24 V` motor positive; fed from `VIN_24V` through `F2` (`mSMD110-33V`, 1.1 A hold / 2.2 A trip PTC) |
| `4` | `/FAN_OUT_N` | `FAN-`           | `4: FAN- (PWM)` | Low-side switched motor negative (drain of `Q1` `AOD4184A`; flyback `D1`)                           |

**Brushed DC blower (default):** connect motor `+` to `J11` Pin 3 (`FAN+`) and
motor `-` to `J11` Pin 4 (`FAN-`). `Q1` switches `FAN-` to `GND` at the PWM
frequency; `D1` (`SS34`) clamps inductive kickback.

**Brushless ESC:** connect ESC `BAT+` to `J11` Pin 1 (`+24V IN`) and `BAT-` to
`J11` Pin 2 (`GND`). Use `J11` Pin 3 only for loads below the `F2` PTC rating
(1.1 A hold / 2.2 A trip). Leave `J11` Pin 4 unconnected in ESC mode. Feed the
ESC signal from `J16`.

> **Note on `F2`:** `F2` is in series with `J11` Pin 3 (`FAN+`) and protects
> the motor branch against a locked-rotor stall while keeping the logic supply
> (`F1` → `D3` → `U5`) alive. A high-current 3-phase ESC should take power from
> `J11` Pin 1/Pin 2, not through `F2`.

---

### 2.6 `J12` — Auxiliary I²C (`I2C AUX`)

| Pin | Net        | Back Silkscreen | Function / Notes                                     |
| :-: | :--------- | :-------------- | :--------------------------------------------------- |
| `1` | `/I2C_SCL` | `1: SCL`        | `GPIO 1`; pulled up to `+3V3` by `R37` 4.7 kΩ        |
| `2` | `/I2C_SDA` | `2: SDA`        | `GPIO 2`; pulled up to `+3V3` by `R38` 4.7 kΩ        |
| `3` | `/+3V3`    | `3: +3V3`       | 3.3 V supply (keep peripheral current within budget) |
| `4` | `/GND`     | `4: GND`        | Ground                                               |

> `J12` is **3.3 V logic only**. Do not connect 5 V I²C devices without a
> level shifter.

---

### 2.7 `J13` — SPI IPS Display (`SPI DISPLAY`)

| Pin | Net            | Back Silkscreen | Function / Notes                                        |
| :-: | :------------- | :-------------- | :------------------------------------------------------ |
| `1` | `/GND`         | `1: GND`        | Display ground                                          |
| `2` | `/+3V3`        | `2: +3V3`       | 3.3 V display logic/backlight supply (local decoupling) |
| `3` | `/DISP_CS`     | `3: CS`         | `GPIO 10` (`FSPICS0`), pulled up by `R34` 10 kΩ         |
| `4` | `/DISP_MOSI_R` | `4: MOSI`       | `GPIO 11` (`FSPID`) through `R32` 33 Ω series damping   |
| `5` | `/DISP_SCK_R`  | `5: SCK`        | `GPIO 12` (`FSPICLK`) through `R33` 33 Ω series damping |
| `6` | `/DISP_RST`    | `6: RST`        | `GPIO 13` hardware reset                                |
| `7` | `/DISP_DC`     | `7: DC`         | `GPIO 14` data/command select                           |
| `8` | `/DISP_BLK`    | `8: BLK`        | `GPIO 21` backlight control (PWM/LEDC)                  |

- Native `SPI2` (`FSPI`) pins on `U1` bottom edge, routed in nested order.
- There is **no MISO** pin on `J13` (write-only display interface).
- Pin 1 is at the **bottom** of the right-edge header; pin 8 is at the top.

---

### 2.8 `J14` — Addressable RGB Strip (`SK6812 RGB`)

| Pin | Net            | Back Silkscreen | Function / Notes                                                    |
| :-: | :------------- | :-------------- | :------------------------------------------------------------------ |
| `1` | `/GND`         | `1: GND`        | LED strip ground                                                    |
| `2` | `/SK6812_DOUT` | `2: DIN (5V)`   | 5 V CMOS data from `GPIO 48` → `U10` (`SN74AHCT1G125`) → `R1` 330 Ω |
| `3` | `/VCC`         | `3: +5V`        | `+5 V` supply (`VCC`); local bulk capacitor near the connector      |

- Use 5 V `SK6812`/`WS2812B` strips. The 5 V level shifter (`U10`) ensures the
  data high level meets the LED `V_IH` threshold.
- Keep the strip current within the `+5 V` buck budget (see
  [`Power-Budget.md`](./Power-Budget.md)); 8 LEDs at full white are roughly
  280 mA.

---

### 2.9 `J15` — Touch / I²C (`TOUCH / I2C`)

| Pin | Net          | Back Silkscreen | Function / Notes                                                       |
| :-: | :----------- | :-------------- | :--------------------------------------------------------------------- |
| `1` | `/GND`       | `1: GND`        | Touch controller ground                                                |
| `2` | `/+3V3`      | `2: +3V3`       | 3.3 V touch supply                                                     |
| `3` | `/CTP_RST_R` | `3: CTP RST`    | `GPIO 39` through `R35` 470 Ω series protection                        |
| `4` | `/CTP_INT_R` | `4: CTP INT`    | `GPIO 40` through `R36` 470 Ω series protection (active-low interrupt) |
| `5` | `/CTP_SDA`   | `5: CTP SDA`    | `GPIO 41`; pulled up to `+3V3` by `R13` 4.7 kΩ                         |
| `6` | `/CTP_SCL`   | `6: CTP SCL`    | `GPIO 42`; pulled up to `+3V3` by `R12` 4.7 kΩ                         |

- Intended for `FT6336U` / `CST816S` capacitive touch controllers on
  `2.8"`/`3.5"` IPS display modules.
- Pin 1 is at the **bottom** of the right-edge header; pin 6 is at the top.

---

### 2.10 `J16` — Brushless ESC / Tach (`ESC / TACH`)

| Pin | Net            | Back Silkscreen | Function / Notes                                                         |
| :-: | :------------- | :-------------- | :----------------------------------------------------------------------- |
| `1` | `/GND`         | `1: GND`        | ESC signal ground                                                        |
| `2` | `/ESC_VCC`     | `2: +5V BEC`    | Connected to `+5 V` (`VCC`) only when solder jumper **`JP1` is bridged** |
| `3` | `/ESC_PWM_OUT` | `3: PWM (5V)`   | 5 V PWM from `GPIO 9` → `U9` (`SN74AHCT1G125`) → `R9` 100 Ω              |
| `4` | `/FAN_TACH_IN` | `4: TACH IN`    | `GPIO 47` via `R39` 1 kΩ; `R40` 10 kΩ pull-up to `+3V3`                  |

- `JP1` is **open by default**. Leave it open when the ESC has its own BEC or
  when Pin 2 is unused. Bridge `JP1` only for an opto-isolated ESC that needs
  `5 V` from the board on Pin 2.
- `J16` Pin 3 is the same buffered 5 V signal that drives the on-board fan
  MOSFET gate (`Q1`) through `R8`. In ESC mode `Q1` still switches, but
  `J11` Pin 4 is left unconnected so there is no motor load on it.
- `J16` Pin 4 is a **3.3 V logic input** (with a 10 kΩ pull-up to `+3V3`). Do
  not feed a 5 V tach signal directly into it.
- The PWM signal is generated by firmware; the hardware supports standard ESC
  servo PWM as well as the fan PWM used for the brushed motor.

---

### 2.11 `J17` — CAN Bus (`CAN BUS`)

| Pin | Net      | Back Silkscreen | Function / Notes                                                       |
| :-: | :------- | :-------------- | :--------------------------------------------------------------------- |
| `1` | `/CAN_H` | `1: CANH`       | CAN transceiver `U4` Pin 7; also `R41` 120 Ω termination resistor side |
| `2` | `/CAN_L` | `2: CANL`       | CAN transceiver `U4` Pin 6; also `JP2` pad 2                           |

- `U4` is a `TI SN65HVD230DR` 3.3 V CAN transceiver. `CAN_TX = GPIO 38`,
  `CAN_RX = GPIO 44`; `Rs` (pin 8) is tied to `GND` for high-speed mode.
- `JP2` (`CAN_120R`) is **open by default**. Bridge `JP2` to connect the
  on-board `120 Ω` termination resistor `R41` across `CANH`/`CANL` (typically
  at each physical end of the bus).
- **Important:** `SN65HVD230DR` has limited bus-fault tolerance
  (`-7 V … +16 V` on `CANH`/`CANL`). Do not route `24 V` on the CAN harness
  and protect against harness shorts. See
  [`Revision-History-and-Known-Issues.md`](./Revision-History-and-Known-Issues.md).

---

### 2.12 `LS1` — Speaker (`SPEAKER`)

| Pin | Net      | Back Silkscreen | Function / Notes                                   |
| :-: | :------- | :-------------- | :------------------------------------------------- |
| `1` | `/SPK_P` | `1: SPK+`       | `U7` (`NS4168`) `VoP` (pin 5), BTL positive output |
| `2` | `/SPK_N` | `2: SPK-`       | `U7` (`NS4168`) `VoN` (pin 8), BTL negative output |

- Output is a **bridge-tied load (BTL)** differential Class-D output. Never
  connect either speaker pin to ground or to the other channel.
- Recommended speaker: `4 Ω / 3 W` enclosed cavity speaker with a pre-wired
  `2.00 mm` `JST-PH` plug (`SPK-4028-4R3W-PH2.0` or larger
  `GSPK504522BOX-4R3W-L200-2.0T`).
- Keep the speaker magnet **≥ 10–15 mm** away from `L1` (buck inductor) and
  `U3`/thermocouple traces.

---

## 3. Test Points (`TP1`–`TP6`)

`Ø1.0 mm` bare SMD probe pads on the top side (`F.Cu`), intentionally excluded
from BOM/position files.

| Ref   | Net            | Board Position (mm, top view)    | Expected — USB Only                 | Expected — `24 V`, no actuators |
| :---- | :------------- | :------------------------------- | :---------------------------------- | :------------------------------ |
| `TP1` | `/GND`         | `(185.60, 72.50)` near `J11`     | `0 V`                               | `0 V`                           |
| `TP2` | `/BUCK_VIN`    | `(206.50, 62.50)` near `D3`      | `~0 V` (`U5` off)                   | `23.4 – 24.0 V`                 |
| `TP3` | `/VCC` (`+5V`) | `(198.65, 65.60)` near `U5`/`L1` | `4.4 – 4.8 V` (USB 5 V − `D2` drop) | `4.85 – 5.10 V`                 |
| `TP4` | `/+3V3`        | `(189.25, 66.70)` near `U2`      | `3.23 – 3.37 V`                     | `3.23 – 3.37 V`                 |
| `TP5` | `/+3V3_A`      | `(172.30, 56.50)` near `R22`     | `3.28 – 3.31 V`                     | `3.28 – 3.31 V`                 |
| `TP6` | `/TC_VBIAS`    | `(172.30, 59.00)` right of `U3`  | `1.00 – 1.06 V`                     | `1.00 – 1.06 V`                 |

Use `TP1` as the ground reference for all measurements.

---

## 4. Jumpers, Switches & Indicators

### 4.1 Solder Jumpers

| Ref   | Name       | Default  | Pads / Function                                                                                                               |
| :---- | :--------- | :------- | :---------------------------------------------------------------------------------------------------------------------------- |
| `JP1` | `ESC_5V`   | **Open** | Pad 1 = `VCC` (`+5 V`), Pad 2 = `/ESC_VCC` (`J16` Pin 2). Bridge to feed 5 V to an opto ESC; leave open if the ESC has a BEC. |
| `JP2` | `CAN_120R` | **Open** | Pad 1 = `/CAN_TERM` (`R41` 120 Ω to `CAN_H`), Pad 2 = `/CAN_L`. Bridge to enable 120 Ω CAN bus termination.                   |

### 4.2 Tactile Buttons

| Ref   | Silkscreen | Net         | Function                                                             |
| :---- | :--------- | :---------- | :------------------------------------------------------------------- |
| `SW1` | `RST`      | `/MCU_EN`   | Active-low reset (`EN`/`CHIP_PU`); `R2` 10 kΩ pull-up + `C7` 1 µF RC |
| `SW2` | `BOOT`     | `/BOOT_IO0` | Active-low boot/download mode button on `GPIO 0`                     |

### 4.3 Status LEDs

| Ref  | Color          | Silkscreen | Driven From                            | Meaning                  |
| :--- | :------------- | :--------- | :------------------------------------- | :----------------------- |
| `D6` | Green          | `5V_LED`   | `VCC` via `R14` 2.2 kΩ                 | `+5 V` rail present      |
| `D7` | Yellow / Amber | `3V3_LED`  | `+3V3` via `R15` 2.2 kΩ                | `+3.3 V` rail present    |
| `D8` | Red            | `SSR_LED`  | `U8` output `/SSR_5V` via `R16` 2.2 kΩ | Heater SSR output active |
| `D9` | White          | `FAN_LED`  | `U9` output `/FAN_5V` via `R17` 2.2 kΩ | Fan / ESC PWM active     |

Cathode is **pad 1** (marked `K` / bracket on `F.SilkS`); anode is pad 2.

---

## 5. ESP32-S3 (`U1`) GPIO Map

`U1` is an `ESP32-S3-WROOM-1-N16R8` (`16 MB` flash, `8 MB` octal PSRAM, PCB
antenna). The footprint is also compatible with `ESP32-S3-WROOM-1U` and other
`WROOM-1` memory variants because `GPIO 35/36/37/45/46/3` are left unconnected.

| GPIO      | U1 Pin | Net / Signal  | Connected To / Function                                     |
| :-------- | :----: | :------------ | :---------------------------------------------------------- |
| `GPIO 0`  |   27   | `/BOOT_IO0`   | `SW2` (`BOOT`) active-low strapping button                  |
| `GPIO 1`  |   39   | `/I2C_SCL`    | `J12` Pin 1 (`I2C AUX` SCL); `R37` 4.7 kΩ pull-up           |
| `GPIO 2`  |   38   | `/I2C_SDA`    | `J12` Pin 2 (`I2C AUX` SDA); `R38` 4.7 kΩ pull-up           |
| `GPIO 3`  |   15   | —             | **NC** (JTAG strapping pin; keep unconnected)               |
| `GPIO 4`  |   4    | `/I2S_LRCLK`  | `U7` (`NS4168`) Pin 2 `LRCLK`                               |
| `GPIO 5`  |   5    | `/I2S_DIN`    | `U7` (`NS4168`) Pin 4 `SDATA`                               |
| `GPIO 6`  |   6    | `/ADS_CS`     | `U3` (`ADS1220`) Pin 2 `~CS`; `R6` 10 kΩ pull-up            |
| `GPIO 7`  |   7    | `/ADS_SCLK`   | `U3` (`ADS1220`) Pin 1 `SCLK`                               |
| `GPIO 8`  |   12   | `/SSR_PWM`    | `U8` input → `J10` SSR output; `D8` indicator               |
| `GPIO 9`  |   17   | `/FAN_PWM`    | `U9` input → `Q1` gate, `J16` Pin 3 ESC PWM; `D9` indicator |
| `GPIO 10` |   18   | `/DISP_CS`    | `J13` Pin 3 (`CS`); `R34` 10 kΩ pull-up                     |
| `GPIO 11` |   19   | `/DISP_MOSI`  | `R32` 33 Ω → `J13` Pin 4 (`MOSI`)                           |
| `GPIO 12` |   20   | `/DISP_SCK`   | `R33` 33 Ω → `J13` Pin 5 (`SCK`)                            |
| `GPIO 13` |   21   | `/DISP_RST`   | `J13` Pin 6 (`RST`)                                         |
| `GPIO 14` |   22   | `/DISP_DC`    | `J13` Pin 7 (`DC`)                                          |
| `GPIO 15` |   8    | `/ADS_DIN`    | `U3` (`ADS1220`) Pin 16 `DIN`                               |
| `GPIO 16` |   9    | `/ADS_DOUT`   | `U3` (`ADS1220`) Pin 15 `DOUT/~DRDY`                        |
| `GPIO 17` |   10   | `/ADS_DRDY`   | `U3` (`ADS1220`) Pin 14 `~DRDY`                             |
| `GPIO 18` |   11   | `/I2S_BCLK`   | `U7` (`NS4168`) Pin 3 `BCLK`                                |
| `GPIO 19` |   13   | `/USB_DN`     | `U6` → `J1` USB D−                                          |
| `GPIO 20` |   14   | `/USB_DP`     | `U6` → `J1` USB D+                                          |
| `GPIO 21` |   23   | `/DISP_BLK`   | `J13` Pin 8 (`BLK`, backlight PWM)                          |
| `GPIO 35` |   28   | —             | **NC** (octal PSRAM bus)                                    |
| `GPIO 36` |   29   | —             | **NC** (octal PSRAM bus)                                    |
| `GPIO 37` |   30   | —             | **NC** (octal PSRAM bus)                                    |
| `GPIO 38` |   31   | `/CAN_TX`     | `U4` (`SN65HVD230DR`) Pin 1 `TXD`                           |
| `GPIO 39` |   32   | `/CTP_RST`    | `R35` 470 Ω → `J15` Pin 3 (`CTP RST`)                       |
| `GPIO 40` |   33   | `/CTP_INT`    | `R36` 470 Ω → `J15` Pin 4 (`CTP INT`)                       |
| `GPIO 41` |   34   | `/CTP_SDA`    | `J15` Pin 5 (`CTP SDA`); `R13` 4.7 kΩ pull-up               |
| `GPIO 42` |   35   | `/CTP_SCL`    | `J15` Pin 6 (`CTP SCL`); `R12` 4.7 kΩ pull-up               |
| `GPIO 43` |   37   | —             | **NC** (UART0 TX / spare)                                   |
| `GPIO 44` |   36   | `/CAN_RX`     | `U4` (`SN65HVD230DR`) Pin 4 `RXD`                           |
| `GPIO 45` |   26   | —             | **NC** (`VDD_SPI` strapping pin; keep unconnected)          |
| `GPIO 46` |   16   | —             | **NC** (ROM boot/log strapping pin; keep unconnected)       |
| `GPIO 47` |   24   | `/FAN_TACH`   | `R39` 1 kΩ → `J16` Pin 4; `R40` 10 kΩ pull-up to `+3V3`     |
| `GPIO 48` |   25   | `/SK6812_DIN` | `U10` input → `R1` 330 Ω → `J14` Pin 2 (`DIN 5V`)           |

**Power/reset pins:** `U1` Pin 1/40/41 = `GND`, Pin 2 = `+3V3` (`C5` 10 µF +
`C6` 100 nF), Pin 3 = `/MCU_EN` (`R2` 10 kΩ pull-up, `C7` 1 µF, `SW1`).

---

## 6. Key IC Pin Assignments

### 6.1 `U3` — `TI ADS1220IPWR` (24-bit Dual Thermocouple ADC, TSSOP-16)

| Pin | Name         | Net / Connection                            |
| :-: | :----------- | :------------------------------------------ |
|  1  | `SCLK`       | `/ADS_SCLK` (`GPIO 7`)                      |
|  2  | `~CS`        | `/ADS_CS` (`GPIO 6`), `R6` 10 kΩ pull-up    |
|  3  | `CLK`        | `GND` (internal 4.096 MHz oscillator)       |
|  4  | `DGND`       | `GND`                                       |
|  5  | `AVSS`       | `GND`                                       |
|  6  | `AIN3`       | `/BT_AIN_N` (Beans thermocouple negative)   |
|  7  | `AIN2`       | `/BT_AIN_P` (Beans thermocouple positive)   |
|  8  | `REFN0`      | NC (internal 2.048 V reference used)        |
|  9  | `REFP0`      | NC                                          |
| 10  | `AIN1`       | `/ET_AIN_N` (Exhaust thermocouple negative) |
| 11  | `AIN0`       | `/ET_AIN_P` (Exhaust thermocouple positive) |
| 12  | `AVDD`       | `/+3V3_A` (filtered analog 3.3 V via `R22`) |
| 13  | `DVDD`       | `/+3V3`                                     |
| 14  | `~DRDY`      | `/ADS_DRDY` (`GPIO 17`)                     |
| 15  | `DOUT/~DRDY` | `/ADS_DOUT` (`GPIO 16`)                     |
| 16  | `DIN`        | `/ADS_DIN` (`GPIO 15`)                      |

- SPI mode **1** (`CPOL = 0`, `CPHA = 1`).
- Internal reference, PGA and cold-junction sensor are supported; open/short
  probe faults should be treated as a safety fault by firmware.

### 6.2 `U4` — `TI SN65HVD230DR` (3.3 V CAN Transceiver, SOIC-8)

| Pin | Name   | Net / Connection                        |
| :-: | :----- | :-------------------------------------- |
|  1  | `TXD`  | `/CAN_TX` (`GPIO 38`)                   |
|  2  | `GND`  | `GND`                                   |
|  3  | `VCC`  | `/+3V3` (`C22` 100 nF local decoupling) |
|  4  | `RXD`  | `/CAN_RX` (`GPIO 44`)                   |
|  5  | `Vref` | NC                                      |
|  6  | `CANL` | `/CAN_L` → `J17` Pin 2 / `JP2`          |
|  7  | `CANH` | `/CAN_H` → `J17` Pin 1 / `R41` 120 Ω    |
|  8  | `Rs`   | `GND` (high-speed mode)                 |

### 6.3 `U5` — `TI LMR51430XDDCR` (24 V → 5 V Sync Buck, SOT-23-6)

| Pin | Name  | Net / Connection                                               |
| :-: | :---- | :------------------------------------------------------------- |
|  1  | `GND` | `GND`                                                          |
|  2  | `SW`  | `/BUCK_SW` → `L1` 10 µH, `C20` 100 nF bootstrap                |
|  3  | `VIN` | `/BUCK_VIN` (from `D3`; `C13`/`C15` 10 µF 50 V + `C14` 100 nF) |
|  4  | `FB`  | `/BUCK_FB` (`R25` 68 kΩ / `R26` 9.1 kΩ → `5.08 V`)             |
|  5  | `EN`  | `/BUCK_VIN` (auto-start)                                       |
|  6  | `CB`  | `/BUCK_CB` (`C20` 100 nF to `SW`)                              |

### 6.4 `U7` — `NS4168` (2.5 W Digital I²S Class-D Amp, ESOP-8-EP)

| Pin | Name    | Net / Connection                                         |
| :-: | :------ | :------------------------------------------------------- |
|  1  | `CTRL`  | `/I2S_CTRL`; `R30` 10 kΩ pull-up to `VCC` (left channel) |
|  2  | `LRCLK` | `/I2S_LRCLK` (`GPIO 4`)                                  |
|  3  | `BCLK`  | `/I2S_BCLK` (`GPIO 18`)                                  |
|  4  | `SDATA` | `/I2S_DIN` (`GPIO 5`)                                    |
|  5  | `VoP`   | `/SPK_P` → `LS1` Pin 1                                   |
|  6  | `VDD`   | `/VCC` (`+5 V`)                                          |
|  7  | `GND`   | `GND`                                                    |
|  8  | `VoN`   | `/SPK_N` → `LS1` Pin 2                                   |
|  9  | `EP`    | `GND` (thermal pad)                                      |

### 6.5 `U8`, `U9`, `U10` — `TI SN74AHCT1G125DBVR` (3.3 V → 5 V Buffers, SOT-23-5)

| Pin | Name  | Function / Connection                                                                                            |
| :-: | :---- | :--------------------------------------------------------------------------------------------------------------- |
|  1  | `~OE` | `GND` (output enabled)                                                                                           |
|  2  | `A`   | `U8`: `/SSR_PWM` (`GPIO 8`); `U9`: `/FAN_PWM` (`GPIO 9`); `U10`: `/SK6812_DIN` (`GPIO 48`)                       |
|  3  | `GND` | `GND`                                                                                                            |
|  4  | `Y`   | `U8`: `/SSR_5V` → `R31` 33 Ω → `J10`; `U9`: `/FAN_5V` → `R8`/`R9`/`D9`; `U10`: `/SK6812_5V` → `R1` 330 Ω → `J14` |
|  5  | `VCC` | `/VCC` (`+5 V`)                                                                                                  |

### 6.6 `U2` — `AZ1117CH-3.3TRG1` (3.3 V LDO, SOT-223-3)

| Pin | Name   | Net / Connection            |
| :-: | :----- | :-------------------------- |
|  1  | `GND`  | `GND`                       |
|  2  | `VOUT` | `/+3V3` (tab is also Pin 2) |
|  3  | `VIN`  | `/VCC` (`+5 V`)             |

### 6.7 `Q1` — `AOD4184A` (Low-Side Fan MOSFET, DPAK)

| Pin | Name          | Net / Connection                                          |
| :-: | :------------ | :-------------------------------------------------------- |
|  1  | `Gate`        | `/MOSFET_GATE` via `R8` 100 Ω from `U9` output (`FAN_5V`) |
|  2  | `Drain` (tab) | `/FAN_OUT_N` → `J11` Pin 4, `D1` anode                    |
|  3  | `Source`      | `GND`                                                     |

---

## 7. Power Rails & Protection Summary

| Rail / Net     | Source / Path                                              | Notes                                                         |
| :------------- | :--------------------------------------------------------- | :------------------------------------------------------------ |
| `/VIN_24V`     | `J11` Pin 1                                                | Main `24 VDC` input; `D4` `SMBJ28CA` bidirectional TVS clamp  |
| `/FUSE_OUT`    | `VIN_24V` → `F1` (`mSMD050-33V`, 0.5 A hold / 1 A trip)    | Logic branch PTC protection                                   |
| `/BUCK_VIN`    | `/FUSE_OUT` → `D3` (`SS34` reverse-polarity Schottky)      | `TP2`; `U5` `VIN`/`EN`; `C13`/`C15` 10 µF 50 V + `C14` 100 nF |
| `/VCC` (`+5V`) | `U5` buck output (`5.08 V`) OR `J1` VBUS via `D2` (`SS34`) | `TP3`; `3.0 A` buck rating; `D2` prevents back-feed to USB    |
| `/+3V3`        | `U2` `AZ1117CH-3.3TRG1` LDO from `/VCC`                    | `TP4`; digital/RF rail                                        |
| `/+3V3_A`      | `/+3V3` → `R22` 10 Ω + `C17` 10 µF + `C8` 100 nF           | `TP5`; filtered analog supply for `U3` `AVDD`                 |
| `/TC_VBIAS`    | `+3V3_A` → `R7` 22 kΩ / `R3` 10 kΩ divider + `C10` 100 nF  | `TP6`; `~1.031 V` thermocouple common-mode bias               |
| `/FAN_VIN`     | `VIN_24V` → `F2` (`mSMD110-33V`, 1.1 A hold / 2.2 A trip)  | `J11` Pin 3 (`FAN+`), `D1` cathode                            |
| `/FAN_OUT_N`   | `Q1` drain, `J11` Pin 4, `D1` anode                        | Switched low-side fan return                                  |
| `/ESC_VCC`     | `/VCC` → `JP1` (open default)                              | `J16` Pin 2; optional 5 V to opto ESC                         |

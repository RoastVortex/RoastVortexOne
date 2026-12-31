# RoastVortex One — ESP32-S3 24 V Coffee Roaster Controller Hardware Manual

**RoastVortex One** is an all-in-one `24 V` ESP32-S3 controller board for hot-air
and fluid-bed coffee roasters. It integrates the MCU, `24 V → 5 V` buck
regulator, `3.3 V` LDO, 24-bit dual thermocouple ADC, heater SSR drive, fan /
ESC control, digital I²S audio amplifier, display / touch / RGB connectors and
a CAN transceiver on a single `66.0 × 62.0 mm` two-layer SMD board.

This repository documents the **hardware**: schematics, PCB source, renders,
pinouts, manufacturing files and bring-up procedures. Firmware, roast-control
logic and the web UI are maintained separately in the main RoastVortex
project.

![RoastVortex One ESP32-S3 24 V coffee roaster controller PCB — populated top view](../Images/pcb-top.png)

---

## 1. Features

- **MCU:** `ESP32-S3-WROOM-1-N16R8` — dual-core 240 MHz, `16 MB` flash,
  `8 MB` octal PSRAM, Wi-Fi + BLE, PCB antenna. Footprint also accepts
  `ESP32-S3-WROOM-1U` and other `WROOM-1` memory variants.
- **Power input:** `24 VDC` nominal (`12–28 VDC` range) via `J11`, with
  bidirectional `SMBJ28CA` TVS surge clamp, resettable PTC fuses and
  reverse-polarity protection.
- **On-board rails:** `TI LMR51430XDDCR` `3 A` synchronous buck (`24 V → 5.08 V`),
  `AZ1117CH-3.3TRG1` `1 A` LDO (`5 V → 3.3 V`), and a filtered `+3V3_A`
  analog rail for the thermocouple ADC. 100% ceramic MLCC capacitors.
- **Temperature sensing:** `TI ADS1220IPWR` 24-bit dual-channel delta-sigma ADC
  for two K-type thermocouples — Beans (`BT`, `J3`) and Exhaust (`ET`, `J4`) —
  with ESD protection, RC input filters, independent bias resistors and
  cold-junction compensation support.
- **Heater control:** `5 V` CMOS-buffered SSR output (`J10`) driven from
  `GPIO 8`, with status LED `D8`.
- **Blower control:** on-board `AOD4184A` `40 V / 50 A` low-side MOSFET for a
  brushed `24 V` blower (`J11` Pins 3–4) with flyback diode, **and** a `5 V`
  buffered ESC PWM + tach input header (`J16`) for brushless ESCs.
- **Audio:** `NS4168` `2.5 W` digital I²S Class-D amplifier driving a `4 Ω`
  speaker on `LS1`.
- **Display & UI:** `80 MHz` `FSPI` 8-pin display header (`J13`), 6-pin
  capacitive touch / I²C header (`J15`), and a 3-pin addressable RGB header
  (`J14`) with a `5 V` level shifter.
- **Expansion:** `1 Mbps` CAN bus (`J17`, `SN65HVD230DR`) with switchable
  `120 Ω` termination (`JP2`), and a 4-pin auxiliary I²C header (`J12`).
- **USB:** native ESP32-S3 USB 2.0 via USB-C (`J1`) with ESD protection and
  `5 V` OR-ing diode (`D2`) for USB-only flashing/testing.
- **Diagnostics:** six bare SMD test points (`TP1`–`TP6`), four status LEDs
  (`D6`–`D9`), reset and boot buttons (`SW1`, `SW2`).

---

## 2. Board Specifications

| Parameter         | Value                                                                                                  |
| :---------------- | :----------------------------------------------------------------------------------------------------- |
| **Revision**      | `v1.0`                                                                                      |
| **PCB**           | `66.0 × 62.0 mm` (`40.92 cm²`), `2` layers, `1.6 mm` FR-4, `1 oz` copper, rounded corners `R = 2.0 mm` |
| **Assembly**      | Single-sided **top** assembly; `86` SMD parts + `11` through-hole connectors                           |
| **Mounting**      | `4×` `Ø3.2 mm` non-plated `M3` holes (`H1`–`H4`), `3.5 mm` inset; `59.0 × 55.0 mm` center pattern      |
| **Fiducials**     | `3×` `Ø1.0 mm` top-side fiducials (`FID1`–`FID3`) in a 3-corner L-triangle                             |
| **Power input**   | `24 VDC` nominal (`12–28 VDC` operating), `Mean Well LRS-75-24` (`24 V / 3.2 A`) recommended           |
| **Logic rails**   | `+5.0 V` (`VCC`, buck nominal `5.08 V`), `+3.3 V` digital/RF, `+3.3 V` filtered analog `+3V3_A`        |
| **Thermocouples** | `2×` K-type differential inputs (`J3` Beans `BT`, `J4` Exhaust `ET`)                                   |
| **Heater output** | `J10`: `5 V` buffered PWM / time-proportioning SSR control (`3–32 VDC` SSR input)                      |
| **Brushed fan**   | `J11` Pins 3–4: `24 V` low-side PWM via `AOD4184A` + `SS34` flyback; `F2` `1.1 A` hold PTC             |
| **Brushless ESC** | `J16`: `5 V` PWM, optional `5 V` via `JP1`, `3.3 V` tach input                                         |
| **Audio**         | `NS4168` I²S Class-D, `2.5 W` max into `4 Ω`, speaker header `LS1`                                     |
| **Display**       | `J13`: 8-pin SPI (`CS`, `MOSI`, `SCK`, `RST`, `DC`, `BLK`), `+3V3`, `GND`                              |
| **Touch / I²C**   | `J15`: 6-pin touch (`RST`, `INT`, `SDA`, `SCL`, `+3V3`, `GND`)                                         |
| **RGB output**    | `J14`: 3-pin `5 V` data (`SK6812`/`WS2812B`), `+5 V`, `GND`                                            |
| **Aux I²C**       | `J12`: 4-pin `3.3 V` I²C (`SCL`, `SDA`, `+3V3`, `GND`)                                                 |
| **CAN**           | `J17`: `CANH`, `CANL`; `SN65HVD230DR` `3.3 V` transceiver; `JP2` `120 Ω` termination                   |
| **USB**           | `J1`: USB-C 16-pin, native USB 2.0, `5 V` only (no PD)                                                 |

Full pin assignments are in [`Pinout.md`](./Pinout.md).

---

## 3. Board Layout

|             Top View — Populated (`F.Cu`)              |                   Isometric View                    |
| :----------------------------------------------------: | :-------------------------------------------------: |
|     ![RoastVortex One Top View](../Images/pcb-top.png)      | ![RoastVortex One Isometric View](../Images/pcb-iso.png) |
|         **Subsystem Map (`F.SilkS` / labels)**         |              **Bottom View (`B.Cu`)**               |
| ![RoastVortex One Subsystems](../Images/pcb-subsystems.png) | ![RoastVortex One Bottom View](../Images/pcb-bottom.png) |

The board is organized into functional perimeter zones:

- **Top edge:** USB-C (`J1`, left), ESP32-S3 module (`U1`, centre/right with
  copper-free antenna keepout), RGB header (`J14`, right of `U1`).
- **Left edge:** speaker (`LS1`, upper-left), auxiliary I²C (`J12`), Beans
  thermocouple (`J3`), Exhaust thermocouple (`J4`, lower-left).
- **Bottom edge:** heater SSR (`J10`, left), ESC/tach (`J16`, centre), `24 V` /
  fan screw terminal (`J11`, right), with the fan MOSFET `Q1` and fuses `F1`/
  `F2` nearby.
- **Right edge:** touch header (`J15`, upper), CAN header (`J17`, vertical),
  display header (`J13`, lower).
- **Power quadrant:** buck converter `U5` + inductor `L1` and LDO `U2` sit in
  the lower-right/centre-right area, away from the thermocouple front-end `U3`
  and terminals `J3`/`J4` on the left.

The complete electrical schematic is in
[`RoastVortexOne-Schematic.pdf`](./RoastVortexOne-Schematic.pdf) and the vector source
is [`../Images/RoastVortexOne-Schematic.svg`](../Images/RoastVortexOne-Schematic.svg).

---

## 4. Powering the Board

### 4.1 `24 VDC` Operation (`J11` Pins 1–2)

- Connect a regulated `24 VDC` supply (`Mean Well LRS-75-24`, `24 V / 3.2 A`
  recommended) to `J11` **Pin 1 (`24V+`)** and **Pin 2 (`GND`)**.
- `D4` (`SMBJ28CA`) clamps input transients. `F1` (`mSMD050-33V`, `0.5 A`
  hold / `1.0 A` trip) protects the logic branch (`D3` → `U5`). `F2`
  (`mSMD110-33V`, `1.1 A` hold / `2.2 A` trip) protects the `FAN+` branch.
- `U5` generates the `+5 V` rail (`VCC`); `U2` generates `+3.3 V`; `R22`/`C17`/
  `C8` generate the filtered `+3V3_A` analog rail for `U3`.
- Green LED `D6` indicates `+5 V`; amber LED `D7` indicates `+3.3 V`.

### 4.2 USB-Only Operation (`J1`)

- Connecting USB-C powers the `+5 V` rail through `D2` (`SS34`) and the
  `+3.3 V` LDO, allowing firmware flashing and sensor/display testing without
  `24 V` connected.
- The `24 V` input, `U5` buck converter and fan power stage are **not** powered
  from USB. `TP2` remains near `0 V`.
- `D2` prevents the on-board `5 V` buck from back-feeding a connected USB host
  when `24 V` is also present.
- USB-C is a USB 2.0 device port with `5.1 kΩ` CC pull-downs (`R4`, `R5`); it
  does not request USB-PD voltages.

### 4.3 Power Budget

See [`Power-Budget.md`](./Power-Budget.md) for the complete rail-by-rail
consumer table, typical/peak currents and thermal notes. Key figures:

| Rail            | Test Point  | Source               | Typical roast draw | Peak / brief draw                            |
| :-------------- | :---------: | :------------------- | :----------------- | :------------------------------------------- |
| `+24 V` input   | `J11` Pin 1 | External `LRS-75-24` | `530–890 mA`       | `~1.05 A` continuous (`~4.83 A` motor start) |
| `/BUCK_VIN`     |    `TP2`    | `F1` + `D3`          | `~80 mA`           | `~235 mA`                                    |
| `+5 V` (`VCC`)  |    `TP3`    | `U5` buck (`3 A`)    | `~348 mA`          | `~964 mA`                                    |
| `+3.3 V`        |    `TP4`    | `U2` LDO (`1 A`)     | `~160 mA`          | `~418 mA`                                    |
| `+3.3 V` analog |    `TP5`    | `R22` RC filter      | `~0.52 mA`         | `~0.59 mA`                                   |

---

## 5. Wiring Guide

### 5.1 Brushed DC Blower (`Mabuchi RS-385SH-2270` or equivalent)

![RoastVortex One — Brushed DC Blower Wiring](../Images/wiring-brushed-dc.png)

Connect the motor to **`J11` Pins 3–4**:

| `J11` Pin | Label  | Connect To                                          |
| :-------: | :----- | :-------------------------------------------------- |
|    `1`    | `24V+` | `+24 VDC` from power supply                         |
|    `2`    | `GND`  | `24 VDC` return                                     |
|    `3`    | `FAN+` | Motor `+` (through `F2` PTC fuse from `24V+`)       |
|    `4`    | `FAN-` | Motor `−` (switched to `GND` by `Q1`, `250 Hz` PWM) |

- `Q1` gate is driven at `5 V` by `U9` from `GPIO 9` (`FAN_PWM`), through
  `R8` 100 Ω. `R10` 10 kΩ pulls the input low during reset.
- `D1` (`SS34`) is the flyback diode across `FAN+`/`FAN-`.
- `D9` (white LED) follows the fan PWM signal.
- For stall/start tests use a current-limited bench supply capable of at least
  `6 A`; the `LRS-75-24` is not intended for repeated motor-stall tests.

### 5.2 Brushless 3-Phase ESC

![RoastVortex One — Brushless ESC Wiring](../Images/wiring-brushless-esc.png)

- **ESC power:** connect ESC `BAT+` to `J11` **Pin 1 (`+24V IN`)** and
  `BAT-` to `J11` **Pin 2 (`GND`)**. `J11` Pin 3 (`FAN+`) is behind the
  `F2` `1.1 A` hold PTC, so use Pin 1 for a high-current ESC. Leave `J11`
  Pin 4 unconnected.
- **ESC signal:** connect the ESC signal wire to **`J16` Pin 3**
  (`ESC_PWM_OUT`, `5 V` buffered PWM from `GPIO 9`), and ESC signal ground to
  **`J16` Pin 1 (`GND`)**.
- **`J16` Pin 2 (`ESC_VCC`):** isolated from the `+5 V` rail by `JP1` (open by
  default). Bridge `JP1` only if an opto-isolated ESC needs `5 V` from the
  board on Pin 2. Leave open if the ESC has its own BEC.
- **`J16` Pin 4 (`FAN_TACH_IN`):** optional tachometer input to `GPIO 47` via
  `R39` 1 kΩ, with `R40` 10 kΩ pull-up to `+3V3`. **Maximum `3.3 V`** — do
  not feed a `5 V` tach signal directly.
- Note that `J16` Pin 3 shares the buffered fan PWM signal with the on-board
  `Q1` gate. With `J11` Pin 4 unconnected, `Q1` simply switches with no load.

### 5.3 Heater SSR (`J10`)

| `J10` Pin | Label     | Connect To                                      |
| :-------: | :-------- | :---------------------------------------------- |
|    `1`    | `GND (-)` | SSR DC control input negative (`−`)             |
|    `2`    | `PWM (+)` | SSR DC control input positive (`+`, `3–32 VDC`) |

- Output is `5 V` CMOS PWM/time-proportioning from `GPIO 8` via `U8`
  (`SN74AHCT1G125DBVR`) and `R31` 33 Ω.
- Compatible with common `3–32 VDC` SSR inputs such as `Fotek SSR-25DA`.
- `D8` (red LED) indicates SSR drive activity.
- **The PCB does not switch mains directly.** Keep the AC heater circuit,
  fuse, thermal cutoff (TCO), grounding and enclosure isolation external and
  compliant with local electrical safety rules. Use an RCD/GFCI-protected
  outlet for bench testing.

### 5.4 Thermocouples (`J3` Beans `BT`, `J4` Exhaust `ET`)

- `J3` (upper terminal, `BT`) and `J4` (lower terminal, `ET`) are `3.50 mm`
  pitch two-pin screw terminals with wire openings facing the left edge.
- Pin 1 is `−` (`BT-`/`ET-`, back silkscreen `(Red)`), Pin 2 is `+`
  (`BT+`/`ET+`, back silkscreen `(Yel)`). Check the actual probe polarity with
  a known temperature; K-type wire colors vary.
- Use ungrounded probes if possible. `BT-` and `ET-` are **not** connected
  together on the board; each has its own `10 kΩ` bias resistor to the
  `~1.031 V` `/TC_VBIAS` node (`TP6`).
- Input protection: `PESD5V0S1BA` ESD diodes (`D10`, `D11`), `470 Ω` series
  resistors (`R18`–`R21`) and `10 nF` differential capacitors (`C9`, `C11`).
- The ADC (`U3`) uses its internal `2.048 V` reference and supports the
  internal cold-junction sensor and `50/60 Hz` filter. Treat open or shorted
  probes as a fault and force the heater off.

### 5.5 Speaker (`LS1`)

- Connect a `4 Ω / 3 W` speaker with a `2.00 mm` `JST-PH` 2-pin plug to
  `LS1` (`Pin 1 = SPK+`, `Pin 2 = SPK−`).
- Output is bridge-tied (BTL) from `U7` (`NS4168`); do not ground either pin.
- Keep the speaker magnet at least `10–15 mm` away from `L1` and `U3`/the
  thermocouple traces to avoid magnetic coupling into the buck inductor and
  microvolt thermocouple signals.

### 5.6 SPI IPS Display (`J13`)

- 8-pin `2.50 mm` JST-XH on the right edge (`Pin 1 = GND`, `Pin 8 = BLK`).
- Supports `ST7789` / `ILI9341` / `ST7796S`-class SPI IPS panels (e.g.
  `MSP3526` `3.5"` `320×480` `ST7796S` + `FT6336U` touch module).
- Uses native `FSPI` pins: `CS = GPIO 10`, `MOSI = GPIO 11`, `SCK = GPIO 12`,
  `RST = GPIO 13`, `DC = GPIO 14`, `BLK = GPIO 21`.
- `J13` provides `+3V3` on Pin 2 for display logic/backlight; check that the
  panel's backlight current fits the `+3.3 V` budget (see
  [`Power-Budget.md`](./Power-Budget.md)).

### 5.7 Capacitive Touch / I²C (`J15`)

- 6-pin `2.50 mm` JST-XH on the right edge (`Pin 1 = GND`, `Pin 6 = CTP SCL`).
- Intended for `FT6336U` / `CST816S` touch controllers: `RST = GPIO 39`
  (through `R35` 470 Ω), `INT = GPIO 40` (through `R36` 470 Ω),
  `SDA = GPIO 41`, `SCL = GPIO 42`, with `4.7 kΩ` pull-ups `R13`/`R12`.
- 3.3 V logic only. The same header can be used for other 3.3 V I²C devices.

### 5.8 Addressable RGB Strip (`J14`)

- 3-pin `2.50 mm` JST-XH on the top edge (`Pin 1 = GND`, `Pin 2 = DIN (5V)`,
  `Pin 3 = +5V`).
- Data from `GPIO 48` is level-shifted to `5 V` by `U10` and passes through
  `R1` 330 Ω.
- Use `5 V` `SK6812` or `WS2812B` strips. Keep total LED current within the
  `+5 V` budget; 8 LEDs at full white are roughly `280 mA`.

### 5.9 Auxiliary I²C (`J12`)

- 4-pin `2.00 mm` JST-PH on the left edge: `1 = SCL (GPIO 1)`,
  `2 = SDA (GPIO 2)`, `3 = +3V3`, `4 = GND`.
- `4.7 kΩ` pull-ups (`R37`, `R38`) are on-board. 3.3 V logic only.

### 5.10 CAN Bus (`J17`)

- 2-pin `2.00 mm` vertical JST-PH on the right edge: `Pin 1 = CANH`,
  `Pin 2 = CANL`.
- `U4` (`SN65HVD230DR`) is a `3.3 V` CAN transceiver; `CAN_TX = GPIO 38`,
  `CAN_RX = GPIO 44`, high-speed mode (`Rs` tied to `GND`).
- `JP2` (`CAN_120R`) is open by default. Bridge it to connect the `120 Ω`
  resistor `R41` across `CANH`/`CANL` at a bus end.
- **Caution:** `SN65HVD230DR` bus pins are rated only `-7 V … +16 V` DC.
  Never route `24 V` on the CAN harness and protect against shorts; see
  [`Revision-History-and-Known-Issues.md`](./Revision-History-and-Known-Issues.md).

---

## 6. Jumpers, Buttons & Indicators

| Item  | Function                 | Default | Notes                                                                                           |
| :---- | :----------------------- | :------ | :---------------------------------------------------------------------------------------------- |
| `JP1` | `ESC_5V`                 | Open    | Bridge to connect `+5 V` (`VCC`) to `J16` Pin 2 (`ESC_VCC`). Leave open when the ESC has a BEC. |
| `JP2` | `CAN_120R`               | Open    | Bridge to connect `R41` 120 Ω between `CANH` and `CANL`.                                        |
| `SW1` | `RST`                    | —       | Resets the ESP32-S3 (`EN`/`CHIP_PU`); active-low.                                               |
| `SW2` | `BOOT`                   | —       | Hold while pressing/releasing `RST` to enter ROM download mode (`GPIO 0` low).                  |
| `D6`  | `5V_LED` (green)         | —       | `+5 V` rail present.                                                                            |
| `D7`  | `3V3_LED` (yellow/amber) | —       | `+3.3 V` rail present.                                                                          |
| `D8`  | `SSR_LED` (red)          | —       | Heater SSR output active.                                                                       |
| `D9`  | `FAN_LED` (white)        | —       | Fan / ESC PWM active.                                                                           |

---

## 7. Test Points & First Power-Up

| Ref   | Net            | Expected — USB only | Expected — `24 V`, no actuators |
| :---- | :------------- | :------------------ | :------------------------------ |
| `TP1` | `/GND`         | `0 V`               | `0 V`                           |
| `TP2` | `/BUCK_VIN`    | `~0 V`              | `23.4 – 24.0 V`                 |
| `TP3` | `/VCC` (`+5V`) | `4.4 – 4.8 V`       | `4.85 – 5.10 V`                 |
| `TP4` | `/+3V3`        | `3.23 – 3.37 V`     | `3.23 – 3.37 V`                 |
| `TP5` | `/+3V3_A`      | `3.28 – 3.31 V`     | `3.28 – 3.31 V`                 |
| `TP6` | `/TC_VBIAS`    | `1.00 – 1.06 V`     | `1.00 – 1.06 V`                 |

1. **Inspect** the board for solder bridges and orientation of `U1`–`U10`,
   `Q1`, `D1`–`D4`, `D10`/`D11`, `F1`/`F2`; confirm `JP1` and `JP2` are open.
2. **Check continuity** (`+24V` to `GND`, `+5V` to `GND`, `+3V3` to `GND`) with
   the board unpowered.
3. **USB-only bring-up:** apply `5 V` through `J1` with a current limit and
   verify `TP3`, `TP4`, `TP5`, `TP6`; `TP2` must stay near `0 V`.
4. **`24 V` logic bring-up:** leave `J10`, `J11` motor pins, `J16`, `J17` and
   the speaker disconnected; current-limit the supply to `100 mA` initially,
   then `500 mA`. Verify all rails.
5. **Sensors, actuators and peripherals:** follow the full staged checklist in
   [`Bring-Up-and-Testing.md`](./Bring-Up-and-Testing.md).

---

## 8. Mechanical Integration

| Feature                 | Value                                                                                                                         |
| :---------------------- | :---------------------------------------------------------------------------------------------------------------------------- |
| Board outline           | `66.0 × 62.0 mm`, `R = 2.0 mm` corner radius                                                                                  |
| Mounting holes          | `4×` `Ø3.2 mm` NPTH `M3`, `3.5 mm` from edges; centers `59.0 × 55.0 mm`                                                       |
| Mounting hole positions | `H1` top-left, `H2` top-right, `H3` bottom-left, `H4` bottom-right                                                            |
| Fiducials               | `FID1` `(206.7, 79.35)`, `FID2` `(163.3, 34.8)`, `FID3` `(155.5, 78.5)` mm (board coords)                                     |
| USB-C cutout            | Top-left edge (`J1`), mouth faces top edge                                                                                    |
| Antenna clearance       | Keep the top-edge antenna area clear of metal/enclosure shielding; `F.Cu`/`B.Cu` copper keepout under and around `U1` antenna |
| Speaker clearance       | Keep speaker magnet `≥ 10–15 mm` from `L1` and `U3`/thermocouple traces                                                       |

Connector mating directions are listed in [`Pinout.md`](./Pinout.md) and
printed on the board silkscreen. Use `M3` screws/standoffs that do not bridge
nearby copper or components; observe the `Ø6.4 mm` screw-head keepout around
each mounting hole.

---

## 9. Safety Notes

- **`24 VDC` input is SELV**, but the heater circuit switched by the external
  SSR is **mains voltage (`110–240 VAC`)**. Keep AC wiring, fuses, thermal
  cutoff, grounding and enclosure isolation separate from the logic board and
  compliant with local electrical codes. Never touch or service the heater
  wiring while energized.
- **Heater failsafe:** on reset or when `GPIO 8` is low, `R11` pulls the SSR
  buffer input low and the SSR output is off. Verify this before connecting
  the heater.
- **Thermocouple faults:** open or shorted probes must cause firmware to force
  heater duty to `0%`. Always test this with a safe load before an actual
  roast.
- **Fan stall:** the brushed motor can draw `~4.6 A` briefly on start/stall;
  use a bench supply with adequate current limit for testing. Do not repeatedly
  stall-test through the `LRS-75-24`.
- **CAN bus:** do not expose `J17` to `24 V` or long unshielded harness runs
  near inductive loads without protection.
- **ESD:** observe standard ESD precautions when handling the board.
- This hardware is provided without warranty; build and use it at your own
  risk.

---

## 10. Known Issues & Revision Notes

See [`Revision-History-and-Known-Issues.md`](./Revision-History-and-Known-Issues.md)
for the `v1.0` known limitations and suggested `v1.1` improvements, including:

- `SN65HVD230DR` CAN transceiver limited fault tolerance (`-7 V … +16 V`).
- Accepted `v1.0` DFM baseline (`Source/RoastVortexOne.dfm.json`).
- Optional `v1.1` improvements (CAN protection, audio attenuation pads,
  bare-silicon MCU option, etc.).

---

## 11. Firmware & Software

This repository is **hardware documentation only**. Firmware, roast-control
profiles, the web UI and integration with RoastVortex Studio are maintained separately
in the main RoastVortex project. The hardware pin map in
[`Pinout.md`](./Pinout.md) is the reference for firmware configuration.

---

## 12. Building / Manufacturing Your Own

- KiCad 10 source files: [`../Source/`](../Source/)
- Gerber/BOM/CPL package and generation instructions: [`../Gerbers/`](../Gerbers/)
- Fabrication & assembly guides: [`Manufacturing.md`](./Manufacturing.md),
  [`PCBWay-Order-Guide.md`](./PCBWay-Order-Guide.md),
  [`JLCPCB-Order-Guide.md`](./JLCPCB-Order-Guide.md)
- Engineering requirements & power budget:
  [`Requirements.md`](./Requirements.md), [`Power-Budget.md`](./Power-Budget.md)
- Loose mating connectors and harness parts: [`Loose-Parts.md`](./Loose-Parts.md)

---

## 13. License

This project is licensed under the
[CERN Open Hardware Licence Version 2 — Strongly Reciprocal](https://ohwr.org/cern_ohl_s_v2.txt)
(`CERN-OHL-S-2.0`). See [`../LICENSE`](../LICENSE).

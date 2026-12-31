# RoastVortex One — ESP32-S3 Coffee Roaster Controller Bring-Up & Validation

Staged acceptance procedure for the first assembled **RoastVortex One** boards
(`ESP32-S3-WROOM-1-N16R8` + `ADS1220` + `LMR51430` + `AZ1117` + `AOD4184A` +
`NS4168` + `SN65HVD230`).

> **Scope:** This procedure validates the **hardware**. Firmware, roast
> profiles and the web UI are maintained separately in the main RoastVortex
> project. Some features (SPI display, touch controller, CAN, tach input) are
> validated electrically or with a dedicated test sketch; see the notes in each
> stage.

---

## 1. Equipment & Bench Setup

### 1.1 Required Equipment

- Current-limited bench PSU, `0–30 V / 0–6 A` (for `24 V` logic and fan-stall
  tests).
- `Mean Well LRS-75-24` for final integrated tests only — **not** for fan-stall
  tests.
- 6½-digit DMM, oscilloscope (≥ 100 MHz), logic analyzer.
- USB-C cable, USB power meter, ESP32-S3 flashing setup.
- K-type thermocouple simulator or ice bath + boiling-water reference.
- `SSR-25DA`, isolated `230 V` heater load, GFCI/RCD, and a mains-safe
  enclosure.
- Brushed `24 V` blower (`RS-385SH-2270`) or `24 V` electronic load.
- `4 Ω 3 W` speaker, `8×` SK6812 strip, SPI IPS panel, FT6336 touch panel,
  CAN analyzer/USB-CAN adapter.
- Thermal camera or calibrated thermocouples for `U1`, `U2`, `U5`, `Q1`.

### 1.2 Bench Jig

- Label harnesses for `J3` (`BT`), `J4` (`ET`), `J10` (`SSR`), `J11`
  (`24V/FAN`), `J13` (`DISPLAY`), `J14` (`RGB`), `J15` (`TOUCH`), `J16`
  (`ESC`), `J17` (`CAN`), `LS1` (`SPEAKER`), `J12` (`I2C AUX`).
- Use pogo pins or short leads on `TP1`–`TP6` so rails can be measured without
  shorting adjacent pads.
- Record every board serial, firmware commit (if applicable), and test result
  in one sheet.

---

## 2. Stage 0 — Incoming Inspection (No Power)

### 2.1 Visual / AOI

- Check `U1` orientation and antenna keepout; confirm no copper, traces, vias,
  or components under the antenna.
- Check `U3` (`ADS1220`), `U5` (`LMR51430`), `U2` (`AZ1117`), `Q1` (DPAK), and
  `U7` (`NS4168` ESOP) orientation and Pin 1.
- Inspect `U7` exposed pad and `Q1` tab solder; X-ray/AOI if available.
- Verify `D3`, `D4`, `D1`, `D2`, `D10`, `D11` polarity and `F1`/`F2`
  orientation.
- Inspect USB-C `J1` shell tabs, `JP1` open, and `JP2` state.
- Check for solder bridges on `U1` castellations, `J13`, `J15`, and `J16`.

### 2.2 Pre-Power Continuity (DMM, Board Unpowered)

- `+24V` (`J11` Pin 1) to `GND` (`J11` Pin 2): no hard short (expect high
  resistance through TVS/PTC paths).
- `TP2`–`TP6` to `TP1`/`GND`: no short below ~10 Ω.
- `J1` VBUS to `GND`: no short.
- `J10` Pin 2, `J16` Pin 3, `J14` Pin 2, `J13` pins: no short to `GND` or
  `+3V3`.
- `JP2` open: CANH–CANL high impedance; `JP2` closed: ~120 Ω.
- Diode-check `D3`, `D1`, `D2`, `D4`; verify `Q1` body diode.
- Verify `JP1` is **open** (`J16` Pin 2 not connected to `+5 V`).

**Gate 0:** No visible defects, no rail shorts, jumpers correct. Do not power a
board with a rail short.

---

## 3. Stage 1 — USB-Only Bring-Up (No `24 V`)

### 3.1 Power

- Use a USB-C source/bench with `5 V / 0.5 A` limit.
- Initial current should be low (< 100 mA before Wi-Fi activity).

### 3.2 Rail Checks (USB Only)

| Test Point        | Expected                             |
| :---------------- | :----------------------------------- |
| `TP2` `/BUCK_VIN` | ~0 V (`U5` not powered)              |
| `TP3` `/VCC`      | ~4.4–4.8 V (5 V USB minus `D2` drop) |
| `TP4` `/+3V3`     | 3.23–3.37 V                          |
| `TP5` `/+3V3_A`   | 3.28–3.31 V                          |
| `TP6` `/TC_VBIAS` | 1.00–1.06 V                          |

- Scope `TP3`/`TP4` ripple; check the `AZ1117` is stable with MLCCs.
- Confirm `TP2` does not rise and USB VBUS does not back-feed the `24 V` path.

### 3.3 MCU

- Flash firmware using the firmware project maintained separately (see the
  main RoastVortex repository).
- Verify the boot log reports PSRAM, flash, sensor init, I2S init, and SK6812
  init (if supported by the firmware build).
- Press `RST` (`SW1`) and `BOOT` (`SW2`); verify reset and download mode.

**Gate 1:** USB-only rails correct, MCU enumerates, firmware boots without
brownout or reboot loops.

---

## 4. Stage 2 — `24 V` Logic Bring-Up (No Actuators)

### 4.1 Power

- Use the bench PSU at `24 V`, current limit `100 mA` first, then `500 mA`.
- Leave `J10`, `J11` fan pins, `J16`, `J17`, and the speaker disconnected.

### 4.2 Rail Checks

| Test Point        | Expected    |
| :---------------- | :---------- |
| `TP2` `/BUCK_VIN` | 23.4–24.0 V |
| `TP3` `/VCC`      | 4.85–5.10 V |
| `TP4` `/+3V3`     | 3.23–3.37 V |
| `TP5` `/+3V3_A`   | 3.28–3.31 V |
| `TP6` `/TC_VBIAS` | 1.00–1.06 V |

- Idle input current should be roughly `~30 mA` at `24 V` before peripherals.
- Scope the `U5` switching node and `+5V` ripple; check for excessive ringing.
- Measure `F1`/`D3` voltage drop and temperature.
- With `24 V` active and USB disconnected, measure `J1` VBUS — it should be
  near `0 V` (`D2` blocks back-feed).

### 4.3 Reverse-Polarity Check (Optional, Current-Limited)

- With the PSU limited to ~50 mA, apply reverse `24 V` briefly.
- Expect near-zero current; verify no damage and normal operation afterward.
- Do this only with a protected bench setup; never use the final roaster
  harness for this test.

**Gate 2:** All rails within tolerance, input current sane, no back-feed, no
overheating.

---

## 5. Stage 3 — Sensors / `ADS1220` Front-End

### 5.1 Static Checks

- Measure `U3` `DVDD` and `AVDD` (`3.3 V` and `+3V3_A`).
- Verify `AVDD` is ~5 mV below `+3V3` (`R22` drop).
- Confirm `~CS`, `SCLK`, `DIN`, `DOUT`, and `~DRDY` idle levels and SPI mode 1
  (`CPOL = 0, CPHA = 1`).
- `~DRDY` should pulse at the configured sample rate.

### 5.2 Thermocouple Simulation

- Use a K-type simulator or ice bath/boiling water:
  - `0 °C` ≈ 0 mV, `100 °C` ≈ 4.096 mV, `300 °C` ≈ 12.209 mV.
- Verify `J3` maps to **BT** and `J4` maps to **ET**.
- Check cold-junction reading against ambient (± 0.5 °C).
- Check both channels independently: heat/ground one channel and confirm the
  other does not move.
- Short both inputs and check noise stability with the `50/60 Hz` filter path.

### 5.3 Fault Behavior

- Unplug a thermocouple → firmware must report open-circuit fault and force
  heater to `0%`.
- Short a probe input to `GND`/`VCC` → verify the corresponding fault code.
- Check `TP6` stays at ~1.031 V with both probes connected/disconnected.
- Verify open-probe burnout detection (`10 µA` BCS) does not false-trigger with
  a valid probe.

**Gate 3:** Both channels read plausibly, open/short faults are detected,
heater remains disabled on fault.

---

## 6. Stage 4 — Actuators: Fan / ESC and SSR

### 6.1 Fan / ESC Output (No Motor First)

- Drive `GPIO 9` (`FAN_PWM`) using firmware or a test sketch (e.g. 45% duty).
- Scope `J16` Pin 3 and the `Q1` gate: `0–5 V`, `250 Hz` PWM, correct duty
  (frequency depends on firmware/test signal).
- Verify `D9` fan LED behavior.
- Confirm `JP1` open: `J16` Pin 2 should not have `5 V` unless bridged.

### 6.2 Brushed Fan

- Connect `RS-385SH-2270` to `J11` Pins 3/4.
- Use a bench PSU with at least `6 A` limit for start/stall testing. **Do not
  use the `LRS-75-24` for stall tests** — its `3.2 A` rating is below the
  ~`4.59 A` brief stall current.
- Test `0%`, `20%` breakaway, `45%`, and `95–100%`; verify soft-start ramp and
  no PSU hiccup.
- Measure current: ~0.45–0.81 A typical; brief stall up to ~4.59 A.
- Scope `Q1` drain/flyback and the `D1` clamp; verify `< 40 V`.
- Verify `J16` Pin 4 tach input electrically with a signal generator (≤ 3.3 V);
  firmware support may vary.

### 6.3 SSR / Heater

- First test `J10` Pin 2 with the SSR disconnected: `0–5 V`,
  time-proportioning, `D8` LED.
- Connect the `SSR-25DA` control input; verify it switches with correct
  polarity (`Pin 1 = GND`, `Pin 2 = +5 V PWM`).
- With an isolated `230 V` heater load in a safe enclosure/GFCI, verify
  zero-cross switching and TCO continuity.
- Do not run the integrated self-test until the SSR, heater, TCO, and
  thermocouples are all verified.

**Gate 4:** Fan PWM and SSR output correct; no false triggering; fan
current/thermals acceptable.

---

## 7. Stage 5 — Peripheral Validation

### 7.1 Audio / `NS4168`

- Connect `LS1` speaker; verify boot chime and milestone chimes (if supported
  by firmware).
- Scope I²S `LRCLK` (`GPIO 4`), `DIN` (`GPIO 5`), and `BCLK` (`GPIO 18`).
- Check no DC offset/pop; measure `+5 V` current during chime (~45 mA typical,
  ~220 mA peak).

### 7.2 `SK6812`

- Connect the 8-LED strip to `J14`; verify data at `5 V` after `U10`.
- Run boot/status patterns; check all 8 pixels and color order.
- Measure the `5 V` rail with all LEDs at full white (~280 mA).

### 7.3 `J13` SPI IPS Display

- Verify `3.3 V`, `CS`/`MOSI`/`SCK`/`RST`/`DC` levels and backlight PWM on
  `DISP_BLK`.
- Use a separate ST7789/ILI9341 test sketch or logic analyzer if the production
  firmware does not yet drive this display.
- Confirm the `J13` pinout against the panel datasheet.

### 7.4 `J15` Touch / I²C

- Use an I²C scanner on `J15` SDA/SCL pins; verify pull-ups and the device
  address.
- Verify reset and interrupt lines; validate touch with a dedicated test
  sketch if needed.

### 7.5 `J12` Aux I²C

- Run an I²C scanner with 3.3 V peripherals; verify `R37`/`R38` pull-ups.

### 7.6 CAN / `SN65HVD230`

- Validate the physical layer:
  - `U4` VCC = `3.3 V`; `Rs` pin tied to `GND`.
  - `JP2` open: CANH–CANL high impedance; `JP2` closed: ~120 Ω.
  - With the transceiver powered and idle, `CANH`/`CANL` should sit at the
    recessive level (~2.3 V).
- Use an external CAN analyzer or a small TWAI test sketch at `1 Mbps` to
  verify TX/RX and termination. Do not expose `J17` to `24 V`.

**Gate 5:** Audio, RGB, I²C, and CAN physical layer pass; any missing
display/touch/CAN functionality in a particular firmware build is recorded as a
known limitation, not automatically a board failure.

---

## 8. Stage 6 — Thermal, Power & Soak

### 8.1 Worst-Case Load

- `24 V` input, fan 95–100%, SSR cycling, `8×` SK6812 white, audio chime,
  Wi-Fi TX, display backlight if available, BLE connected.
- Run for 30–60 minutes in the intended enclosure/compartment.

### 8.2 Measurements

- `24 V` input current: `< 1.05 A` continuous; verify against
  [`Power-Budget.md`](./Power-Budget.md).
- `+5 V` / `+3.3 V` ripple under load; check for droop during Wi-Fi TX and
  audio peaks.
- Thermal camera on `U1`, `U2`, `U5`, `Q1`, `U7`, and `L1`.
- Acceptance: `U1` `< 85 °C`, `U2`/`U5`/`Q1` comfortably below datasheet
  limits, no thermal shutdown.
- Repeat at elevated ambient if possible (e.g. `40 °C`) to simulate the roaster
  compartment.

**Gate 6:** No rail collapse, no thermal runaway, no PSRAM/Wi-Fi instability.

---

## 9. Stage 7 — Safety and Fault Injection

These checks exercise firmware safety logic; use the firmware build and
procedures maintained separately, while verifying the hardware paths here.

### 9.1 Sensor Faults

- Disconnect `BT`/`ET` during heat → heater off within the configured fault
  window.
- Short a probe to `GND`/`VCC` → fault reported; heater off.

### 9.2 Thermal Faults

- Over-temperature trip (`MAX_SAFE_ET`, `MAX_SAFE_BT`) via sensor simulator.
- Stuck-closed SSR simulation: heater `0%` while `ET` rises `> 8 °C` in `10 s`
  above `100 °C` → runaway fault.
- Open heater/TCO simulation: `70%+` heater for `45 s` with `< 2 °C` `ET` rise
  → open-heater warning.

### 9.3 Operator Safety

- Unattended watchdog: no operator/profile activity above `175 °C` BT → warning
  at `2m50s`, cutoff at `3m00s`.
- Hot-boot recovery: reboot with a hot chamber → emergency cooldown fan.
- Boot button emergency cooldown.
- Power-loss restart during a roast → safe state, no heater latch-on.

**Gate 7:** Every fault path forces heater off and leaves the system in a safe,
recoverable state.

---

## 10. Stage 8 — Mechanical and Final Acceptance

- Fit in the enclosure/carrier: `M3` holes, USB-C cutout, connector
  orientation, speaker, antenna clearance, and no chassis shorts.
- Verify JST-XH/JST-PH retention and cable strain relief.
- Verify thermal pad contact for `Q1`/`U7` if required.
- Run a final 30-minute roast-profile dry run with the real fan/heater/
  thermocouples (using the external firmware build).
- Archive: board serial, firmware version (if applicable), TP measurements,
  current draws, self-test result, thermal images, and rework notes.

---

## 11. Minimum Acceptance Matrix

| Area               | Must Pass                                                          |
| :----------------- | :----------------------------------------------------------------- |
| USB-only rails/MCU | `5 V`/`3.3 V` within tolerance, MCU enumerates, USB flashing works |
| `24 V` logic       | `TP2`–`TP6` within tolerance, idle current sane                    |
| `ADS1220`          | Both channels read correctly, open/short faults detected           |
| Fan                | `0–100%` PWM, `5 V` gate/buffer, flyback clamp, no PSU stall       |
| SSR                | `5 V` output, isolated switching, TCO intact                       |
| Audio/RGB/I²C      | Chimes, 8 LEDs, I²C devices detected                               |
| Safety             | Heater off on every fault path                                     |
| Thermal            | No rail collapse, no component over-temperature                    |
| Mechanical         | Mounts, connectors, antenna and speaker clearance OK               |

# RoastVortex One — Safety & Electrical Limits (ESP32-S3 Coffee Roaster Controller)

> **Read this before powering or wiring the board.** `RoastVortex One` is a
> hobby/community open-hardware controller. It is **not** a certified,
> safety-rated, or mains-rated product. Build and use it at your own risk.

## 1. Supply input

- The board is a **24 VDC SELV/PELV** device. Power enters `J11`
  (`24V+` / `GND`) from an **external regulated 24 VDC supply** — the
  reference build uses a `Mean Well LRS-75-24` (`24 VDC / 3.2 A / 76.8 W`).
- **Never connect mains (110–240 VAC) to this board.** There are no mains
  clearances, creepage distances, isolation barriers or AC-DC converter on the
  PCB.
- Keep the DC input within the supply's SELV limits and bond the DC ground to
  protective earth (`PE`) at a single point at the PSU (`V-` to `PE`) when the
  enclosure is metal. This is required for the thermocouple front-end to behave
  (a floating DC ground causes a slow ripple on the probes).

## 2. Heater switching

- The board does **not** switch the heater directly. It provides a **5 V logic
  output** on `J10` (`SSR` / `SSR_5V`, `S2B-XH-A`, 25 mA drive, active-high).
- Use this signal to drive an **external SSR or contactor** rated for the heater
  voltage and current, with its own isolation and heatsinking.
- **The heater circuit must be independently fused, earth-bonded and physically
  guarded.** Do not route heater mains through the PCB or the `JST` harness.

## 3. On-board protection (and its limits)

- **Reverse polarity:** `D3` (`SS34`) blocks reversed 24 V at the logic buck
  input.
- **Surge:** `D4` (`SMBJ28CA`, 600 W TVS) clamps the 24 V rail.
- **Logic branch overcurrent:** `F1` (`mSMD050-33V`, 500 mA hold / 1.0 A trip
  PTC) protects the **logic/5 V buck branch only**.
- **Fan branch overcurrent:** `F2` (`mSMD110-33V`, 1.1 A hold / 2.2 A trip PTC)
  protects the **`J11` Pin 3 (`FAN+`) branch** against a locked-rotor stall while
  keeping the logic supply alive. For a high-current brushless ESC, supply power
  from `J11` Pin 1 (`+24V IN`) / Pin 2 (`GND`), not through `F2`.
- **Current limits:** typical continuous 24 V input is ~1.05 A; a brushed fan
  can briefly draw **~4.8 A stall current (< 150 ms)** on start-up, ~4.59 A
  locked-rotor. Size the PSU, wiring and connectors for the stall case, not just
  the average.

## 4. Thermal and mechanical

- Provide **forced or convective ventilation** around the 24 V→5 V buck, the LDO
  and the fan MOSFET. Do not enclose the board in a sealed, unvented box.
- The `Q1` (`AOD4184A`) MOSFET and the buck inductor dissipate heat; leave
  copper pours exposed to airflow and keep wiring away from hot parts.
- Use the printed enclosure ([`../CAD/enclosure/`](../CAD/enclosure/), see
  [`Enclosure.md`](./Enclosure.md)) or an equivalent design with the documented
  vents and connector cut-outs. Do not block the vents.
- Bond the metal chassis to protective earth (`PE`) and use strain relief on the
  24 V and heater harnesses.

## 5. Operation

- **Do not touch the board, the SSR, the heater or the fan while powered.** The
  fan blades and the heater surface can cause injury; the board carries 24 V and
  can be hot.
- Never leave a roast unattended. Provide an independent over-temperature
  cut-out in the heater circuit (thermal fuse / mechanical thermostat).
- Disconnect 24 V before changing wiring, thermocouples, connectors or the
  firmware boot mode.

## 6. Certification & liability

- No CE, UKCA, UL, ETL or other certification is claimed. EMC, safety and
  thermal performance are the builder's responsibility.
- This design is provided **as-is**, without warranty of any kind, under
  **CERN-OHL-S-2.0** (see [`../LICENSE`](../LICENSE)). The authors accept no
  liability for damage, fire, injury or loss resulting from assembly or use.

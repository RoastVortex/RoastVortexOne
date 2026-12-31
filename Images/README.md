# RoastVortex One — Images & Renders

Visual references for the **RoastVortex One** ESP32-S3 `24 V` coffee roaster
controller PCB and its printable snap-fit enclosure.

| File                                                     | Description                                                                                              |
| :------------------------------------------------------- | :------------------------------------------------------------------------------------------------------- |
| [`pcb-top.png`](./pcb-top.png)                           | Populated top view of the `66.0 × 62.0 mm` controller PCB (ESP32-S3, ADS1220, LMR51430, SSR/ESC headers) |
| [`pcb-top-bare.png`](./pcb-top-bare.png)                 | Bare top view showing `F.Cu` copper, vias and white `F.SilkS` component legend                           |
| [`pcb-bottom.png`](./pcb-bottom.png)                     | Bottom view showing `B.Cu` reference plane and `B.SilkS` pinout tables / serial placeholders             |
| [`pcb-iso.png`](./pcb-iso.png)                           | Isometric 3D render of the populated RoastVortex One board                                               |
| [`pcb-subsystems.png`](./pcb-subsystems.png)             | Functional subsystem map: power tree, MCU, thermocouple front-end, fan/SSR drivers, audio and expansion  |
| [`RoastVortexOne-Schematic.svg`](./RoastVortexOne-Schematic.svg) | Full electrical schematic (SVG source for `Docs/RoastVortexOne-Schematic.pdf`)                               |
| [`wiring-brushed-dc.png`](./wiring-brushed-dc.png)       | Blower wiring guide — brushed `24 V` DC motor on `J11` pins 3–4                                          |
| [`wiring-brushless-esc.png`](./wiring-brushless-esc.png) | Blower wiring guide — brushless 3-phase ESC on `J11` + `J16` (`ESC/TACH`)                                |
| [`case-assembled.png`](./case-assembled.png)             | `f3d` render of the closed snap-fit enclosure around the populated PCB                                   |
| [`case-exploded.png`](./case-exploded.png)               | Exploded enclosure stack: base shell, PCB and snap-fit lid                                               |
| [`case-print-plate.png`](./case-print-plate.png)         | Print orientation for the base shell and flipped lid on a `150 × 90 mm` bed footprint                    |

See [`../Docs/Enclosure.md`](../Docs/Enclosure.md) for enclosure dimensions,
print settings and verification, and [`../README.md`](../README.md) for the
project overview.

#!/usr/bin/env python3
"""
Render clean, non-crossing wiring diagrams for RoastVortex One.

Requires Pillow (`pip install pillow`) and a system TrueType font (Arial/Menlo
on macOS). Outputs:
  Images/wiring-brushed-dc.png
  Images/wiring-brushless-esc.png
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
IMAGES = ROOT / "Images"
W, H = 2200, 1450

# Layout geometry
PCB_X, PCB_Y, PCB_W, PCB_H = 680, 320, 840, 786
TOP_BOX_Y = 145
LEFT_X, LEFT_W = 60, 490
RIGHT_X, RIGHT_W = 1640, 500
BOTTOM_Y = 1225

# Fonts
FONT_TITLE = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 27)
FONT_SUB = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 16)
FONT_BOX_TITLE = ImageFont.truetype(
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf", 17
)
FONT_BODY = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 12)
FONT_LABEL = ImageFont.truetype("/System/Library/Fonts/Menlo.ttc", 12)

BG = (13, 18, 30)
GRID = (24, 33, 52)
BOX_FILL = (24, 30, 44)
BOX_TEXT = (186, 198, 218)
WHITE = (248, 250, 252)
MUTED = (148, 163, 184)

COL_SSR_POS = (244, 63, 94)
COL_SSR_NEG = (148, 163, 184)
COL_BT_NEG = (239, 68, 68)
COL_BT_POS = (250, 204, 21)
COL_ET_NEG = (239, 68, 68)
COL_ET_POS = (251, 146, 60)
COL_USB = (56, 189, 248)
COL_RGB = (34, 211, 238)
COL_TOUCH = (168, 85, 247)
COL_DISP = (52, 211, 153)
COL_24V = (239, 68, 68)
COL_GND = (148, 163, 184)
COL_FAN_POS = (250, 204, 21)
COL_FAN_NEG = (34, 197, 94)
COL_ESC_GND = (148, 163, 184)
COL_ESC_PWM = (56, 189, 248)
COL_ESC_TACH = (168, 85, 247)
COL_ESC_5V = (34, 211, 238)


def pt_on_pcb(mm_x: float, mm_y: float) -> tuple[int, int]:
    fx = (mm_x - 154.0) / 66.0
    fy = (mm_y - 25.0) / 62.0
    return int(round(PCB_X + fx * PCB_W)), int(round(PCB_Y + fy * PCB_H))


def draw_rounded_box(draw, x, y, w, h, title, lines, color):
    draw.rounded_rectangle(
        (x, y, x + w, y + h), radius=14, fill=BOX_FILL, outline=color, width=3
    )
    draw.text((x + 16, y + 12), title, font=FONT_BOX_TITLE, fill=WHITE)
    ty = y + 40
    for line in lines:
        draw.text((x + 16, ty), line, font=FONT_BODY, fill=BOX_TEXT)
        ty += 19


def draw_dashed_segment(draw, p0, p1, color, width, dash=12, gap=8):
    x0, y0 = p0
    x1, y1 = p1
    dx, dy = x1 - x0, y1 - y0
    length = (dx * dx + dy * dy) ** 0.5
    if length == 0:
        return
    ux, uy = dx / length, dy / length
    pos = 0.0
    while pos < length:
        end = min(pos + dash, length)
        draw.line(
            (x0 + ux * pos, y0 + uy * pos, x0 + ux * end, y0 + uy * end),
            fill=color,
            width=width,
        )
        pos = end + gap


def draw_wire(draw, points, color, width=4, dashed=False):
    pts = [(int(x), int(y)) for x, y in points]
    if dashed:
        for a, b in zip(pts, pts[1:]):
            draw_dashed_segment(draw, a, b, color, width)
    else:
        draw.line(pts, fill=color, width=width, joint="curve")
    r = 5
    for x, y in (pts[0], pts[-1]):
        draw.ellipse((x - r, y - r, x + r, y + r), fill=color)


def draw_label(draw, text, cx, cy, border_color):
    bbox = draw.textbbox((0, 0), text, font=FONT_LABEL)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad_x, pad_y = 8, 4
    x0 = int(cx - tw / 2 - pad_x)
    y0 = int(cy - th / 2 - pad_y)
    x1 = int(cx + tw / 2 + pad_x)
    y1 = int(cy + th / 2 + pad_y)
    draw.rounded_rectangle(
        (x0, y0, x1, y1), radius=6, fill=(15, 23, 42), outline=border_color, width=2
    )
    draw.text((x0 + pad_x, y0 + pad_y - 1), text, font=FONT_LABEL, fill=WHITE)


def render(mode: str, out_path: Path):
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)

    # Background grid
    for gx in range(0, W, 50):
        draw.line((gx, 0, gx, H), fill=GRID, width=1)
    for gy in range(0, H, 50):
        draw.line((0, gy, W, gy), fill=GRID, width=1)

    # Header
    draw.rounded_rectangle(
        (40, 24, W - 40, 120), radius=14, fill=(20, 28, 46), outline=COL_USB, width=2
    )
    if mode == "brushed":
        title = (
            "RoastVortex One — Mode A: 24V Brushed DC Blower Wiring "
            "(Mabuchi RS-385SH-2270)"
        )
        subtitle = (
            "On-board AOD4184A 40V MOSFET (Q1) + SS34 flyback diode (D1) drives "
            "24V brushed blower directly via J11 Pins 3 & 4 (250 Hz PWM)"
        )
    else:
        title = (
            "RoastVortex One — Mode B: 24V Brushless BLDC ESC + 3-Phase Motor Wiring"
        )
        subtitle = (
            "24V DC power feeds ESC via J11 Pins 1 & 2; 5V CMOS level-shifted servo "
            "PWM drives ESC signal via J16 (Pin 2 +5V optional via JP1)"
        )
    draw.text((68, 36), title, font=FONT_TITLE, fill=WHITE)
    draw.text((68, 80), subtitle, font=FONT_SUB, fill=MUTED)

    # PCB image
    pcb = Image.open(IMAGES / "pcb-top.png").convert("RGBA")
    crop = pcb.crop((205, 45, 1365, 1131)).resize((PCB_W, PCB_H), Image.LANCZOS)
    draw.rounded_rectangle(
        (PCB_X - 10, PCB_Y - 10, PCB_X + PCB_W + 10, PCB_Y + PCB_H + 10),
        radius=16,
        fill=(9, 13, 22),
        outline=(71, 85, 105),
        width=3,
    )
    img.paste(crop, (PCB_X, PCB_Y), crop)

    # Common top boxes
    draw_rounded_box(
        draw,
        640,
        TOP_BOX_Y,
        460,
        110,
        "USB-C Host / Firmware & WebSerial (J1)",
        [
            "• 16-pin USB-C (USB4105-GF-A) + USBLC6-2SC6 (U6) ESD",
            "• Native ESP32-S3 USB CDC/JTAG (GPIO19 D- / GPIO20 D+)",
            "• D2 (SS34 Schottky): prevents +5V buck back-feeding USB",
        ],
        COL_USB,
    )
    draw_rounded_box(
        draw,
        1100,
        TOP_BOX_Y,
        460,
        110,
        "Addressable RGB Status LEDs (J14)",
        [
            "• J14 (S3B-XH-A 3-Pin JST-XH, Top Edge):",
            "  Pin 1 (Right): GND | Pin 2: SK6812_DIN (5V via U10)",
            "  Pin 3 (Left):  +5V (from LMR51430 3A Buck)",
        ],
        COL_RGB,
    )
    draw_rounded_box(
        draw,
        RIGHT_X,
        260,
        RIGHT_W,
        160,
        "FT6336U Capacitive Touch — MSP3526 (J15)",
        [
            "• J15 (S6B-XH-A 6-Pin JST-XH, Top-Right):",
            "  Pin 1: GND            Pin 4: CTP_INT (G40)",
            "  Pin 2: +3V3           Pin 5: CTP_SDA (G41)",
            "  Pin 3: CTP_RST (G39)  Pin 6: CTP_SCL (G42)",
        ],
        COL_TOUCH,
    )
    draw_rounded_box(
        draw,
        RIGHT_X,
        600,
        RIGHT_W,
        195,
        '3.5" 320x480 SPI IPS Display — MSP3526 (J13)',
        [
            "• J13 (S8B-XH-A 8-Pin JST-XH -> ST7796S):",
            "  Pin 1: GND              Pin 5: LCD_SCK (GPIO12)",
            "  Pin 2: +3V3             Pin 6: LCD_RST (GPIO13)",
            "  Pin 3: LCD_CS (GPIO10)  Pin 7: LCD_DC  (GPIO14)",
            "  Pin 4: LCD_MOSI(GPIO11) Pin 8: LCD_BLK (GPIO21)",
        ],
        COL_DISP,
    )

    # Left column
    draw_rounded_box(
        draw,
        LEFT_X,
        260,
        LEFT_W,
        160,
        "Wiring Diagram Notes",
        [
            "• Wires are color-coded; labels mark both ends.",
            "• Dashed = optional / mode-specific path.",
            "• J16: 1 GND, 2 +5V via JP1, 3 PWM, 4 TACH",
            "• JP1/JP2 open by default (5V ESC, 120Ω CAN)",
            "• Pinouts also printed on B.SilkS (bottom side)",
        ],
        MUTED,
    )
    draw_rounded_box(
        draw,
        LEFT_X,
        480,
        LEFT_W,
        135,
        "Bean Probe — K-Type Thermocouple (J3)",
        [
            "• J3 (3.50 mm Screw Terminal, Left Edge):",
            "  Pin 1 (BT-): Alumel (-) — Red / Blue",
            "  Pin 2 (BT+): Chromel (+) — Yellow / Green",
            "• Protected by D10 (PESD5V0S1BA) -> ADS1220 Ch 1",
        ],
        COL_BT_POS,
    )
    draw_rounded_box(
        draw,
        LEFT_X,
        685,
        LEFT_W,
        135,
        "Exhaust / Chamber Probe — K-Type TC (J4)",
        [
            "• J4 (3.50 mm Screw Terminal, Below J3):",
            "  Pin 1 (ET-): Alumel (-) — Red / Blue",
            "  Pin 2 (ET+): Chromel (+) — Yellow / Green",
            "• Protected by D11 (PESD5V0S1BA) -> ADS1220 Ch 0",
        ],
        COL_ET_POS,
    )
    draw_rounded_box(
        draw,
        LEFT_X,
        900,
        LEFT_W,
        160,
        "Mains Heater SSR + AC Load (J10)",
        [
            "• J10 (S2B-XH-A 2-Pin JST-XH, Bottom-Left):",
            "  Pin 1 (Left):  SSR DC- (GND)",
            "  Pin 2 (Right): SSR DC+ (5V CMOS via U8, 25 mA)",
            "• Controls Fotek SSR-25DA / Omron G3NA AC Heater",
        ],
        COL_SSR_POS,
    )

    # Bottom boxes depend on mode
    if mode == "brushed":
        draw_rounded_box(
            draw,
            LEFT_X,
            BOTTOM_Y,
            780,
            195,
            "24V DC Power Supply (Mean Well LRS-75-24)",
            [
                "• 24V DC / 3.2A (75W) Switched-Mode Power Supply",
                "• Connects to J11 (4-Pin 5.08 mm Screw Terminal):",
                "  J11 Pin 1 (24V+): +24V DC Input (D4 TVS; F1/F2 PTC branches)",
                "  J11 Pin 2 (GND):  Power Ground Return (0V)",
            ],
            COL_24V,
        )
        draw_rounded_box(
            draw,
            RIGHT_X - 280,
            BOTTOM_Y,
            780,
            195,
            "24V Brushed DC Blower (Mabuchi RS-385SH-2270)",
            [
                "• Connected directly to J11 Pins 3 & 4 (5.08 mm Screw Terminal):",
                "  J11 Pin 3 (FAN+): +24V via F2 1.1A PTC (SS34 flyback D1)",
                "  J11 Pin 4 (FAN-): Switched Low-Side Drain of Q1 (AOD4184A, 250 Hz PWM)",
                "• Note: Leave J16 (4-Pin ESC Header) unconnected in Brushed DC mode",
            ],
            COL_FAN_NEG,
        )
    else:
        draw_rounded_box(
            draw,
            LEFT_X,
            BOTTOM_Y,
            820,
            205,
            "24V Brushless BLDC ESC + 3-Phase Blower Motor (with Tachometer FG)",
            [
                "• ESC 4-Pin Cable -> J16 (S4B-XH-A JST-XH): 1=GND, 2=+5V via JP1, 3=PWM, 4=FAN_TACH",
                "• ESC 24V Power Input -> J11 Pin 1 (24V+) & Pin 2 (GND) (use Pin 1 for >1.1A ESC)",
                "• ESC 3-Phase Output (U / V / W) -> Brushless Blower Motor",
                "• Note: Leave J11 Pin 4 (FAN- MOSFET Drain) unconnected in Brushless ESC mode!",
            ],
            COL_ESC_PWM,
        )
        draw_rounded_box(
            draw,
            RIGHT_X - 280,
            BOTTOM_Y,
            780,
            195,
            "24V DC Power Supply (Mean Well LRS-75-24)",
            [
                "• 24V DC / 3.2A (75W) Switched-Mode Power Supply",
                "• Connects to J11 (4-Pin 5.08 mm Screw Terminal):",
                "  J11 Pin 1 (24V+): +24V DC Input (D4 TVS; F1/F2 PTC branches)",
                "  J11 Pin 2 (GND):  Power Ground Return (0V)",
            ],
            COL_24V,
        )

    # Connector pad coordinates
    p_j1 = pt_on_pcb(166.5, 28.7)
    p_j14 = pt_on_pcb(177.7, 34.0)
    p_j3_1 = pt_on_pcb(159.2, 58.1)
    p_j3_2 = pt_on_pcb(159.2, 61.6)
    p_j4_1 = pt_on_pcb(159.2, 66.2)
    p_j4_2 = pt_on_pcb(159.2, 69.7)
    p_j10_1 = pt_on_pcb(164.2, 77.2)
    p_j10_2 = pt_on_pcb(166.7, 77.2)
    p_j16_1 = pt_on_pcb(173.0, 77.2)
    p_j16_2 = pt_on_pcb(175.5, 77.2)
    p_j16_3 = pt_on_pcb(178.0, 77.2)
    p_j16_4 = pt_on_pcb(180.5, 77.2)
    p_j11_1 = pt_on_pcb(186.8, 81.35)
    p_j11_2 = pt_on_pcb(191.88, 81.35)
    p_j11_3 = pt_on_pcb(196.96, 81.35)
    p_j11_4 = pt_on_pcb(202.04, 81.35)
    p_j15 = pt_on_pcb(211.0, 41.5)
    p_j13 = pt_on_pcb(211.0, 67.8)

    # --- Top wires ---
    draw_wire(draw, [p_j1, (p_j1[0], TOP_BOX_Y + 110)], COL_USB, 4)
    draw_label(draw, "USB-C Cable", p_j1[0] - 76, 287, COL_USB)

    draw_wire(
        draw,
        [p_j14, (p_j14[0], 285), (1250, 285), (1250, TOP_BOX_Y + 110)],
        COL_RGB,
        4,
    )
    draw_label(draw, "3-Pin JST-XH", 1110, 268, COL_RGB)

    # --- Right wires ---
    draw_wire(
        draw,
        [p_j15, (1575, p_j15[1]), (1575, 340), (RIGHT_X, 340)],
        COL_TOUCH,
        4,
    )
    draw_label(draw, "6-Pin JST-XH", 1536, 320, COL_TOUCH)

    draw_wire(
        draw,
        [p_j13, (1575, p_j13[1]), (1575, 700), (RIGHT_X, 700)],
        COL_DISP,
        4,
    )
    draw_label(draw, "8-Pin JST-XH", 1536, 680, COL_DISP)

    # --- Thermocouple wires (four nested, non-crossing lanes) ---
    # BT-: pad y=739.6 -> box y=525, lane x=690
    draw_wire(draw, [p_j3_1, (690, p_j3_1[1]), (690, 525), (550, 525)], COL_BT_NEG, 4)
    draw_label(draw, "BT- (Alumel)", 620, 512, COL_BT_NEG)
    # BT+: pad y=784 -> box y=565, lane x=672
    draw_wire(draw, [p_j3_2, (672, p_j3_2[1]), (672, 565), (550, 565)], COL_BT_POS, 4)
    draw_label(draw, "BT+ (Chromel)", 620, 552, COL_BT_POS)
    # ET-: pad y=842.3 -> box y=730, lane x=654
    draw_wire(draw, [p_j4_1, (654, p_j4_1[1]), (654, 730), (550, 730)], COL_ET_NEG, 4)
    draw_label(draw, "ET- (Alumel)", 615, 717, COL_ET_NEG)
    # ET+: pad y=886.7 -> box y=770, lane x=636
    draw_wire(draw, [p_j4_2, (636, p_j4_2[1]), (636, 770), (550, 770)], COL_ET_POS, 4)
    draw_label(draw, "ET+ (Chromel)", 615, 757, COL_ET_POS)

    # --- SSR wires (J10 bottom-left edge -> SSR box lower-left) ---
    # Pin 1 GND (left pin) -> upper endpoint y=1000; Pin 2 SSR+ (right pin) -> lower y=1045.
    draw_wire(draw, [p_j10_1, (p_j10_1[0], 1000), (550, 1000)], COL_SSR_NEG, 4)
    draw_label(draw, "SSR- (GND)", 680, 987, COL_SSR_NEG)
    draw_wire(draw, [p_j10_2, (p_j10_2[0], 1045), (550, 1045)], COL_SSR_POS, 4)
    draw_label(draw, "SSR+ (5V PWM)", 685, 1032, COL_SSR_POS)

    # --- Power / blower / ESC wires ---
    if mode == "brushed":
        # Power box is bottom-left: J11 Pin1 -> upper y=1260, Pin2 -> lower y=1310.
        draw_wire(
            draw,
            [p_j11_1, (p_j11_1[0], 1270), (840, 1270)],
            COL_24V,
            5,
        )
        draw_label(draw, "+24V DC IN (J11 Pin 1)", 950, 1250, COL_24V)
        draw_wire(
            draw,
            [p_j11_2, (p_j11_2[0], 1320), (840, 1320)],
            COL_GND,
            5,
        )
        draw_label(draw, "GND Return (J11 Pin 2)", 950, 1338, COL_GND)

        # Blower box is bottom-right: route below PCB and enter box top.
        # Pin 4 (right) -> upper lane y=1140, dest x=1560.
        # Pin 3 (left)  -> lower lane y=1180, dest x=1500.
        draw_wire(
            draw,
            [p_j11_4, (p_j11_4[0], 1140), (1560, 1140), (1560, BOTTOM_Y)],
            COL_FAN_NEG,
            5,
        )
        draw_label(draw, "FAN- (MOSFET Drain, J11 Pin 4)", 1420, 1128, COL_FAN_NEG)
        draw_wire(
            draw,
            [p_j11_3, (p_j11_3[0], 1180), (1500, 1180), (1500, BOTTOM_Y)],
            COL_FAN_POS,
            5,
        )
        draw_label(draw, "FAN+ (+24V via F2, J11 Pin 3)", 1360, 1198, COL_FAN_POS)
    else:
        # Power box is bottom-right: Pin1 -> lower y=1320, Pin2 -> upper y=1270.
        draw_wire(
            draw,
            [p_j11_2, (p_j11_2[0], 1270), (1360, 1270)],
            COL_GND,
            5,
        )
        draw_label(draw, "GND / ESC BAT- (Pin 2)", 1268, 1250, COL_GND)
        draw_wire(
            draw,
            [p_j11_1, (p_j11_1[0], 1320), (1360, 1320)],
            COL_24V,
            5,
        )
        draw_label(draw, "+24V / ESC BAT+ (Pin 1)", 1268, 1338, COL_24V)

        # ESC box is bottom-left: route J16 signals down, left, then into box top.
        # Sources x: pin1=922, pin2=954, pin3=986, pin4=1017 (left -> right).
        # Destinations on box top (left -> right): 520, 600, 680, 760.
        # Lanes increase downward with source x.
        draw_wire(
            draw,
            [p_j16_1, (p_j16_1[0], 1128), (520, 1128), (520, BOTTOM_Y)],
            COL_ESC_GND,
            4,
        )
        draw_label(draw, "J16 Pin 1: ESC GND", 840, 1128, COL_ESC_GND)

        draw_wire(
            draw,
            [p_j16_2, (p_j16_2[0], 1155), (600, 1155), (600, BOTTOM_Y)],
            COL_ESC_5V,
            4,
            dashed=True,
        )
        draw_label(draw, "J16 Pin 2: +5V via JP1 (optional)", 780, 1155, COL_ESC_5V)

        draw_wire(
            draw,
            [p_j16_3, (p_j16_3[0], 1182), (680, 1182), (680, BOTTOM_Y)],
            COL_ESC_PWM,
            4,
        )
        draw_label(draw, "J16 Pin 3: 5V PWM", 840, 1182, COL_ESC_PWM)

        draw_wire(
            draw,
            [p_j16_4, (p_j16_4[0], 1209), (760, 1209), (760, BOTTOM_Y)],
            COL_ESC_TACH,
            4,
        )
        draw_label(draw, "J16 Pin 4: FAN_TACH (FG)", 900, 1209, COL_ESC_TACH)

    img.save(out_path)


def main():
    render("brushed", IMAGES / "wiring-brushed-dc.png")
    render("brushless", IMAGES / "wiring-brushless-esc.png")
    print("Wrote wiring-brushed-dc.png and wiring-brushless-esc.png")


if __name__ == "__main__":
    main()

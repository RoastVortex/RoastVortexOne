// ==============================================================================
// File: CAD/enclosure/roastvortex_one_case.scad
// Description: Protective Snap-Fit Travel & Bench Enclosure for the RoastVortex One
//              24V All-SMD Coffee Roaster Controller PCB (66.0 x 62.0 x 1.6 mm).
//
// Intended Print Orientations (100% Support-Free):
//   - Base Shell (`part = "base"`):
//       Printed upright (+Z up, outer bottom face Z = -5.60 mm placed on build plate Z = 0).
//       Uses 0.8 mm x 45 deg bed chamfers, through M3 thread-forming pilots in the corner standoffs
//       (no counterbores, no bridge webs), and open-top U-notches for all lower connector cradles.
//       The PCB is screwed down into the base; the lid is snap-fit only.
//   - Snap-Fit Lid (`part = "lid"`):
//       Printed flipped 180 deg upside-down (+Z outer roof Z = +15.80 mm placed flat on
//       build plate Z = 0). Every perimeter wall, shiplap snap-fit latch, connector shroud
//       chimney, and print-in-place RST/BOOT button plunger grows straight up from the build
//       plate with zero overhangs and zero supports. The lid is a plain closed shell — it has no
//       PCB pillars and no corner screw holes.
// ==============================================================================

include <BOSL2/std.scad>

// --- Render / Export Mode Selector ---
// "assembly"           : Closed multi-color assembly in KiCad 3D board coordinate frame
// "exploded"           : Exploded assembly showing Base Shell, PCB, and Snap-Fit Lid
// "base"               : Printable Base Shell (oriented flat on Z = 0 build plate)
// "lid"                : Printable Snap-Fit Lid (flipped 180 deg flat on Z = 0 build plate)
// "print_plate"        : Side-by-side Base Shell + flipped Snap-Fit Lid on Z = 0 build plate
// "base_assembled_pose": Base Shell in KiCad 3D board coordinates (for collision audit)
// "lid_assembled_pose" : Snap-Fit Lid in KiCad 3D board coordinates (for collision audit)
part       = "assembly";
show_pcb   = true;
explode_dz = 22.0;

// --- PCB & Enclosure Master Constants (mm, KiCad 3D Board Frame: PCB bottom Z = 0) ---
pcb_w            = 66.00;
pcb_l            = 62.00;
pcb_t            = 1.60;
pcb_corner_r     = 2.00;
pcb_xy_clear     = 0.40;

cav_w            = pcb_w + 2 * pcb_xy_clear; // 66.80 mm (x in [-33.40, +33.40])
cav_l            = pcb_l + 2 * pcb_xy_clear; // 62.80 mm (y in [-31.40, +31.40])
cav_r            = pcb_corner_r + pcb_xy_clear; // 2.40 mm

wall_t           = 2.80;
case_w           = cav_w + 2 * wall_t;       // 72.40 mm (x in [-36.20, +36.20])
case_l           = cav_l + 2 * wall_t;       // 68.40 mm (y in [-34.20, +34.20])
case_r           = cav_r + wall_t;           // 5.20 mm

base_floor_t     = 2.00;
standoff_h       = 3.60;                     // Clears bottom THT pins (z_min = -2.905 mm) by 0.70 mm
base_bot_z       = -(standoff_h + base_floor_t); // -5.60 mm
base_floor_z     = -standoff_h;              // -3.60 mm
pcb_rest_z       = -0.05;                    // 0.05 mm below nominal Z = 0.00 PCB bottom

split_z          = 4.80;                     // Base-to-Lid parting plane (straddles all side ports)
shiplap_h        = 2.20;                     // Shiplap overlap height (z in [+4.80, +7.00])
shiplap_gap      = 0.15;                     // Radial slip-fit clearance between Base lip and Lid skirt
snap_z           = 5.90;                     // Center Z of 45 deg snap-fit detent bead/groove
snap_depth       = 0.42;                     // Radial engagement of snap-fit detent

lid_top_z        = 15.80;                    // Flush outer lid roof (0.40 mm above J11 z_max = +15.395 mm)
lid_roof_t       = 2.00;
lid_ceil_z       = lid_top_z - lid_roof_t;   // +13.80 mm interior ceiling

// --- Exact Component Coordinates in Centered PCB Frame [X, Y] (mm) ---
pcb_hole_positions = [
  [-29.50,  27.50], // H1 (NW)
  [ 29.50,  27.50], // H2 (NE)
  [-29.50, -27.50], // H3 (SW)
  [ 29.50, -27.50]  // H4 (SE)
];

sw_positions = [
  [ -9.80,  -0.50], // SW1 (RST)
  [ -3.60,  -0.50]  // SW2 (BOOT)
];

// Through M3 thread-forming pilot: a Ø2.40 bore from the standoff top face clear through the outer
// floor, with a Ø3.40 x 0.45 lead-in at the mouth and a 0.30 x 45 deg deburr at the exit.
// Going all the way through lets the displaced thread-forming swarf escape instead of compacting at
// the bottom of a blind pocket, so the screw seats fully. A vertical bore never bridges.
module m3ThreadFormingPilot(
  z_top = 0,
  z_exit = -6.00,
  d_pilot = 2.40,
  d_lead = 3.40,
  h_lead = 0.45,
  d_exit_lead = 3.00,
  h_exit_lead = 0.30
) {
  translate([0, 0, z_top]) {
    down(z_top - z_exit)
      cyl(d = d_pilot, h = (z_top - z_exit) + 0.05, $fn = 40, anchor = BOTTOM);
    down(h_lead)
      cyl(d1 = d_pilot, d2 = d_lead, h = h_lead + 0.01, $fn = 40, anchor = BOTTOM);
  }
  translate([0, 0, z_exit])
    cyl(d1 = d_exit_lead, d2 = d_pilot, h = h_exit_lead + 0.01, $fn = 40, anchor = BOTTOM);
}

// 45 deg double-beveled horizontal snap-fit ridge along X axis (nose pointing in dir_y = +1 or -1)
module snapBeadAlongX(len_x, dir_y = 1, r_depth = snap_depth) {
  yrot(90)
    linear_extrude(height = len_x, center = true)
    polygon([
      [ -r_depth * 1.25, -dir_y * r_depth * 1.10 ],
      [  r_depth * 1.25, -dir_y * r_depth * 1.10 ],
      [  r_depth * 1.25,  0.00 ],
      [  0.00,            dir_y * r_depth ],
      [ -r_depth * 1.25,  0.00 ]
    ]);
}

// 45 deg double-beveled horizontal snap-fit ridge along Y axis (nose pointing in dir_x = +1 or -1)
module snapBeadAlongY(len_y, dir_x = 1, r_depth = snap_depth) {
  zrot(90)
    snapBeadAlongX(len_y, -dir_x, r_depth);
}

// All perimeter side-wall connector port volumes (all straddle split_z = +4.80 mm)
module perimeterConnectorCutouts() {
  // 1. North Edge (+Y): J1 (USB-C) at x = -20.50 mm + external beveled USB-C overmold recess.
  // The recess runs from z = +0.20 mm to +7.80 mm, i.e. ABOVE both the split plane (+4.80) and the
  // base shiplap-lip top (+7.00), so the port is an open-top notch in both halves and never leaves
  // a thin unsupported ceiling (bridge) across the wall.
  translate([-20.50, cav_l / 2 - 1.50, 1.15])
    cuboid([10.30, wall_t + 3.50, 4.35], rounding = 0.8, edges = "Y", $fn = 28, anchor = BOTTOM + FRONT);
  translate([-20.50, case_l / 2 + 0.20, 0.20])
    prismoid(
      size1 = [12.00, 3.20],
      size2 = [13.80, 3.20],
      h = 7.60,
      rounding = 1.0,
      $fn = 24,
      anchor = BOTTOM + BACK
    );
  // Eliminate thin septum between J1 (-20.50) and J14 (-9.30) below split_z
  translate([-15.10, cav_l / 2 - 1.50, 1.15])
    cuboid([2.40, wall_t + 3.50, split_z - 1.15 + 0.05], anchor = BOTTOM + FRONT);

  // 2. North Edge (+Y): J14 (SK6812 RGB 3P JST-XH) at x in [-14.25, -4.35]
  translate([-9.30, cav_l / 2 - 1.50, 1.15])
    cuboid([11.00, wall_t + 3.50, 7.55], rounding = 0.6, edges = "Y", $fn = 24, anchor = BOTTOM + FRONT);

  // 3 & 4. West Edge (-X): Unified upper bay for LS1 (SPEAKER 2P JST-PH) & J12 (I2C AUX 4P JST-PH) at y in [+3.50, +22.15]
  translate([-cav_w / 2 + 1.50, 12.83, 1.15])
    cuboid([wall_t + 3.50, 18.65, 6.25], rounding = 0.6, edges = "X", $fn = 24, anchor = BOTTOM + RIGHT);

  // 5. West Edge (-X): J3 & J4 (BT / ET K-Type Thermocouple 3.50 mm Screw Terminals) at y in [-15.47, -0.90]
  translate([-cav_w / 2 + 1.50, -8.18, 1.15])
    cuboid([wall_t + 3.50, 15.80, 10.25], rounding = 0.7, edges = "X", $fn = 24, anchor = BOTTOM + RIGHT);

  // 6. South Edge (-Y): Unified bay for J10 (SSR 2P JST-XH) & J16 (ESC / TACH 4P JST-XH) at x in [-25.85, -3.45]
  translate([-14.65, -cav_l / 2 + 1.50, 1.15])
    cuboid([22.40, wall_t + 3.50, 7.55], rounding = 0.6, edges = "Y", $fn = 24, anchor = BOTTOM + BACK);

  // 7. South Edge (-Y): J11 (24V+ / GND / FAN+ / FAN- 5.08 mm 4P Screw Terminal) at x in [-3.48, +17.58]
  translate([7.05, -cav_l / 2 + 1.50, 1.15])
    cuboid([22.30, wall_t + 3.50, 12.15], rounding = 0.8, edges = "Y", $fn = 24, anchor = BOTTOM + BACK);
  // Eliminate thin septum between J16 (-3.45) and J11 (-4.10) below z = +8.70 mm
  translate([-3.80, -cav_l / 2 + 1.50, 1.15])
    cuboid([2.00, wall_t + 3.50, 7.55], anchor = BOTTOM + BACK);

  // 8. East Edge (+X): J13 (SPI DISPLAY 8P JST-XH) at y in [-22.95, -0.55]
  translate([cav_w / 2 - 1.50, -11.75, 1.15])
    cuboid([wall_t + 3.50, 23.60, 7.55], rounding = 0.6, edges = "X", $fn = 24, anchor = BOTTOM + LEFT);

  // 9. East Edge (+X): J15 (TOUCH / I2C 6P JST-XH) at y in [+5.75, +24.00]
  translate([cav_w / 2 - 1.50, 14.88, 1.15])
    cuboid([wall_t + 3.50, 19.50, 7.55], rounding = 0.6, edges = "X", $fn = 24, anchor = BOTTOM + LEFT);
}

// Snap-Fit Detent Beads positioned on the 4 solid wall zones inside the shiplap seam
module snapFitDetentBeads(clearance_grow = 0.0) {
  r_d = snap_depth + clearance_grow;
  len_pad = 2 * clearance_grow;
  lip_y = (cav_l + wall_t - shiplap_gap) / 2;
  lip_x = (cav_w + wall_t - shiplap_gap) / 2;

  // 1. North-East Wall (+Y, x = +14.0 mm, width = 12.0 mm)
  translate([14.00, lip_y, snap_z])
    snapBeadAlongX(12.00 + len_pad, 1, r_d);

  // 2. South-East Wall (-Y, x = +23.2 mm, width = 7.2 mm)
  translate([23.20, -lip_y, snap_z])
    snapBeadAlongX(7.20 + len_pad, -1, r_d);

  // 3. West-South Wall (-X, y = -20.5 mm, width = 7.2 mm)
  translate([-lip_x, -20.50, snap_z])
    snapBeadAlongY(7.20 + len_pad, -1, r_d);

  // 4. East-Mid Wall (+X, y = +2.65 mm in front of vertical CAN header J17, width = 4.6 mm)
  translate([lip_x, 2.65, snap_z])
    snapBeadAlongY(4.60 + len_pad, 1, r_d);
}

// Rounded-Z cuboid with 45-deg bottom and/or top perimeter bed chamfers (zero BOSL2 warnings)
module chamferedRoundedBox(size, r_z, ch_bot = 0, ch_top = 0) {
  w = size[0];
  l = size[1];
  h = size[2];
  intersection() {
    cuboid([w, l, h], rounding = r_z, edges = "Z", $fn = 64, anchor = BOTTOM);
    hull() {
      if (ch_bot > 0) {
        cuboid([w - 2 * ch_bot, l - 2 * ch_bot, 0.01], anchor = BOTTOM);
      }
      up(ch_bot)
        cuboid([w + 1.0, l + 1.0, max(0.01, h - ch_bot - ch_top)], anchor = BOTTOM);
      if (ch_top > 0) {
        up(h)
          cuboid([w - 2 * ch_top, l - 2 * ch_top, 0.01], anchor = TOP);
      }
    }
  }
}

// ==============================================================================
// PART 1: Base Shell (`roastVortexOneCaseBase`)
// ==============================================================================
module roastVortexOneCaseBase() {
  // Intended print orientation: Upright (+Z up, Z = base_bot_z = -5.60 mm on build plate).
  difference() {
    union() {
      // Main lower outer box (z in [-5.60, +4.80]) + inner shiplap lip (z in [+4.80, +7.00])
      difference() {
        union() {
          up(base_bot_z)
            chamferedRoundedBox(
              [case_w, case_l, split_z - base_bot_z],
              r_z = case_r,
              ch_bot = 0.8,
              ch_top = 0.0
            );

          // Inner shiplap step rim rising above split_z (z in [+4.80, +7.00])
          up(split_z - 0.1)
            chamferedRoundedBox(
              [cav_w + wall_t - shiplap_gap, cav_l + wall_t - shiplap_gap, shiplap_h + 0.1],
              r_z = cav_r + wall_t / 2,
              ch_bot = 0.0,
              ch_top = 0.45
            );

          // 4 outward-facing 45-deg snap beads on the shiplap lip
          snapFitDetentBeads(clearance_grow = 0.0);
        }

        // Main interior cavity above base_floor_z (-3.60 mm)
        up(base_floor_z)
          cuboid(
            [cav_w, cav_l, lid_top_z - base_floor_z + 2.0],
            rounding = cav_r,
            edges = "Z",
            $fn = 64,
            anchor = BOTTOM
          );
      }

      // 4 Corner PCB Standoffs at H1..H4 ((+-29.50, +-27.50), z in [-3.60, -0.05])
      for (pt = pcb_hole_positions)
        translate([pt[0], pt[1], base_floor_z - 0.1])
          cyl(
            d1 = 7.60,
            d2 = 6.30,
            h = (pcb_rest_z - base_floor_z) + 0.1,
            $fn = 48,
            anchor = BOTTOM
          );

      // Corner & mid-wall PCB edge support ledges (z in [-3.60, -0.05])
      for (sx = [-1, 1], sy = [-1, 1])
        translate([sx * (cav_w / 2 - 1.20), sy * (cav_l / 2 - 1.20), base_floor_z - 0.1])
          cyl(d = 5.20, h = (pcb_rest_z - base_floor_z) + 0.1, $fn = 36, anchor = BOTTOM);

      // Stiffening floor ribs between standoffs (z in [-3.60, -3.00], well below -2.905 mm THT pins)
      for (y_rib = [-14.0, 0.0, 14.0])
        translate([0, y_rib, base_floor_z - 0.1])
          cuboid([cav_w - 16.0, 1.60, 0.65], rounding = 0.3, edges = "Z", $fn = 20, anchor = BOTTOM);
    }

    // Subtract all perimeter connector ports (all form open-top U-channels in Base Shell)
    perimeterConnectorCutouts();

    // 4 through M3 thread-forming pilots in the corner standoffs. The PCB is driven down onto the
    // standoffs with 4 x M3 x 6 pan-head screws (self-tapping into the ABS/PC); the lid is snap-fit
    // only, so it needs no corner holes at all. The bore exits the outer floor so thread-cutting
    // swarf cannot pack into the bottom of the hole.
    for (pt = pcb_hole_positions)
      translate([pt[0], pt[1], 0])
        m3ThreadFormingPilot(z_top = pcb_rest_z, z_exit = base_bot_z - 0.05);

    // Curl-free 45-deg slanted bottom ventilation louvers under power & MCU zones
    for (col_x = [-12.0, 12.0])
      for (row_y = [-18.0, -9.0, 0.0, 9.0, 18.0])
        translate([col_x, row_y, base_bot_z + base_floor_t / 2])
          xrot(45)
          cuboid([13.0, 1.90, base_floor_t * 2.6], rounding = 0.4, edges = "X", $fn = 20);

    // Fingernail / coin snap-release pry slots at the split_z parting line
    translate([14.00, case_l / 2 + 0.1, split_z])
      cuboid([7.00, 1.20, 1.10], chamfer = 0.35, anchor = BACK + TOP);
    translate([23.20, -case_l / 2 - 0.1, split_z])
      cuboid([5.60, 1.20, 1.10], chamfer = 0.35, anchor = FRONT + TOP);
    translate([-case_w / 2 - 0.1, -20.50, split_z])
      cuboid([1.20, 5.60, 1.10], chamfer = 0.35, anchor = LEFT + TOP);

    // Bottom identification deboss on outer floor (Z = base_bot_z)
    translate([0, 24.50, base_bot_z - 0.01])
      yrot(180)
      linear_extrude(height = 0.45)
      text("ROASTVORTEX ONE", size = 3.6, font = "Liberation Sans:style=Bold", halign = "center", valign = "center");
    translate([0, -24.50, base_bot_z - 0.01])
      yrot(180)
      linear_extrude(height = 0.45)
      text("24V ALL-SMD CONTROLLER", size = 2.9, font = "Liberation Sans:style=Bold", halign = "center", valign = "center");
  }
}

// ==============================================================================
// PART 2: Snap-Fit Lid (`roastVortexOneCaseLid`)
// ==============================================================================
module roastVortexOneCaseLid() {
  // Intended print orientation: Flipped 180 deg upside-down (+Z roof Z = +15.80 mm on build plate).
  difference() {
    union() {
      // Main upper shell (z in [+4.80, +15.80])
      difference() {
        up(split_z)
          chamferedRoundedBox(
            [case_w, case_l, lid_top_z - split_z],
            r_z = case_r,
            ch_bot = 0.0,
            ch_top = 0.8
          );

        // Main interior ceiling cavity (z in [+4.70, +13.80])
        up(split_z - 0.1)
          cuboid(
            [cav_w, cav_l, lid_ceil_z - split_z + 0.1],
            rounding = cav_r,
            edges = "Z",
            $fn = 64,
            anchor = BOTTOM
          );

        // Female shiplap recess accepting Base Shell's inner lip (z in [+4.70, +7.25])
        up(split_z - 0.1)
          cuboid(
            [cav_w + wall_t + shiplap_gap, cav_l + wall_t + shiplap_gap, shiplap_h + 0.35],
            rounding = cav_r + wall_t / 2,
            edges = "Z",
            $fn = 64,
            anchor = BOTTOM
          );

        // Matching female snap-fit detent grooves inside the Lid's outer skirt
        snapFitDetentBeads(clearance_grow = 0.08);
      }

      // 2. Internal Protective Shroud Collar around J11 (24V/FAN Screw Terminal, z in [+8.80, +13.85])
      translate([7.05, -24.85, 8.80])
        cuboid([23.20, 10.60, lid_ceil_z - 8.80 + 0.1], rounding = 1.2, edges = "Z", $fn = 28, anchor = BOTTOM);

      // 3. Internal Protective Shroud Collar around J3 & J4 (BT/ET Screw Terminals, z in [+11.15, +13.85])
      translate([-28.60, -8.18, 11.15])
        cuboid([9.60, 16.20, lid_ceil_z - 11.15 + 0.1], rounding = 1.0, edges = "Z", $fn = 24, anchor = BOTTOM);

      // 4. Internal Protective Shroud Collar around J17 (Vertical CAN Bus Header, z in [+7.95, +13.85])
      translate([29.05, 2.68, 7.95])
        cuboid([8.60, 7.40, lid_ceil_z - 7.95 + 0.1], rounding = 1.0, edges = "Z", $fn = 24, anchor = BOTTOM);

      // 5. Print-in-Place Cantilever Tactile Button Plungers for SW1 (RST) & SW2 (BOOT).
      //    Max diameter stays below the 2 x 1.555 mm inner edge of the U-slot legs, so the plunger
      //    is never nicked by the slot cut (which would leave a small bridged ledge).
      for (sw = sw_positions)
        translate([sw[0], sw[1], 3.55])
          cyl(d1 = 2.55, d2 = 2.95, h = (lid_ceil_z - 3.55) + 0.1, $fn = 36, anchor = BOTTOM);
    }

    // Subtract all perimeter connector ports (all form open-top U-channels when Lid is flipped 180 deg)
    perimeterConnectorCutouts();

    // Vertical flex-relief slots flanking the 4 snap-fit latch zones on the Lid skirt
    for (x_slot = [7.60, 20.40])
      translate([x_slot, cav_l / 2 + wall_t / 2, split_z - 0.1])
        cuboid([0.90, wall_t + 1.0, shiplap_h + 1.2], anchor = BOTTOM);
    for (x_slot = [19.20, 27.20])
      translate([x_slot, -(cav_l / 2 + wall_t / 2), split_z - 0.1])
        cuboid([0.90, wall_t + 1.0, shiplap_h + 1.2], anchor = BOTTOM);
    for (y_slot = [-24.50, -16.50])
      translate([-(cav_w / 2 + wall_t / 2), y_slot, split_z - 0.1])
        cuboid([wall_t + 1.0, 0.90, shiplap_h + 1.2], anchor = BOTTOM);

    // 1. J11 (24V / FAN) Interior Ceiling Clearance Pocket (z in [+8.50, +15.55]) & Top Screwdriver Window
    translate([7.05, -25.15, 8.50])
      cuboid([21.80, 10.60, 7.05], rounding = 0.8, edges = "Z", $fn = 24, anchor = BOTTOM);
    translate([7.25, -25.05, 13.00])
      prismoid(
        size1 = [19.80, 7.20],
        size2 = [20.60, 8.00],
        h = lid_top_z - 13.00 + 0.1,
        rounding = 0.8,
        $fn = 24,
        anchor = BOTTOM
      );

    // 2. J3 & J4 (BT / ET TC) Top Screwdriver Access Window (z in [+11.00, +15.85])
    translate([-28.55, -8.18, 11.00])
      prismoid(
        size1 = [6.20, 14.00],
        size2 = [7.20, 15.00],
        h = lid_top_z - 11.00 + 0.1,
        rounding = 0.8,
        $fn = 24,
        anchor = BOTTOM
      );

    // 3. J17 (Vertical CAN Bus Header) Flared Top Plug Access Chimney (z in [+7.80, +15.85])
    translate([29.05, 2.68, 7.80])
      prismoid(
        size1 = [6.80, 5.40],
        size2 = [8.20, 6.80],
        h = lid_top_z - 7.80 + 0.1,
        rounding = 0.7,
        $fn = 24,
        anchor = BOTTOM
      );

    // 4. Print-in-Place Cantilever U-Slots around SW1 (RST) & SW2 (BOOT) Button Paddles
    for (sw = sw_positions) {
      // U-shaped through-slot (South + East + West legs, hinged at North y = +4.80 mm)
      translate([sw[0], -3.60, lid_ceil_z - 0.5])
        cuboid([4.80, 0.85, lid_roof_t + 1.0], anchor = BOTTOM);
      for (dx = [-1.98, 1.98])
        translate([sw[0] + dx, 0.60, lid_ceil_z - 0.5])
          cuboid([0.85, 8.40, lid_roof_t + 1.0], anchor = BOTTOM);
      // Living-hinge flex relief groove on interior ceiling at North root (y = +4.20 mm)
      translate([sw[0], 4.20, lid_ceil_z - 0.1])
        cuboid([4.00, 1.80, 0.85], anchor = BOTTOM);
      // Tactile finger dimple on top of button paddle
      translate([sw[0], -0.50, lid_top_z + 0.35])
        sphere(d = 3.20, $fn = 28);
    }

    // 5. 45-Deg Slanted Protective Ventilation Louvers over ESP32-S3 & Buck/LDO Zone
    for (row_y = [8.50, 13.00, 17.50, 22.00])
      translate([7.20, row_y, lid_ceil_z + lid_roof_t / 2])
        xrot(45)
        cuboid([15.50, 1.70, lid_roof_t * 2.6], rounding = 0.35, edges = "X", $fn = 20);

    // 6. Top-Surface Port & Control Labels (0.45 mm deep deboss on flat Z = +15.80 mm roof)
    lidTopLabels();
  }
}

module lidTopLabel(pos, txt, sz = 2.3, rot_z = 0) {
  translate([pos[0], pos[1], lid_top_z - 0.45])
    zrot(rot_z)
    linear_extrude(height = 0.60)
    text(txt, size = sz, font = "Liberation Sans:style=Bold", halign = "center", valign = "center");
}

module lidTopLabels() {
  // Brand & Board Title
  lidTopLabel([ 7.20, 27.20], "ROASTVORTEX ONE", 2.6, 0);

  // North Edge Connectors
  lidTopLabel([-20.50, 30.20], "USB-C", 2.1, 0);
  lidTopLabel([ -9.30, 30.20], "RGB", 2.1, 0);

  // West Edge Connectors
  lidTopLabel([-31.20, 18.55], "SPKR", 2.0, 90);
  lidTopLabel([-31.20,  9.10], "I2C", 2.0, 90);
  lidTopLabel([-21.80, -4.40], "BT", 2.0, 0);
  lidTopLabel([-21.80,-11.40], "ET", 2.0, 0);

  // South Edge Connectors (aligned 1:1 with J10, J16, and J11 5.08 mm screw centers)
  lidTopLabel([-21.55,-30.20], "SSR", 2.0, 0);
  lidTopLabel([-10.25,-30.20], "ESC", 2.0, 0);
  lidTopLabel([ -0.20,-18.90], "24V+", 1.70, 90);
  lidTopLabel([  4.88,-18.90], "GND", 1.70, 90);
  lidTopLabel([  9.96,-18.90], "FAN+", 1.70, 90);
  lidTopLabel([ 15.04,-18.90], "FAN-", 1.70, 90);

  // East Edge Connectors
  lidTopLabel([ 31.20, 14.88], "TOUCH", 2.1, -90);
  lidTopLabel([ 22.20,  2.68], "CAN", 2.0, 0);
  lidTopLabel([ 31.20,-11.75], "DISPLAY", 2.1, -90);

  // Tactile Buttons (LEDs & test points stay fully enclosed, so they are intentionally unlabelled)
  lidTopLabel([-10.60,  6.70], "RST", 1.65, 0);
  lidTopLabel([ -2.80,  6.70], "BOOT", 1.65, 0);
}

// ==============================================================================
// Reference Populated RoastVortex One PCB Placeholder (for standalone SCAD view)
// ==============================================================================
module roastVortexOneReferencePcb() {
  color("#1f4d2e")
    difference() {
      up(0)
        cuboid([pcb_w, pcb_l, pcb_t], rounding = pcb_corner_r, edges = "Z", $fn = 48, anchor = BOTTOM);
      for (pt = pcb_hole_positions)
        translate([pt[0], pt[1], -0.1])
          cyl(d = 3.20, h = pcb_t + 0.2, $fn = 36, anchor = BOTTOM);
    }
}

// ==============================================================================
// Top-Level Dispatcher
// ==============================================================================
if (part == "base") {
  // Shift Z = base_bot_z (-5.60 mm) to Z = 0 build plate
  up(-base_bot_z)
    roastVortexOneCaseBase();
} else if (part == "lid") {
  // Flip 180 deg around X so flat outer roof Z = +15.80 mm rests on Z = 0 build plate
  up(lid_top_z)
    xrot(180)
    roastVortexOneCaseLid();
} else if (part == "print_plate") {
  color("#2b343b")
    left(case_w / 2 + 5.0)
    up(-base_bot_z)
    roastVortexOneCaseBase();
  color("#387d94")
    right(case_w / 2 + 5.0)
    up(lid_top_z)
    xrot(180)
    roastVortexOneCaseLid();
} else if (part == "base_assembled_pose") {
  roastVortexOneCaseBase();
} else if (part == "lid_assembled_pose") {
  roastVortexOneCaseLid();
} else if (part == "exploded") {
  color("#2b343b")
    down(explode_dz)
    roastVortexOneCaseBase();
  if (show_pcb) {
    roastVortexOneReferencePcb();
  }
  color("#387d94")
    up(explode_dz)
    roastVortexOneCaseLid();
} else {
  color("#2b343b")
    roastVortexOneCaseBase();
  if (show_pcb) {
    roastVortexOneReferencePcb();
  }
  color("#387d94")
    roastVortexOneCaseLid();
}

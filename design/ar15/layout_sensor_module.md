# TrueShot: Sensor Module Layout

Owner: sensor-module design lead. Applies `interfaces.md` §1–§6, the §5a rulings, and **§3a recoil hardening**.
Gun frame: +X muzzle, +Y gun-left, +Z up. Units are mm. CAD paths are relative to `cad/ar15/`.

## 1. Deliverables

| Item | Path |
|---|---|
| Assembly (native, relative paths) | `sensor_module/sensor_module.step+` (86 components) |
| Printed parts (native) | `sensor_module/{chassis, shell_lower, rear_panel, nose, lens_access_door, camera_mount, gasket_lid, gasket_rear, gasket_nose, gasket_door}.step+` |
| Assembly STEP | `export/step/sensor_module.step` (436 solids, validated) |
| Part STEP / STL | `export/step/sensor_module_<part>.step`, `export/stl/sensor_module_<part>.stl` |
| Renders | `media/renders/ar15/sensor_module_{iso, side, front, rear, bottom, section_z-50, section_power_bay, section_vent_baffles}.png` |
| BOM | `design/ar15/BOM_sensor_module.md` |
| New library hardware | `library/fasteners/thumbscrew_m3x8_din653.step+`, `bhcs_m3x8.step+`, `heatset_insert_m25x4.step+` |

**Export naming.**
- Export files are prefixed `sensor_module_` and then the native part name, e.g. `shell_lower.step+` becomes `sensor_module_shell_lower.step`.
- The prefix keeps the shared `export/` folders unambiguous next to the battery-pod and trigger-set exports.
- The battery pod uses the same `<module>_<part>` scheme.
- The assembly export drops the suffix (`sensor_module.step`), matching `trigger_set.step`.

## 2. Architecture

- **Lid (`chassis`), Z -12..-5.**
  - Bolted to the 6 o'clock M-LOK flat first, with 3 × `bhcs_m5x12` and `mlok_tnut` at X 310, 350 and 390.
  - Counterbores Ø10.4: 0.5 deep at X 310 and 350; **1.4 deep at X 390** (head seat Z -10.6), so the X 390 head clears the GS camera by 0.57. That screw's tip sits at Z +1.4, 1.0 below the handguard interior and 5.05 from the barrel (rifle check, §6).
  - **X 390 is M5×12 only.** A longer screw there would hit the handguard or barrel (the tip has 1.0 to the handguard). Do not substitute M5×16 at this position.
  - It carries 6 recoil lugs and 6 × M3 heat-set inserts.
  - **Gasket stiffening ribs (f28–f31):** a 6 × 6 rib stands on the lid top face along each long edge, over the gasket groove, against lid bow between the M3 screws (§6, "Lid bow check").
    - +Y: X 282..436, Y 34..40, Z -5..+1.
    - −Y: X 296..436 (it starts behind the LED pod notch), same section.
    - The R1.5 top-edge fillet under each rib is filled square (f29/f31), so the rib's outer face is flush with the lid side.
    - The ribs sit outboard of the handguard (|Y| ≥ 34 vs ±19.05), 15 mm clear of it, and aft of the FOV (X ≤ 436 vs the lens front at X 445). Rifle check: 0 interference.
  - §5a ruling: approved.
- **Tub (`shell_lower`), Z -69..-12, X 280..442.**
  - Carries all the electronics.
  - Offered up from below and held by 6 × SHCS M3×40 through integral columns (X 300, 325, 372 and 432; Y ±33.75) into the lid inserts.
  - The module comes off the rifle without opening the electronics.
- **Rear panel, X 276..280** (guards to X 252).
  - Carries the NKK S1AL switch (sideways throw, guard ears), the EN3 6-pin umbilical receptacle and the APEM Q8 LED.
  - Screwed with 4 × BHCS M3×8 into inserts in the lid and tub.
- **Nose, X 442..450.2.**
  - Ø50 bezel holding the bonded 37 mm window (window ring to X 455).
  - Screwed from inside the tub with 3 × BHCS M3×8 into inserts in the nose. A TPU gasket sits in a 1.4 × 1.2 groove.
- **Lens access door, X 408.2..441.8, under the lens.**
  - Gasketed and held by 2 × DIN 653 knurled thumbscrews. It opens without tools to reach the zoom and focus knobs (§4).
  - The recess runs out through the front of the tub, so the R4 bottom edge leaves no knife edge.
  - The door now runs the full recess length. It stops 0.2 short of the nose face, with the same 0.2 parting gap at the rear end and both sides, so the door reads as an intentional flush panel. The old 1.7 mm run-out gap is gone.
- **Vent baffles (§6).**
  - Every vent bank (exhaust X 282..292 and intake X 330..365, both sides) has an internal hood behind the straight slots.
  - The hood is a 1.5 wall about 5 mm inboard of the slots (|Y| 30.5..32), with a closed top and closed ends. It is open downward to the cavity through windows in its lower half, and has a Ø2 drain through the floor.
  - Spray through a slot hits the hood wall and drains down. Air turns 180° and goes in or out through the bottom of the hood.
  - The −Y exhaust hood stops at Z −41.2 to clear the EN3 6-pin body, so it is open downward along its full length.
  - Section render: `sensor_module_section_vent_baffles.png`.
- **Camera mount**: a vertical plate with M2.5 inserts for the GS camera, and a shelf carrying the BNO085 on 4 × M2.5.

## 3. Component placement (gun frame)

| Component | Pose / location | Notes |
|---|---|---|
| Pi 5 + Active Cooler + AI HAT+ 26T | Pi PCB bottom Z -40; stack X 292.6..381.1, Y -29.2..28 | 4 tub pillars Ø6 with M2.5 inserts at (296.5 / 354.5, ±24.5); kit spacers and screws |
| GS camera | PCB front (396.6, 0, -44), lens axis +X | 4 × SHCS M2.5×5 into camera_mount inserts |
| CW-VM2812 lens | flange at X 410.1, front glass at X ≤ 445 | knobs face down, toward the access door |
| 37 mm window | X 447.2..455 | §5a: nose and window ≤ 455, glass ≤ 447 |
| BNO085 | X 404..429.4, Y ±11.4, Z -18..-13.5 | 4 × SHCS M2.5×5 on the camera_mount shelf |
| Pololu D36V50F5 | Rz180, bbox X 318..343.4, Y -24..1.4, PCB bottom Z -63 | 3 standoffs + pilot holes on the real hole pattern; the pin edge faces +Y (§5) |
| Pololu S13V25F6 | X 360..382.9, Y -20..2.9, PCB bottom Z -63 | 2 standoffs + pilot holes |
| C470 (Pi rail) | Ø10 × 20 along X, can X 309..329, leads to 332, Y 12, axis Z -59 | strapped cradle |
| C1000 A / B (D36 input) | cans X 335..355 and 360..380 (leads to 358 / 383), Y 12, axis Z -59 | strapped cradles; moved +3 mm so no lead tip can reach the next can (gaps 3.0 and 2.0) |
| NKK S1AL | axis (Y 6, Z -54), body X 279..307.7 | lever tip at X ≈ 240.6 |
| EN3 6p (umbilical, F) | axis (Y -24, Z -52), along -X | rear face |
| EN3 3p (power in, M) | axis +Y at (X 322, Z -53.5), shell to Y 45 | side recess (§5a) |
| APEM Q8 LED | (Y -35, Z -12) on the rear face | sight line verified (§7) |

## 4. Power path and §3a compliance

```
EN3 3p (BAT+/BAT−) ─18 AWG─► NKK S1AL ─► PTC fuse ─┬─► C1000A ∥ C1000B ─► D36V50F5 VIN
                                                   │                       D36 VOUT ─20 AWG ≤ 60 mm─► C470 ─► Pi 5 GPIO 5 V/GND
                                                   └─► S13V25F6 VIN ─► EN3 6p pins 1/2 (servo)
```

| §3a rule | Implementation |
|---|---|
| 1. No friction-fit power joints | All power joints are soldered: EN3 solder cups, NKK lugs, PTC, the capacitors, D36/S13 through-holes and the Pi GPIO pins. No barrel jack, Wago, Dupont or USB-C. The only separable joints are the threaded EN3s. |
| 2. Pi power on GPIO, ≤ 60 mm 20 AWG | 2 × 20 AWG red (5 V) + 2 × 20 AWG black (GND), soldered to D36 VOUT/GND. They land soldered on the **underside** of the Pi 5 GPIO through-holes: pins 2 + 4 (5 V) and 6 + 14 (GND). Lead path below. |
| 2. `usb_max_current_enable=1` | Add to `/boot/firmware/config.txt`. Also recommended: `PSU_MAX_CURRENT=5000` in the bootloader EEPROM (`rpi-eeprom-config --edit`), so the Pi does not limit USB/peripheral current when powered through GPIO. |
| 3. Hold-up capacitors, Ø10 × 20 pockets, strapped | 3 cradles in the tub floor, each with 2 saddles (Ø10.2 cradle, 14 wide) and a 2.4 × 1.2 zip-tie tunnel under each saddle. Each can is held by 2 ties; none hangs on its leads. C1000 A/B sit beside the D36 input side; C470 sits on the 5 V lead between the D36 and the Pi. |
| 5. Every board screwed to bosses | D36: 3 × M2 self-tapping (Ø1.6 pilot) into Ø5 standoffs. S13: 2 × M2. Pi: 4 × M2.5 into inserts. Camera and IMU: 4 × M2.5 each. The EN3s, NKK and LED are panel nuts. Nothing is taped or friction-fitted. |
| 5. Every wire tied within 20 mm of each joint | 9 printed tie anchors (slot 2.8 × 1.4 for a 2.5 mm tie); see the table below. |
| 5. Potted / hot-glued at pads | Hot-melt or neutral-cure silicone (RTV) over every solder joint at D36, S13, the Pi GPIO pins, the capacitor leads and the EN3 cups (assembly note, BOM item). |

**Pi 5 V lead path, measured on the CAD:**

| Segment | Length (mm) |
|---|---|
| D36 VOUT pins (≈ 324.4, -1.1, -61; pin-edge corner, §5) → anchor A8 / C470 junction (316, 4, -50) | 14.7 |
| A8 → Pi GPIO pin 2/4 underside (301.4, 25.8, -41.5) | 27.6 |
| Bend and service allowance | 5 |
| **Total** | **≈ 47, within the 60 limit** (was ≈ 52 with the old assumed VOUT corner) |

The GND leads leave the adjacent GND pins (X ≈ 326.9) on the same path. The C1000A/B input leads run from the VIN pins (X ≈ 329.4) to the cans' +X lead ends: ≈ 29 mm to C1000A, then C1000A to C1000B 25 mm (18 AWG).

**Tie anchors (all in `shell_lower`).** Distance is from the joint to the anchor.

| Anchor | Location | Serves joint | Distance |
|---|---|---|---|
| A1 | (322, 21, -63.75) | EN3 3p solder cups | ≈ 16 |
| A2 | (306, 1.5, -63.75) | NKK S1AL lugs | ≈ 11 |
| A3 | (332.5, 4, -63.75), just off the D36 pin edge | D36 VIN / GND pins | ≈ 6 |
| (A9) | removed: it served the old assumed VOUT corner | VOUT is now ≈ 10 mm in plan from A8 | — |
| A10 | (356.5, -8, -63.75) | S13 pads (-X / +Y edges) | ≤ 18 |
| A4 | (385.8, -17, -63.75) | S13 pads (+X / -Y edges) | ≤ 15 |
| A5 | (303, -16.5, -63.75) | EN3 6p solder cups | ≈ 18 |
| A6 | (301.5, 29.8, -46), on column 300p | Pi GPIO underside joint | ≈ 6 |
| A7 | (315, -35.25, -18), on the -Y wall | LED leads | ≈ 7 |
| A8 | post (316, 4), slot at Z -49.7 | D36 VOUT / GND pins; 5 V lead mid-span / C470 junction | ≈ 10 (plan) |
| Capacitor straps | front saddle of each cradle | that capacitor's leads and wires | 3–6 |

## 5. Regulator orientation (resolved against the Pololu drawing)

Source: `reference/vendor/pololu_d36v50f5/d36v50fx-step-down-voltage-regulator-dimensions.pdf`.

- **The drawing:**
  - The board is 25.4 × 25.4 with three Ø2.18 holes, 2.2 from the edges.
  - All 12 pins (Ø1.02, 2 × 6 at 2.54 pitch) sit along **one edge: the edge between the two holes 21.1 apart**, in rows 1.27 and 3.81 from that edge. The third hole is on the opposite edge.
  - In top view the pin columns are PG, EN, VRP, VIN, GND, VOUT, with VOUT at the end next to a hole (end pin 6.35 from the side edge).
- **The library block has no pin features.** In its local frame:
  - holes at (2.159, 2.159), (23.241, 2.159) and (23.241, 23.241);
  - **the pin edge is local y = 0**;
  - pin columns at x = 6.35 (PG), 8.89 (EN), 11.43 (VRP), 13.97 (VIN), 16.51 (GND) and 19.05 (VOUT).
- **Pose:** unchanged, Rz180 at (343.4, 1.4, -63). This was checked, not assumed.
  - The pin edge is world **Y = +1.4, facing +Y**, toward the capacitor row (Y 7..17), anchor A8 and the Pi GPIO lead path.
  - World pin columns: VOUT X ≈ 324.4, GND 326.9, VIN 329.4, VRP 332.0, EN 334.5, PG 337.1. Pin rows at Y ≈ 0.1 and -2.4.
- **Standoffs:**
  - The three tub standoffs already sit on the real holes: f46 (320.159, -0.759) and f48 (341.241, -0.759) on the pin edge, f45 (320.159, -21.841) at the lone hole. No move was needed.
  - The previous doc text (VIN toward +X, VOUT toward −X) was wrong, and anchor A9 was serving a corner with no pins. A3 has moved to the pin edge and A9 is deleted.
- **Clearances:** pin edge to C470/C1000A cans 5.6 (Y), to A3 0.1 (A3 is below the PCB plane, Z ≤ -61.5). The board top is open for soldering from above.

## 6. Verification results

**Module interference (`sensor_module.step+`, 86 components, 3,655 pairs, complete), re-run after this round's fixes: 34 overlaps, all expected.**

| Pair | Overlap | Why it is expected |
|---|---|---|
| Pi 5 ↔ AI HAT+ (header pins) | 96.6 mm³ | header engagement |
| GS camera ↔ lens | 69.1 mm³ | M12 thread engagement |
| T-nut ↔ M5 BHCS (×3) | 23.1 mm³ each | thread engagement |
| Screws ↔ heat-set inserts (24 pairs) | 5.5–10.8 mm³ | thread engagement |
| **gasket_lid ↔ shell_lower** | 151.6 mm³ | **free-state cord, 0.4 proud of the lid groove (25 % squeeze)** |
| **gasket_rear ↔ rear_panel** | 364.0 mm³ | **1.35 sheet compressed to 1.0 (26 %)** |
| **gasket_nose ↔ shell_lower** | 39.8 mm³ | **0.4 proud of the nose groove (25 %)** |
| **gasket_door ↔ shell_lower** | 53.0 mm³ | **0.4 proud of the door groove (25 %)** |

- **The lid still closes in CAD.**
  - The chassis and tub stay in face contact at Z -12, and the rear panel stays seated on the lid and tub.
  - The gasket overlaps are free-state cord against the mating face, i.e. the squeeze the screws apply.
  - No metal-to-plastic or board overlap was introduced.
- **Contacts:** 103 touching pairs, e.g. board-on-standoff and panel-on-face.
- **Clearances below 0.6 mm**, all known:
  - Pi to tub pillars and inserts: 0.03 (modelled seat gap);
  - Pi to Active Cooler: 0.014 (library pair);
  - capacitors in their cradles: 0.10;
  - door to nose face: 0.2 (parting gap);
  - nose screws and rear-panel screws to gaskets: 0.2;
  - **GS camera to the X 390 M5 head: 0.57 (was 0.16; ≥ 0.5 required).**
- **Capacitor lead tips to the next can:** C470 → C1000A 3.0, C1000A → C1000B 2.0 (was touching).
- **EN3 6p to the −Y exhaust hood:** clear. The first baffle pass overlapped the connector body (75.7 mm³), and the hood was shortened to Z ≥ -41.2.

**Rifle fit** (scratch assembly with handguard, barrel, upper, lower and the module; not saved in the project):

| Check | Result |
|---|---|
| Module vs rifle | **0 interference.** The lid sits flush on the M-LOK flat (contact). Barrel 5.95, upper 165.9, lower 169.2 mm. Re-run this round with the new tub (baffles), door and chassis: still 0. Re-run again after the lid ribs (handguard vs chassis): 0 interference, only the Z -5 seat contact. The raised X 390 M5 tip (Z +1.4) is 1.0 from the handguard and 5.05 from the barrel. |
| FOV frustum (`lens_fov_cone_wide`, 90° H × 72° V, apex at the lens front X 445) | Overlaps only the **window glass** (181.8 mm³, expected) and the **barrel/flash hider** (227.6 mm³ near the top edge). Clear of the nose (6.4), lens body (1.5), tub (11.5), lid (26.5) and handguard (37.5). |
| FOV occlusion, ray cast at X 445, Z -44, pitch 0 | 2.8 mm pinhole **0.00 %**. 2.8 mm + 3° distortion margin **0.32 % of the image** (top 4 % of rows, centre clear). 12 mm **0.00 %**. |
| LED sight line, Ø3 from the LED (274.9, -35, -12) to the eye (-250, 0, 80) | Upper **1.27**, handguard/rail **2.11**, barrel 4.12, rear panel 2.75, lid 8.36. **PASS (≥ 1 mm).** The only overlap is the cylinder start inside the LED lens (0.14 mm³, by construction). |
| EN3 3p plug zone, Ø36 × 75 along +Y from the shell face | 0 interference with the rifle and module. |
| EN3 6p plug zone, Ø36 × 75 behind the face | 0 interference; 0.5 to the connector, 2.75 to the rear panel guards. |

- **FOV and LED checks were not re-run.**
  - The camera, lens, window, nose bezel and LED did not move.
  - The changes near them only enlarge clearances: the nose gasket bore grew from r16.9 to r17.15 and sits behind the bezel.
  - The numbers above stand.

**Portability:** 32 unique component source paths, 0 absolute, 0 missing (`../library/...` and siblings). The file name `sensor_module.step+` and the gun-frame placement (identity transform, gun frame) are unchanged.

**Geometry health:**
- All printed parts are closed manifold solids.
- **Tub, with the wordmark active:** watertight, 1 solid, 1 shell, 744 faces, 0 free edges, 0 non-manifold edges, 0 sliver faces, B-rep valid, volume 119,196.4 mm³.
  - The OCCT self-intersection check cannot run on the text-glyph faces (BOPAlgo_AlertIntersectionFailed). This is a checker limit, not a defect.
  - The body is shown sound by other means: the STEP export re-validates as 1 valid solid, and the STL export (16,016 triangles) has 0 unpaired and 0 non-manifold edges, with mesh volume 119,134 mm³ (0.05 % below the B-rep, i.e. tessellation).
  - With the wordmark suppressed the self-intersection check runs and passes (0 interferences), so the rest of the tub is verified directly.
- **Chassis (with the ribs):** watertight, 1 solid, 94 faces, B-rep valid, and the **self-intersection check runs and passes** (0). Volume 97,954.2 mm³ (was 87,228.2).
- **Sliver fix:** the 2 slivers were 0.001 mm² faces where the EN3 3p recess block (f65) bottom met the R4 floor fillet. Its bottom was raised 0.5 (f65 Z -66.5..-38).
- **Floating-shell fix:** the first baffle pass left the +Y/−Y rear hood end-walls sealing the rear-boss insert bores (2 enclosed voids). The walls were shortened to Z ≥ -59.4 and the bores re-cut (f165).
- **Wordmark (`f99`, TRUESHOT, 0.4 deep, 6 tall, on the −Y tub side): active**, per interfaces.md §6 and matching the pod.
  - Wall thickness: the side wall is 3.0, leaving 2.6 behind the engraving.
  - The 0.51 minimum the checker reports in this region is the land between adjacent letter grooves, not a thin wall.

**DFM / wall thickness (FDM, ASA, 0.4 nozzle):**

| Part | Orientation | Support (est.) | Thinnest walls and notes |
|---|---|---|---|
| shell_lower | floor on bed | ≈ 14 cm³ est. (2.3 %): door-recess ceiling, EN3 pocket roof, vent roofs and hood roofs | Re-checked this round: min wall 0.90 (was 0.5): tie-slot roofs at A4 / S13 standoff (0.9) and tie-tunnel edges under the C1000B saddle (0.93). The hood walls are 1.5. The intake hood top was narrowed to 6 to remove a 35 mm bridge (now ≤ 5). The −Y exhaust hood bottom is a 12 mm bridge between its end walls; let the tub's support settings cover it. 0 sealed voids. |
| chassis | underside (Z -12) on bed | ≈ 0 | Sampled 0.7 skins at the groove and pocket floors; X 390 counterbore now 1.4 deep (5.6 of lid left above the seat). The 6 × 6 ribs print upward from the top face with no overhang. |
| rear_panel | upright, brim | 4 cm³ tree support | 0.77 at the NKK guard roots |
| nose | rear face on bed | ≈ 0 | Groove narrowed to r16.9–18.3, leaving 0.9 to the insert bores (was 0.41) |
| lens_access_door | outer face up | 0 | 0.46 = LENS label strokes only |
| camera_mount | plate face on bed (+X up) | 1.2 cm³ | 0.5 skins at the blind M2.5 insert ends (known risk) |
| gaskets | flat | 0 | TPU 85A, modelled at free height; see the gasket table below |

**Gaskets: TPU 85A (Shore A 85; 95A is not acceptable, see "Lid bow check" below). 25 % squeeze, modelled in the free state.**

| Gasket | Groove (w × d) | Cord (w × free h) | Squeeze | Groove fill |
|---|---|---|---|---|
| gasket_lid | 1.6 × 1.2 (chassis) | 1.0 × 1.6 (Y 38..39 band) | 0.4 = 25 % | 83 % |
| gasket_nose | 1.4 × 1.2 (nose, r16.9..18.3) | 0.9 × 1.6 (r17.15..18.05) | 0.4 = 25 % | 86 % |
| gasket_door | 1.6 × 1.2 (door) | 1.0 × 1.6 | 0.4 = 25 % | 83 % |
| gasket_rear | flat face seal | 1.35 sheet | 0.35 = 26 % | — |

- The cords were narrowed when they were made taller, so the compressed section still fits the groove (< 90 % fill). A full-width 1.6-tall cord would overfill a 1.6 × 1.2 groove by 33 %.
- Print them at modelled size. The earlier "+0.3 mm proud" print note is withdrawn.

**Lid bow check (gasket reaction between the M3 screws):**

- **Load:**
  - TPU 85A has E ≈ 13–15 MPa (Gent, from Shore A).
  - At 25 % squeeze, contact stress is ≈ 0.25 × 15 = 3.75 MPa over the 1.0 mm cord, so the line load is **q ≈ 3.8 N/mm**.
  - Over the two 161 mm side runs this is ≈ 1.22 kN (≈ 1.44 kN with the front arc), carried by 6 × M3 (≈ 240 N each, well within an M3 12.9 screw and insert).
  - 95A (E ≈ 44 MPa) would be ≈ 3.3× this. That is why 85A is specified.
- **Criterion:** bow ≤ 0.2 mm between screws, i.e. under half the 0.4 squeeze.
- **Worst span:** +Y X 300→372 (72 mm). −Y is X 295→372 measured from the LED notch end; spans 372→432 are 60 mm.
- **Hand calc** (edge strip as a fixed-fixed beam, δ = qL⁴ / 384EI, printed ASA E = 1600 MPa, effective width 13 mm):
  - No rib, 13 × 7 plate strip: I = 372 mm⁴ → δ ≈ 0.45 mm. **Fails.**
  - With the 6 × 6 rib on the 13 × 7 strip (L-section, centroid Z -6.66): I ≈ 1,570 mm⁴ → **δ ≈ 0.11 mm**.
- **FEA cross-check** (linear static, plate model of the lid, Ø1 load pads along the groove, fixed only at the M3 boss bottoms, M5 bores and rear-panel bores; conservative, since handguard bearing is ignored):

  | Span | No rib | 6 × 6 rib |
  |---|---|---|
  | +Y X 300–372 | 0.32 | **0.14** |
  | X 372–432 | 0.20 | **0.08** |
  | −Y from X 295 | 0.21 | **0.14** |

  - The solver was validated on a cantilever: 0.194 vs hand 0.200 mm.
  - The plate's wider effective width makes the no-rib FEA lower than the hand-calc strip.
- **Tub side:** the 3 × 57 wall is a deep beam: bending ≈ 0.003, shear ≈ 0.03 → ≈ 0.03 mm.
- **Result:** lid plus tub ≤ ≈ 0.17 mm < 0.2 with the ribs. A 4 mm rib was tried and gave ≈ 0.20, so it was rejected. The 6 × 6 rib is kept; no extra screw is needed.

## 7. Envelope and mass

| Item | X | Y | Z |
|---|---|---|---|
| Overall bbox (lever tip and EN3 shell included) | 240.6..455.0 | -44.0..45.0 | -71.5..1.4 |
| Body | 276..442 | ±40 | -69..-5 |
| Lid stiffening ribs | +Y 282..436, −Y 296..436 | 34..40 (each side) | -5..+1 |

- In the overall bbox, Z +1.4 is the X 390 M5 screw tip inside the handguard (the others reach +0.5), and Z -71.5 is the thumbscrew heads under the door.
- The ribs rise 6 mm above the M-LOK seat plane (Z -5) only at |Y| 34..40, outboard of the handguard (±19.05).
- Body ends:
  - nose and window to X 455;
  - rear guards to X 252;
  - LED pod to Y -44 (see BOM proposals).
- **Mass (ESTIMATE): ≈ 0.56 kg.**
  - printed ≈ 205 g (278 g at 100 % infill; the lid ribs add ≈ 11.5 g);
  - electronics ≈ 265 g;
  - hardware ≈ 57 g;
  - wiring, ties and potting ≈ 25 g.
  - Breakdown in the BOM.

## 8. Assembly sequence

1. Fit the M-LOK T-nuts and lid to the handguard: 3 × M5, 3.4 N·m (first-build value; ESTIMATE).
2. Heat-set all inserts.
3. Tub power bay:
   - screw down the D36 and S13;
   - lay the capacitors in their cradles and strap them (2 ties each, through the tunnels);
   - solder the harness;
   - tie each joint at its anchor;
   - pot the joints.
4. Fit the Pi stack:
   - Pi on the pillars, then the cooler and HAT;
   - solder the GPIO 5 V/GND leads on the underside before the Pi is screwed down;
   - tie at A6.
5. Fit the camera mount, camera, lens and IMU. Route the FFC per the plan (over the -Y side of the HAT, down through the HAT cut-out).
6. Fit the rear panel, nose with gasket, and door with gasket.
7. Offer the tub up to the lid. Fit 6 × M3×40 from below.

## 9. Appearance (interfaces.md §6)

The appearance is set in each native part, so the assembly and renders show it.

| Part | Colour | RGB |
|---|---|---|
| chassis, shell_lower, nose, rear_panel | dark grey ASA #2E3033 | (0.180, 0.188, 0.200), roughness 0.65 |
| lens_access_door, camera_mount | TrueShot orange accent | (0.93, 0.42, 0.10), roughness 0.65 |
| gasket_lid, gasket_rear, gasket_nose, gasket_door | black TPU 85A | (0.03, 0.03, 0.03), roughness 0.8 |

- These are appearance-only settings. No engineering material key is stored.
- Mass figures use ASA 1.07 and TPU 1.21 g/cm³ (BOM).

## 10. Contract changes 1–6: accepted

The orchestrator has accepted these and is writing them into `interfaces.md`. This document does not edit it. Kept for traceability:

1. **§3 power line:** change "via USB-C or GPIO 5 V pins" to "via GPIO 5 V pins (§3a)". §3a already forbids USB-C.
2. **§3a.3, 470 µF pocket:**
   - A 470 µF / 16 V can is usually smaller than Ø10 × 20.
   - Allow a 25–35 V part that fills Ø10 × 20, or a sleeve in the pocket.
3. **Servo-rail bulk capacitor:**
   - procurement §10.3 recommends 470–1000 µF at the servo connector, which §3a does not list.
   - Proposal: place it at the hard-wired trigger-set end of the umbilical (closest to the servo), not in the sensor module.
4. **§4 / §5a, LED pod width:** the LED boss on the rear panel reaches Y -44. Extend the §5a "|Y| ≤ 45" allowance from the EN3 inlet to rear-panel features.
5. **§6 wall rule:** accept local sub-2.0 mm features at insert bosses and tie anchors, at ≥ 1.0 mm except the listed 0.5 mm insert-end skins and the label strokes.
6. **§3a.1:** state explicitly that the IMU's STEMMA-QT/JST-SH and the camera FFC are signal joints outside the power-path rule, but must still be tied within 20 mm.

# TrueShot: Trigger Set BOM

Assembly `cad/ar15/trigger_set/trigger_set.step+`. Layout and dimensions: [layout_trigger_set.md](layout_trigger_set.md). System BOM: [BOM.md](BOM.md).

## 1. Printed parts (actuator: PLA+, 0.4 mm nozzle, 0.2 mm layers)

| Part | File (`cad/ar15/trigger_set/`) | Qty | Build Direction (Up) | Infill / Walls | Notes |
|---|---|---:|---|---|---|
| `trigger_mount_L` | `trigger_mount_L.step+` | 1 | `+Y` (ear/mount flat) or `+Z` | 4 walls, 35% gyroid | Trigger guard bridge + MG996R mount |
| `button_plate_R` | `button_plate_R.step+` | 1 | `+Y` (inboard flat down) | 4 walls, 35% gyroid | Right guard clamp + E429 arming button |
| `trigger_cam` | `trigger_cam.step+` | 1 | `+Y` (csk face down) | 4 walls, 100% | Extended-hub trigger cam (12 mm finger) |

## 2. Purchased actuator hardware

| Qty | Item | Ref Model (`cad/ar15/library/`) | Placement |
|---:|---|---|---|
| 1 | TowerPro MG996R servo + cut single-arm horn (9.3 mm) | `actuators/mg996r.step+`, `mg996_arm_1pad_cut.step+` | `trigger_mount_L` at shaft `(-24.0, -46.0)` |
| 1 | E429 7 mm momentary NO pushbutton + M7 hex nut | `electronics/btn_e429.step+` | `button_plate_R` panel at `(-35.0, -20.5, -52.0)` |

## 3. Actuator fasteners

| Qty | Item | Where |
|---:|---|---|
| 1 | `Ø3.15 × 15 mm` (or `1/8" × 5/8"`) stainless dowel pin | AR-15 front trigger guard ears (`X = -4.03, Z = -61.72`), captured by `button_plate_R` |
| 1 | `M3 × 25` ISO 10642 CSK + `M3` hex nut | AR-15 rear trigger guard ears (`X = -50.86, Z = -61.72`), `button_plate_R` -> `trigger_mount_L` |
| 1 | `M3 × 18` ISO 10642 CSK | `trigger_cam` + horn onto MG996R output shaft |
| 3 | `M3 × 12` ISO 10642 CSK | Trigger set: `P1` upper plug + `B1, B2` guard bridge bolts |
| 4 | `M3 × 8` ISO 10642 CSK | MG996R ears into `trigger_mount_L` |
| 1 | `M2 × 8` pan self-tapping | `trigger_cam` horn screw |
| 7 | `M3 × 5.7` brass heat-set inserts | `trigger_mount_L`: `P1`, `B1`, `B2` + 4 × MG996R ears |

## 4. Grip (ASA `#2E3033`)

Prices marked ESTIMATE have no procurement entry. CAD paths are relative to `cad/ar15/`.

| # | Item | MPN / spec | Qty | Unit (USD) | CAD | Material / print orientation | Notes |
|---|---|---|---|---|---|---|---|
| G1 | TrueShot grip | printed | 1 | 3.00 ESTIMATE (≈ 100 g ASA at 4 perimeters, 30 % gyroid) | `trigger_set/grip_trueshot.step+` | ASA `#2E3033`; base down on the plate; support only under the beavertail tip, none in the bores | 20° grip angle; S-curve front strap; palm swell 31.6; 1.5 mm base lip; bordered 0.9/2.0 groove panels 0.5 deep; Ø22 × 75 storage core |
| G2 | Grip base cap, snap-fit | printed | 1 | 0.15 ESTIMATE | `trigger_set/grip_cap.step+` | ASA `#2E3033`; plate down | Rebuilt to the refined base profile; slit snap plug with an R0.6 bead; R3 pry notch in the grip's rear lip |
| G3 | Grip screw, socket head cap screw 1/4-28 UNF × 1", alloy steel, black oxide | ASME B18.3; e.g. McMaster-Carr 91251A series (confirm the PN) | 1 | 0.40 ESTIMATE | `library/fasteners/shcs_1_4-28x1.step+` | — | Takes a 3/16" hex key through the base along the screw axis. Thread engagement in the lower is 13.8 mm. The thread is modelled at the minor diameter, Ø5.5. |
| G4 | Lock washer, 1/4", high-collar split (OD 10.1 × ID 6.5 × 1.6) | ASME B18.21.1 high-collar | 1 | 0.10 ESTIMATE | `library/fasteners/washer_lock_hc_1_4.step+` | — | High-collar type so it fits the Ø11.6 counterbore. A regular 1/4" split washer (OD 11.9) does not fit. |
| G5 | Selector detent spring | stock AR-15 part (reuse) | 1 | 0 (reuse) | — | — | Sits in the Ø3.2 bore at (−68.529, −7.493). Reuse the rifle's existing spring when the A2 grip is swapped out. |

# TrueShot: Battery Pod Layout

This is the layout record for the battery pod in `cad/ar15/battery_pod/`. All coordinates are in the gun frame: +X toward the muzzle, +Y gun-left, +Z up, in mm. The frame follows `layout_rifle.md` §1 and the contract in `interfaces.md` §1, §5 and §6.

## 1. Concept

- **Mounting.** The pod is a sealed, printed (ASA) housing that clamps to the top Picatinny rail of the 13" M-LOK handguard, ahead of the optic zone.
  - The fixed jaw is integral to the body on the +Y side.
  - The moving jaw is on −Y. It is drawn in by an M3×40 cross bolt that passes through rail slot 29. The bolt is turned by an orange knob pressed onto its head, which has a 2.5 mm hex socket.
  - A printed recoil lug sits in **slot 27**, with its front face on the slot's front face.
- **Battery.** Two loose Molicel P45B 21700 cells (2S1P) lie side by side along X, protected by a Tenergy 2S PCM.
  - The cells are captured between a TPU rear pad and a TPU front cushion. The cushion also cradles the PCM.
  - The bolted end cap closes the nose. Its spigot carries a 1.5 mm cord seal.
  - The pack and its EN3 harness come out as one unit through the nose, so there is no internal connector. Service needs only hex keys: a 2.0 mm key for the 2× ISO 7380 M3×12 button-head cap screws, and a 2.5 mm key for the cross bolt.
- **Power out and charging.** Power leaves through an EN3P3F16X female panel receptacle on the +Y side face, rear half. Pins: 1 = BAT+, 2 = BAT−, 3 = mid-cell balance tap.
  - Balance charging uses the same EN3 through the procurement §8 adapter (EN3C3M16X → XT60 + JST-XH-3). There is no USB-C.

## 2. Files

| File | Content |
|---|---|
| `cad/ar15/battery_pod/battery_pod.step+` | Top assembly. Gun frame; every component path is relative (see §3). |
| `cad/ar15/battery_pod/pod_body.step+` | Body with integral fixed jaw, recoil lug, EN3 land, cavity, stop ledges, insert bores and wordmark. |
| `cad/ar15/battery_pod/pod_end_cap.step+` | Nose end cap with seal spigot and 2 screw holes (button heads sit on the flat nose face; no counterbores). |
| `cad/ar15/battery_pod/clamp_jaw.step+` | Moving jaw (−Y). |
| `cad/ar15/battery_pod/clamp_knob.step+` | Thumb knob (orange accent). |
| `cad/ar15/battery_pod/battery_pads.step+` | TPU rear pad and front cushion (2 bodies). |
| `cad/ar15/export/step/battery_pod_{body,end_cap,clamp_jaw,clamp_knob,pads}.step` | Printed parts, STEP. |
| `cad/ar15/export/stl/battery_pod_{body,end_cap,clamp_jaw,clamp_knob,pads}.stl` | Printed parts, STL. |
| `cad/ar15/export/step/battery_pod.step` | Whole assembly, flat STEP (36 solids). |
| `media/renders/ar15/battery_pod_{iso,side,front,rear,top}.png` | Renders. |
| `cad/ar15/library/fasteners/{shcs_m3x40,bhcs_m3x12_iso7380,washer_m3_din125,heatset_insert_m3x5}.step+` | New library fasteners made for this pod (`shcs_m3x10` was also made, but is no longer used). No existing refs were changed. |

## 3. Component poses (`battery_pod.step+`)

The transform is world = R·p + t. Library frames are taken from `refs_power.md`, and fasteners have their tip at the origin, axis +Z.

| Component | Source (relative) | R (part axes → gun) | t |
|---|---|---|---|
| pod_body, pod_end_cap, clamp_jaw, clamp_knob, battery_pads | `*.step+` (same folder) | identity | 0 |
| cell_B (+Y) | `../library/electronics/molicel_p45b_21700.step+` | Ry(+90): Z→+X | (342.4, 10.9, 60.415) |
| cell_A (−Y) | same | Ry(−90): Z→−X | (412.55, −10.9, 60.415) |
| pcm_2s | `../library/electronics/tenergy_pcm_2s_32175.step+` | X→+Y, Y→+Z, Z→+X | (413.2, −17, 52.415) |
| en3_panel_3p | `../library/electronics/en3_panel_rear_3p.step+` | X→+Z, Y→+X (D-flat forward), Z→+Y | (329.0, 24.875, 55.5) |
| cross_bolt_m3x40 | `../library/fasteners/shcs_m3x40.step+` | Z→−Y | (386.79, 15.0, 45.49) |
| cross_bolt_washer | `../library/fasteners/washer_m3_din125.step+` | Z→−Y | (386.79, −24.5, 45.49) |
| insert_cross_bolt | `../library/fasteners/heatset_insert_m3x5.step+` | Z→+Y | (386.79, 10.4, 45.49) |
| insert_cap_L / _R | same | Z→+X | (417.0, ±17.5, 45.3) |
| cap_screw_L / _R | `../library/fasteners/bhcs_m3x12_iso7380.step+` | Z→+X | (416.35, ±17.5, 45.3) |

The portability check (zipfile/json one-liner from the brief) reports 16/16 components with relative paths, all resolving.

## 4. Key geometry

| Item | Value |
|---|---|
| Body | X 315–422; end cap X 422–428.35 (spigot back to 417.9); button heads to X 430.0; \|Y\| ≤ 24.3; Z 41.2–73.39 |
| Assembly bbox | X 315–430, Y −29.5 (knob face) … +35.4 (EN3 shell), Z 38.4 (knob) … 73.39 |
| Section | 48.6 × 32.2. R6 top blends, R2 skirt edges, R1.5 rear and nose perimeter, 0.6 parting-line chamfer at X 422 on body and cap |
| Cell cavity | Y ±21.875 × Z 49.44–71.39, corners R3.6 top / R1 bottom; X 317.4–422 (open at the nose) |
| Walls | Top 2.0, sides 2.425, rear 2.4; floor over the rail ≥ 2.6 |
| Rail interface | 45° dovetail flanks, 0.15 normal clearance. Body seats on the rail top flat Z 46.84. −Y skirt is 0.8 outboard of the rail vertex. |
| Recoil lug | Slot 27 (slot centre X 366.77). Lug X 364.34–369.40, Y ±7.5, bottom Z 44.34. 45° rear flank for printing. |
| Cross bolt | M3×40 ISO 4762 at X 386.79, Z 45.49, through rail **slot 29** (centre X 386.79). Ø3.4 channel through the body. Thread engages a M3×5 heat-set insert in the fixed jaw: insert Y 10.4–15.4, 4.6 mm engagement (tip at Y 15.0). |
| Moving jaw | X 367.2–406.4, outer face Y −24.5 (0.2 proud of the body side). Ø3.4 bore; washer under the bolt head. The body's jaw notch is X 367.0–406.6 at the roof; its front end face is a 45° slope (X 406.6 at Z 46.84 → X 412.5 at the bottom face), so it prints without support. |
| Knob | Ø14 × 4.3, 10 grip flutes. Head pocket Ø5.5 × 2.9 (press fit on the SHCS head); 1.5 floor; Ø3 hex-key access through the floor to the 2.5 socket. Y −25.2 … −29.5. |
| EN3 | Panel land Ø25 at Y 24.875, wall 3.0 at the land (Switchcraft nominal panel). Cutout Ø15.49 with D-flat; flange recess inside. Axis at X 329, Z 55.5. |
| End cap screws | 2× ISO 7380 M3×12 button head at (±17.5, Z 45.3), seated on the flat nose face X 428.35; heads are proud to X 430.0. Ø3.4 clearance holes leave 2.4 to the cap's bottom face, with no counterbore. Inserts at X 417–422 give full 5 mm engagement; the tip is at X 416.35 (bore bottom 415.9). |
| Seal | Radial 1.5 mm cord in a 2.0 × 1.15 groove on the cap spigot (X 419–421). Spigot is 0.15 per side smaller than the cavity. |
| Wordmark | "TRUESHOT", 7 mm bold, debossed 0.4, on the +Y face around X 381, Z 56 |
| Harness | PCM (front bay) to EN3 (rear): 18 AWG ×2 plus 24 AWG balance lead, run in the top-centre valley between the cells (≈ 5 mm deep). Exits at the rear stop ledge through the harness notch (7 × 8 × 3). |

## 5. Verified clearances

Each check uses `check_interference`, exact mode.

Within the pod assembly (16 components, 120 pairs):
- The only overlaps are the expected ones: heat-set knurls in their Ø4.0 bores (×3) and screw threads in the inserts (×3).
- All other pairs are clear or touching.
- One real defect was found and fixed: the bolt grazed the body roof inside the moving-jaw notch by 0.08 mm. The Ø3.4 channel f20 now runs through the notch.
- Re-checked after the rev-B fixes (45° notch end, knob trim, button-head cap screws): same 6 expected overlaps, nothing else.

Against the handguard, upper and barrel (scratch assemblies, since discarded). The rev-C rows were re-measured on the handguard plus the individual pod parts, and on the handguard plus the nested `battery_pod.step+`, which shows no interference; its only contact is the seating face.

| Pair | Result |
|---|---|
| any pod part ↔ handguard, upper or barrel | **no interference** |
| pod_body ↔ handguard | contact on the rail top flat (seated) |
| clamp_jaw ↔ handguard (flank, jaw open/as modelled) | **0.150** (target 0.1–0.2) |
| cross bolt ↔ handguard (slot floor) | **0.150** (rev C; was 0.08) |
| cross-bolt insert ↔ handguard (rail lower flank in slot 29) | **0.300** (rev C; was −0.064 mm³ overlap) |
| pod_end_cap ↔ handguard | 0.30 |
| clamp_jaw ↔ pod_body (jaw travel gap) | 0.20 |
| Ø36 × 75 EN3 clear zone ↔ handguard / barrel / pod body | 12.3 / 23.4 / 0.025 (clear; the zone starts at the panel face) |
| EN3 receptacle to handguard | 5.18 |

Lug and envelope:
- **Lug:** front face X 369.40 equals the slot 27 front face (contact, return-to-zero face). Rear gap 0.20, floor gap 0.50.
- **Envelope:** body X 315–430 ✓ (screw heads end at 430.0). Body \|Y\| 24.3 ≤ 30 ✓, knob face at Y −29.5 (0.5 margin). Z max 73.39 ≤ 74.8 ✓ (1.41 margin). The EN3 shell (Y 35.4) and plug are exempt per `interfaces.md` §5.

## 6. Return to zero

The cross bolt clamps the moving jaw towards the fixed jaw, so both 45° flanks wedge the body down onto the rail top flat. Install procedure:
1. Seat the lug in slot 27.
2. Push the pod forward until the lug's front face bears on the slot's front face.
3. Tighten the knob (finger tight plus ¼ turn with a 2.5 key, ≈ 0.6 N·m).

Recoil drives the pod's inertia forward, onto that same face, so the pod always returns to the same X. The jaws locate Y and Z.

## 7. Print orientation (ASA, 0.2 mm layers, 4 perimeters)

| Part | Orientation | Notes |
|---|---|---|
| pod_body | Rear face (X 315) on the bed, nose up | The cavity, dovetail, rail channel, wordmark and EN3 land are all vertical walls. Stop ledges and lug are 45°. Horizontal holes (cross bolt Ø3.4/Ø4) bridge. Harness notch is an 8 mm bridge. The moving-jaw notch's front end face is 45°. There are no supports. |
| pod_end_cap | Nose (X 428.35) on the bed, spigot up | The nose face is flat, with plain screw holes. The groove's rear land overhangs 1.15 mm horizontally (short ledge, prints unsupported). |
| clamp_jaw | Outer face (Y −24.5) down | Dovetail flank at 45°. |
| clamp_knob | Inner face (Y −25.2) down | Pocket opens downward. The Ø5.5 roof bridges. |
| battery_pads | Flat, TPU 95A | — |

## 8. Risks and open items

Rev C (top-assembly clash, 0.064 mm³):
- **Cause:** the `insert_cross_bolt ↔ ar15_handguard_13in_mlok` pair. The heat-set insert knurl (OD 4.6, starting at Y 9.9) clipped the rail's lower flank inside slot 29, where the rail reaches Y 10.1 at the slot floor, Z 43.84.
  - It was missed in rev A because the scratch fit-check only placed the bolt, not the insert.
- **Fix:** the insert moves to Y 10.4–15.4, giving 0.30 to the rail. The whole cross-bolt axis rises 0.07 to Z 45.49: bolt, washer, body channel f20, insert bore f21, jaw hole and knob. That gives 0.15 to the slot floor.
- **Appearance per `interfaces.md` §6:**
  - body, end cap and jaw: dark grey ASA #2E3033
  - knob: TrueShot orange (0.93, 0.42, 0.10)
  - TPU pads: black

Rev B (coordinator review) closed these:
- **Notch overhang:** fixed with the 45° end face (body feature f33/f34).
- **Knob margin:** the knob is trimmed to Y −29.5.
- **End-cap counterbore wall:** fixed. M3×10 ISO 4762 in Ø6 counterbores was replaced by ISO 7380 M3×12 button heads on the flat nose face, and the cap was shortened by 1.65 so the heads end at X 430. With any M3 socket head, a counterbore on the Z 45.3 axis leaves ≤ 1.15 to the bottom face, so removing the pocket was the only way to reach ≥ 2.0. The head's edge reaches Z 42.45, 0.25 into the R1.5 nose-edge blend, so ≈ 97 % of the bearing face sits on flat material.

Remaining:
1. **Cross-bolt insert wall, left as is.** The insert knurl (OD 4.6, Ø4.0 bore) runs along Y 9.9–14.9 with its top at Z 47.72. That is 1.72 below the cavity floor (Z 49.44); the bore itself is 1.98.
   - A boss would need +0.28 to reach 2.0. But cell B's skin passes directly above the insert at Z 49.69 (Y 9.9), 49.75 (Y 12.4) and 50.41 (Y 14.9).
   - Keeping the 0.2 clearance allows a boss of only 0.05–0.10 over the first half of the insert, so the boss was not added.
   - The wall is local, in compression under clamp load, and is pre-melted brass-in-ASA. Check it on the first print.
   - After rev C (axis Z 45.49, insert Y 10.4–15.4), the knurl top is at Z 47.79, which is 1.65 to the floor. The same argument holds.
2. **Cross-bolt margin to the slot floor is 0.15** (rev C). A rail whose slot floor sits more than 0.15 above the reference model would foul the bolt. Inspect the actual handguard.
3. **EN3 3-pin MPN and thread.** The 3-pin MPN is derived from the ordering code (procurement §15 #1). The receptacle thread is modelled Ø15.3 against a Ø15.49 cutout. Measure the real part before final cutout sizing.
4. **Edge breaks.** The rear and nose perimeter is R1.5, accepted by the coordinator. Larger breaks failed in the kernel against the R6/R2 blends.
5. **Cell retention.** Retention relies on TPU pad preload (installed 1.0 from a free 1.5). Verify compression on assembly; if the cells rattle, make the rear pad 2.0.
6. **Wordmark.** It is 0.4 deep on a vertical wall. The glyph stroke is ≈ 1 mm; check legibility.
7. **Exposed button heads** on the nose (2 × Ø5.7, 1.65 proud). This departs from "counterbored flush" in `interfaces.md` §6, in exchange for the 2.0 wall rule. No contract change was made.

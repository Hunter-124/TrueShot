# TrueShot: Trigger Set Layout

Assembly `cad/ar15/trigger_set/trigger_set.step+`: lower receiver, mil-spec trigger, actuator, arming button and the TrueShot grip. Coordinates are in the gun frame ([layout_rifle.md](layout_rifle.md) §1), in mm.
## 1. Trigger Actuator Subassembly (`cad/ar15/trigger_set/trigger_set.step+`)

Reuses TBOT actuator hardware (`mg996r`, `mg996_arm_1pad_cut`, `btn_e429`, M3 inserts & ISO 10642 screws). Right-handed layout: servo on gun-left (`+Y`), arming button on gun-right (`-Y`).

### 1.1 Trigger Guard Pinning & Structural Mounting
- **Guard Replacement Bridge (`trigger_mount_L`):**
  - Width `Y = -5.45 .. +5.45` (`10.90 mm`, `0.11 mm` slip clearance per side in `11.125 mm` ear gap), lower beam `Z = -66.0 .. -59.0` (flush with ear tips, `7.5 mm` clear below trigger tip `Z = -51.5`), solid cheek bridge `X = -45.5 .. -9.5` linking bridge to left servo slab (`Y = +12.5 .. +21.5`).
  - **Front Ear Pin:** `Ø3.25 mm` bore at `(X = -4.026, Z = -61.722)`. Pinned by a **`Ø3.15 × 15 mm` stainless dowel pin** inserted from gun-right (`-Y`) through the right ear (`-8.65..-5.56`), bridge (`-5.45..+5.45`), and `1.45 mm` into the blind left ear (`+5.56..+7.01`), positively captured on `-Y` by `button_plate_R`'s inner face (`Y = -8.75`).
  - **Rear Ear Bolt:** `Ø3.25 mm` bore at `(X = -50.864, Z = -61.722)`. Clamped by an **`M3 × 25` ISO 10642 countersunk screw** from `button_plate_R` (`Y = -12.5`) through both ears and bridge into a trapped **M3 hex nut** pocket on `trigger_mount_L` (`Y = +8.8 .. +11.4`).
  - **Front Plug & Bridge Tie Bolts:**
    - Upper front plug (`X = -18.0 .. -5.5`, `Y = -5.45 .. +5.45`, `Z = -59.0 .. -34.6`, `0.56 mm` below receiver underside `Z = -34.04`, ahead of trigger slot `X = -26.75`): takes screw **`P1`** (`M3 × 12` at `(X = -11.5, Z = -40.5)`).
    - Lower bridge tie screws **`B1`** (`(X = -15.5, Z = -62.5)`) and **`B2`** (`(X = -37.5, Z = -62.5)`): `M3 × 12` ISO 10642 from `button_plate_R` into M3 heat-set inserts in `trigger_mount_L`.

### 1.2 Servo (`mg996r`) and Cam (`trigger_cam`) Kinematics
- **MG996R Pose:** Output axis along `-Y` at **`(X = -24.5, Z = -46.0)`**, case body hanging **down** (`-Z`) below the trigger guard, cable exiting upward. It is rotated 90 deg about the output axis from the earlier forward-pointing pose, so the cam and horn are unchanged. Assembly transform `k6 = [0,1,0,-40, 0,0,-1,3.8, -1,0,0,-42.4]`.
  - Case spans `X = -34.35 .. -14.65`, `Z = -77.2 .. -35.7`, seated in the `trigger_mount_L` case pocket (`X = -34.75 .. -14.25`, `Z = -77.6 .. -35.3`). It hangs about `21 mm` below the guard bridge.
  - Ears at `Z = -31.7` and `Z = -81.2` (`X = -29.5, -19.5`): `4 × M3` screws (`k16..k19`) into M3 inserts in the slab's upper tower and lower `R14` lobe.
  - Servo slab outline (`Y = +15.0 .. +25.5`): rear slab `X = -45.5 .. -0.5`, `Z = -65.9 .. -34.5`; upper tower `X = -38.5 .. -10.5` to `Z = -26`; lower lobe `R14` at `(-24.5, -73)` to `Z = -87`. `R5` tower rounds, `R4` root and corner fillets, `R1` outer edge break.
  - Plain `Ø16.4 mm` through-bore clears the `Ø13.6` servo collar (`1.4 mm` radial clearance).
  - **Re-index after this change:** re-calibrate the servo end points and re-seat the horn on the spline so that `REST = -55 deg` (below) holds.
- **`trigger_cam`:**
  - Extended hub spans `Y = +9.6` (horn seat) down to `Y = -4.2 .. +4.2` finger blade (`0.5 mm` clear of `Y = +12.5` mount inner face, centered on `Y = 0` trigger shoe).
  - Blade profile: `R7.5` hub, `R1.5` tip centred `12.5 mm` from the shaft and offset `1.2 mm` toward the upper flank. At `REST` the lower flank sits `0.13 mm` off the trigger face, so there is no preload.
  - Finger centre radius **`12.5 mm`**, nose **`R1.5 mm`** (`14.0 mm` outer reach).
  - Cut single-arm horn (`9.3 mm` from center) sits in `Y = +6.1 .. +9.6` pocket with `M2 × 8` + `M3 × 18` shaft center screw (accessible through `Ø7.5 mm` teardrop access bore in `button_plate_R` at `(-24.5, -46.0)`).
  - **Kinematics (angles from `-X` rearward horizontal, negative = down):**
    - `REST = -55 deg`: nose centre `(-30.65, -56.88)`, lower flank `0.13 mm` off the trigger face, nose `0.6 mm` above bridge top (`Z = -59.0`).
    - `CONTACT ≈ -22 deg`, `BREAK (+7.5 deg trigger) ≈ +2 deg` (`X = -38.0`), `HARD STOP ≈ +10 deg`. Peak torque at `40 N`: `0.48 N·m` (`~2.0×` margin at `7.0 V`).

### 1.3 Right Clamp Plate & Arming Button (`button_plate_R`)
- Spans `Y = -12.5 .. -8.75` over ears (`Y = -12.5 .. -5.55` recessed cheek over bridge, `0.1 mm` clearance to `-Y` ears & `1.0 mm` clearance to `-Y` receiver flank `Y = -11.51`).
- Houses **`btn_e429`** (`Ø7.4 mm` bore, `R8.3` collar, `R6` root web) at cap tip **`(X = -35.0, Y = -20.5, Z = -52.0)`**, axis pointing forward and `10 deg` down (`u = (+0.9848, 0, -0.1736)`), directly under the shooter's right index finger from the grip.
- Front ear gap filled: a conformal patch wraps the receiver's front trigger-guard ear with `0.2 mm` clearance, plus a `Ø2.6` pin spigot. Outer face edges `R1`, button-hole rim `R0.6`.
- Outer plate runs `X = -55.0 .. -1.5`. Its rear edge clears the grip front strap (`X ≤ -60.28`) by `≥ 2.39 mm`.

## 2. Grip (`grip_trueshot`, `grip_cap`)

The parts are `cad/ar15/trigger_set/grip_trueshot.step+` and `cad/ar15/trigger_set/grip_cap.step+`. Both are authored in the gun frame, so they go in the assembly at the identity pose. The fasteners are `cad/ar15/library/fasteners/shcs_1_4-28x1.step+` and `washer_lock_hc_1_4.step+`, authored at the origin with the head seat at z = 0 and the shank along +Z. Renders are `media/renders/ar15/grip_{iso,side,rear,front34_on_lower}.png`.

### 2.1 Interface measured on `cad/ar15/rifle/ar15_lower.step+`

| Datum | Value |
|---|---|
| Lug face (plane, normal (−0.5, 0, −0.866), i.e. 30°) | from (−90.907, −41.223) to (−63.496, −57.048) in XZ; 31.65 long; Y ±4.7625 |
| Lug rear face / bottom face | X = −90.907 (Z −33.17…−41.22) / Z = −57.048 (X −63.7…−50.5) |
| Trigger-guard ear rear faces | X = −59.157 at \|Y\| 4.76…8.88 |
| Grip-screw bore (1/4-28 tap drill Ø5.537) | axis (0.5, 0, 0.866) through (−67.905, 0, −41.080); meets the lug face at **H = (−73.717, 0, −51.147)**; about 21.7 deep |
| Selector detent hole Ø3.962 | vertical at X −68.529, Y −7.493; opens at Z −33.426 |
| Receiver flank bottom / sides | Z = −33.426 at \|Y\| 4.76…11.5 / Y = ±11.506 |
| Tang cove | R19.05 about (−114.5, −38.2) in XZ; meets Z −33.43 at X ≈ −95.9 |

### 2.2 Construction

- **Grip frame.** The local origin is H. The local z axis runs up the grip axis and the local x axis points forward. Gun frame = R_y(+20°) · local + H, so the grip angle is **20°**.
- **Form.**
  - A G1 loft through 13 sections (local z +24 to −100). Every section uses the same four-tangent-arc topology, with a narrower front arc and a fuller rear arc, so the cross-section is egg-shaped.
  - The uniform topology removes the stadium-to-4-arc twist in the old loft. `check_symmetry` about Y = 0 now deviates by only 0.2 % (195 mm³). That is the one-sided selector detent bore, as the interface requires.
  - **Front strap.** A gentle convex S with a slight hollow for the trigger-finger knuckle about 13 mm below the lug (world Z −64, X −62.0). A middle-finger swell sits about 25–35 mm below the lug (Z −76…−88). The strap then runs straight to the base.
  - **Back strap.** One continuous curve from the base up into the beavertail.
  - **Palm swell.** 31.6 wide at local z −48. It narrows to 28.6 at the base and 23–25 at the top.
  - **Base lip.** A distinct 1.5 mm proud ring (31.6 wide), 3.5 tall, with R0.6 top and root rounds.
- **Receiver trim.**
  - The top-front corner is an **R8** arc, centred at (−67.4, −42), tangent to the Z −34 flank line and to the vertical trim line at **X = −59.4**, which is still behind the ear rear faces at −59.157.
  - The trim sketch carries tangent, horizontal and vertical relations.
  - Grip X max is **−60.28**, so the loft front never reaches the trim line.
  - Lug slot ±4.85 wide, which gives 0.09 per side on the ±4.76 lug. The slot floor sits 0.05 off the lug face.
  - The slot-mouth edges are rounded R0.625. The kernel maximum was below the R0.8 requested.
  - R1 rounds run along the trimmed top, cove and front edges.
- **Grip screw.** All positions are measured along the axis, as s mm below the lug face.
  - Ø6.6 clearance from s = 0 to 10.
  - Ø11.6 counterbore from s = 10 to 32, which breaks into the storage core.
  - The head seats at s = 11.6, world point (−79.517, 0, −61.193). The screw is 1/4-28 × 1" with 13.8 mm of thread engagement in the lower.
  - A 3/16" hex key reaches the screw in a straight line through the base.
- **Detent spring bore.** Ø3.2 at (−68.529, −7.493), from Z −46.1 to −33.1. This is unchanged.
- **Storage core.** Ø22 × 75 with a 45° conical roof. Snap groove: R0.8 at local z −90.
- **Base cap (`grip_cap.step+`, rebuilt).**
  - The plate is the new base section inset 2.95: four arcs with front R5.75, sides R44.46 and rear R10.65, with driving radius dimensions in the sketch.
  - The plate is 2.85 thick and flush with the base, with a 0.15 gap all round in a 3.0 recess.
  - Slit snap plug OD 21.6 / ID 18.4, 10 long, with 4 slits. An R0.6 bead engages the core groove.
- **Pry notch.** A half-round R3 through the rear lip, local z −100…−98, 5.7 wide. Its crown is 1 mm below the recess ceiling and 1.5 mm below the lip top. It exposes the cap's rear edge for a fingernail or a flat blade, and no longer creates knife-edge slivers.
- **Texture.**
  - Fine horizontal grooves 0.9 wide at 2.0 pitch, 0.5 deep, 22 ribs, local z −38…−81.
  - They sit in two bordered side panels. Each panel has a smooth margin of at least 2 mm to every silhouette edge: the front border is 3 mm behind the max-width line, and the lip and top are plain.
  - A plain 6 mm back-strap spine runs between the panels.
- **Colour.** Both the grip and the cap are ASA `#2E3033`, appearance (0.18, 0.188, 0.20), roughness 0.6.

### 2.3 Checks (lower, grip, cap, stock, upper, screw, washer)

| Check | Result |
|---|---|
| `check_interference` | **No interference** across 21 pairs. Tightest gaps: lower ↔ grip 0.038 (lug face); lower ↔ screw 0.018 (screw modelled at the thread minor diameter); grip ↔ cap 0.15; grip ↔ screw 0.55; grip ↔ stock 10.1; grip ↔ upper 16.5. |
| X ≤ −56.5 | Grip X max is **−60.28** |
| `check_geometry_health` | 1 closed manifold solid, valid B-rep, no self-intersection, no tiny or sliver faces |
| Volume | Grip 94,993 mm³; cap 3,205 mm³ |
| `wall_thickness` (T = 2.4) | Body walls ≥ 2.4. The flagged regions are listed below. |

Flagged regions in the wall-thickness check:

- The texture lands read 1.1. That is the land between grooves, not a wall.
- At the top lip, the bore mouth and slot-mouth round between the detent bore and the lug slot read 0.40. This is set by the interface: the bore sits at Y −7.49 next to the ±4.85 slot, and a stock A2 grip has the same cheek.
- The slot-mouth edges are 0.84 wedge edges after the R0.625 round.
- The pry-notch edges are 0.73 wedge edges.

### 2.4 Notes and open issues

- The beavertail rises to Z −20.2 behind X ≈ −96, into the tang cove (0.55 clear of the lower).
- Print orientation: base down on the build plate. The core, counterbore and detent bore are near vertical and need no support. Support goes only under the beavertail tip. The cap prints plate down.
- The loft section sketches are fixed by coordinates plus coincident and tangent relations, but they have no driving dimensions. The trim sketch has geometric relations, and the cap sketch has driving radii. The texture comb sketch is undimensioned.

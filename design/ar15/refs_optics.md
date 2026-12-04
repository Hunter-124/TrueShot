# TrueShot: reference models for the optics and IMU

Scope: the camera, lens, 37 mm window/filter ring and IMU reference models in `cad/ar15/library/electronics/`.

Units are mm and degrees. Every frame below is the part's **native** frame. The sensor-module assembly places each part relative to the gun frame (brief §2).

Status markers used below:
- **VERIFIED**: read from an official drawing, datasheet or STEP.
- **DERIVED**: computed from verified values.
- **ESTIMATE**: no official source; a plausible value was modelled.

---

## 1. Raspberry Pi Global Shutter Camera (IMX296, CS mount)

- **File:** `C:\Users\Yakub\Desktop\TrueShot\cad\library\electronics\rpi_gs_camera.step+` (9 bodies, built from the drawings).
- **Sources:**
  - `reference/vendor/rpi_gs_camera/gs-camera-mechanical-drawing.pdf`
  - The GS camera product brief, in the same folder.
  - `reference/vendor/rpi_gs_camera/hq-camera-lensmount-drawing.pdf`, the HQ camera lens-mount drawing, which uses the same mount stack. Downloaded from https://datasheets.raspberrypi.com/hq-camera/hq-camera-lensmount-drawing.pdf.

### Native frame

- **Origin:** on the optical axis, at the PCB **front** (lens-side) face.
- **Axes:**
  - +Z points along the optical axis toward the scene.
  - -Y points toward the FFC connector and ribbon exit, which is also where the tripod block sits.
  - +Y points toward the back-focus clamp ears and lock screw.
  - X completes a right-handed frame.

### Key dimensions

| Feature | Value | Source |
|---|---|---|
| PCB | 38 × 38 × 1.4, at Z -1.4..0 | VERIFIED (drawing) |
| Mounting holes | 4 × Ø2.5 at (±15, ±15), a 30 × 30 square | VERIFIED |
| Housing | OD Ø34.5 (r 17.25), from Z 0 to 10.35 | VERIFIED (10.35 face-to-PCB) |
| Back-focus ring (CS seat) | Ø36 knurled flange, 1.2 thick, at Z 10.35..11.55 | VERIFIED |
| Lens thread bore | 1"-32 UN, modelled at the minor diameter Ø24.54, from Z 6 to 11.55 | VERIFIED thread; the minor diameter is DERIVED from UN 1"-32 |
| Bore below the thread | Ø22.4 | VERIFIED |
| Back-focus range | 12.5–22.4 (brief); ring travel ≈ 4.9 | VERIFIED (brief) |
| Back-focus lock screw | On the +Y clamp ears (10.16 wide, 0.8 slit), at Z 5.33..10.35 | VERIFIED (drawing, exploded view) |
| Tripod block | 13.97 wide; reaches Y -30.1 (11.4 below the board edge); 1/4"-20 hole on the -Y face at (0, -30.1, 4.33), axis +Y, modelled at minor Ø4.98 and 6 deep | VERIFIED outline; ESTIMATE hole depth |
| Rear cover | 39.5 × 39.5; crowned, 6.49 thick at the centre and ≈3.0 at the edges; R4.75 corner lobes with Ø5.99 holes; 2 × Ø2.5 screws at (±12.19, 0); at Z -1.4..-7.89 | VERIFIED |
| Sensor package | 8.5 × 8.5 × 1.0, at Z 0..1 | VERIFIED footprint; ESTIMATE height |
| IR-cut filter | Ø22.3 × 1.1, at Z 2.5..3.6 | ESTIMATE |
| FFC connector (15-pin, 1 mm) | X ±10.2, Y -19..-13.5, Z -3.9..-1.4; on the PCB back with its opening facing -Y | ESTIMATE |

- **Bounding box:** X ±19.75, Y -30.1..21.6, Z -7.89..11.55.
- **Totals:** 38 × 38 × 19.8 form factor without the tripod block; 34 g (product brief).

### Mounting interfaces

- **PCB mounting:** 4 × M2.5 on the 30 × 30 square. Boss tops are at Z = 0. The heads must clear the Ø36 ring by about 0.96 radially, so use low-profile heads.
- **Rear cover:** 2 × Ø2.5 screws at (±12.19, 0).
- **Tripod block:** 1/4"-20. It is removable and can be dropped from the design.
- **Lens:** CS mount, which is 1"-32 UN. The lens flange seats on the back-focus ring at **Z = +11.55** (nominal: ring screwed fully home, as in the RPi CS-lens procedure).

### Keep-outs

- **Ribbon:** the FFC leaves the bottom edge (-Y), in the board plane, under the tripod block. Keep a ribbon zone of ≥ 10 behind or below the connector. Use a ≥ 3 bend radius for 0.1 mm FFC; this is an ESTIMATE, so do not crease the ribbon.
- **Back-focus lock:** keep an access zone of Ø6 × 8 along +X at (5.08, 19.6, 7.5) if back focus must be adjustable after assembly.
- **Back-focus ring:** to turn it, it needs a Ø36 knurl plus ≥ 3 radial finger or tool clearance, or the ring is locked at assembly.

### Uncertainty

1. **Back focus.**
   - **Problem:** with the ring fully home, the drawing puts the CS seat 11.55 above the PCB front face. A CS lens needs 12.5 from the flange to the image plane, so the image plane would sit 0.95 *below* the PCB front face. That is physically impossible for a sensor mounted on the PCB.
   - **Likely causes:** either the knurled Ø30.75 × 5.8 element in the GS drawing is the C-CS adapter, so the 10.35/1.2 stack is read differently, or the drawing's dimension chain hides a sensor offset.
   - **Consequence:** treat the lens flange Z as **11.55 +2/-1**. Design the lens support and window spacing so the lens can sit 1–2 mm further forward. The ring travel is about 4.9.
2. **Procurement error:** procurement.md §3 calls the 13.97-wide feature the "FPC tab". In both RPi drawings it is the **tripod mount block**. The FFC connector is narrower and sits on the PCB back.
3. **Estimates:** the FFC connector, sensor height and IR filter are estimates, ±0.5 to ±1.

---

## 2. Lens: Chuangwei CW-VM2812-3MP (2.8–12 mm, F1.4, CS)

- **File:** `C:\Users\Yakub\Desktop\TrueShot\cad\library\electronics\lens_cw_vm2812.step+` (7 bodies).
- **Source:** `reference/vendor/lens_cs_2p8-12_cw-vm2812-3mp/CW-VM2812-3MP.pdf` (maker's drawing and spec). Tolerances are Φ ±0.1 and L ±0.15.

### Native frame

- **Origin:** on the optical axis, at the **CS flange shoulder**.
- **Axes:**
  - +Z points toward the scene.
  - The thread extends toward -Z.
  - Both knobs are modelled along **-Y**. That is an arbitrary clocking; see the uncertainty notes.

### Key dimensions

| Feature | Value | Source |
|---|---|---|
| Overall length | 38.9 including the 4 mm thread, so Z -4..34.9 | VERIFIED |
| Thread | 1"-32 UN, modelled at major Ø25.4, Z -4..-0.9, with a Ø24.6 relief to Z 0 | VERIFIED / DERIVED |
| Rear flange | Ø29, Z 0..1.6 | VERIFIED |
| Zoom ring (W/T) | Ø30, Z 1.6..7.8; knob at Z 4.7 | VERIFIED Ø and steps; knob from the photo, ESTIMATE |
| Iris ring (O/C) | Ø31.6, Z 7.8..16.8; no knob | VERIFIED |
| Focus barrel (N/∞) | Ø30, Z 16.8..34.9; knob at Z 24.6 | VERIFIED Ø and steps; knob ESTIMATE |
| Knob tips | ≈ Ø3.5 heads, tips at r ≈ 20.9 (Ø41.8 swept) | ESTIMATE (photo scale) |
| Front bezel | Ø24 bore, 1.5 deep | ESTIMATE |
| Front glass | Ø19.5 × 0.8, at Z 32.6..33.4 | ESTIMATE |
| Mass / MOD | 53 g / 0.2 m | VERIFIED |
| Back focal length | 5–12 | VERIFIED (spec) |

- **Bounding box:** X ±15.8, Y -20.9..15.8, Z -4..34.9.

### In camera coordinates (nominal)

- **Lens flange:** Z = **11.55**. The CS standard flange focal distance is 12.5; see the back-focus note in §1.
- **Lens front:** Z = 11.55 + 34.9 = **46.45**.
- **Knob centres:** camera Z ≈ 16.25 (zoom) and 36.15 (focus).
- **Stack length:** rear of the camera cover (Z -7.89) to the lens front is **≈ 54.3**.

### Keep-outs

- **Knob sweep:** the knobs' angular position depends on thread clocking and ring rotation. Reserve a **Ø43 radial band** over lens Z 2..8 (zoom) and Z 21..28 (focus), or provide access windows of at least 120° of arc.
- **Iris ring:** it has no knob. Lock it fully open (O) at assembly or leave a finger slot.

### Uncertainty

- Knob size, position and protrusion were scaled from a photo: ±1 radially and ±1 axially.
- The front glass diameter is an estimate.

---

## 3. 37 mm window/filter ring (37 × 0.75)

- **File:** `C:\Users\Yakub\Desktop\TrueShot\cad\library\electronics\filter_37mm_window.step+`.
- **Source:** standard screw-in filter practice. Tiffen's site returned HTTP 429 (rate-limited) and was not used. Thread values are from ISO metric fine 37 × 0.75: major 37.0, minor 36.19.

### Native frame

- **Origin:** on the axis, at the **rear face of the ring shoulder**.
- **Axes:** +Z points toward the scene. The male thread extends toward -Z.

### Key dimensions

| Feature | Value | Source |
|---|---|---|
| Male thread | OD 37.0 (plain cylinder at major), ID 34.0, length 3, Z -3..0 | thread VERIFIED (standard); length ESTIMATE |
| Ring | OD 39.5, 60 knurl notches, Z 0..4.8 | ESTIMATE (typical 39–40 / 4.5–5) |
| Rear lip / clear aperture | Ø33, Z 0..0.6 | ESTIMATE |
| Glass | Ø35 × 1.0, Z 0.6..1.6 | ESTIMATE |
| Female thread | bore at the minor diameter Ø36.19, Z 1.8..4.8 | thread VERIFIED (standard) |

- **Bounding box:** Ø39.5, Z -3..4.8.

### Interfaces

- **Housing side:** the male thread or the ring shoulder bonds into the housing nose (brief R4).
- **ND filters:** stack into the female thread. Each additional filter adds about 5 in Z.

### Uncertainty

- Ring OD, height and aperture vary by brand: ±0.5 on the OD and ±0.5 on the height.
- Treat the window as an envelope until the exact part is in hand.

---

## 4. Adafruit BNO085 9-DoF breakout, STEMMA QT (#4754)

- **File:** `C:\Users\Yakub\Desktop\TrueShot\cad\library\electronics\adafruit_bno085.step+`. It holds the 55 bodies of the official STEP, translated with no geometry edits.
- **Sources:**
  - `reference/vendor/adafruit_bno085/4754_BNO085_STEMMA_QT.step` (Adafruit official)
  - `reference/vendor/adafruit_bno085/4754_BNO085_STEMMA_QT.jpg` (silkscreen render)

### Native frame

- **Origin:** at the **lower-left mounting-hole centre**, on the PCB bottom face.
- **Axes:**
  - +X runs along the 25.4 edge.
  - +Y runs along the 22.86 edge.
  - +Z points up, toward the component side.
- **Reference rows:** the VIN, 3Vo, GND, SCL, SDA, INT header row lies along Y = 0, running from VIN at low X to INT at high X. The BT, P0, P1, RST, DI, CS row lies along Y = 17.78.

### Key dimensions (all measured on the STEP)

| Feature | Value | Notes |
|---|---|---|
| Board outline | **25.40 × 22.86** (1.00" × 0.90"), at X -2.54..22.86, Y -2.54..20.32, with rounded corners | ≠ the 25.6 × 22.7 in the brief and product page; the vendor STEP is authoritative (inch grid) |
| PCB thickness | 1.57 (top face at Z 1.57) | VERIFIED |
| Mounting holes | 4 × Ø2.5 at (0, 0), (20.32, 0), (0, 17.78), (20.32, 17.78) | **20.32 × 17.78 rectangle VERIFIED** |
| Header holes | 2 rows × 6, Ø1.0, at 2.54 pitch, rows at Y 0 and Y 17.78 | VERIFIED |
| Overall height | Z 0..4.53 (tallest part is the STEMMA QT/JST-SH connectors) | VERIFIED |

- **Bounding box:** X -2.54..22.86, Y -2.54..20.32, Z 0..4.53.

### Chip axes (from the silkscreen)

- The silkscreen axis glyph is printed next to the Adafruit logo, near the INT pin.
- Per that glyph:
  - Chip **+X = board +X**, toward the INT end of the header row.
  - Chip **+Y = board +Y**, toward the CS/BT row.
  - Chip **+Z = board +Z**, out of the component side.
- So the native frame equals the sensor frame. Confirm this with a quick tilt test on hardware, because this was read from a rendered image.

### Interfaces and keep-outs

- **Mounting:** 4 × M2.5 on the 20.32 × 17.78 rectangle, or M2 with spacers.
- **Rigid coupling:** mount it rigidly to the same printed part as the camera (R10).
- **STEMMA QT connectors:** they sit on the two short edges (±X). Keep ≥ 8 of plug and cable clearance outboard of each one used.
- **Header row:** if headers are soldered, keep ≥ 9 clear above or below.

### Uncertainty

- Board size: use the STEP values (25.4 × 22.86). The 25.6 × 22.7 figure is the product page's rounded number.

---

## 5. FOV (IMX296 + CW-VM2812)

### Sensor

The IMX296 has 1456 × 1088 pixels at 3.45 µm, so the active area is **5.0232 × 3.7536** (diagonal 6.2707).

### Field of view

These are pinhole (rectilinear) values, **DERIVED**.

| f (mm) | HFOV | VFOV | DFOV |
|---|---|---|---|
| 2.8 (wide) | **83.78°** | **67.67°** | **96.47°** |
| 12 (tele) | **23.64°** | **17.78°** | **29.29°** |

- The datasheet gives 93°–28.7° HFOV for a 1/2.7" sensor. The pinhole value for 1/2.7" at 2.8 mm is 87.6°, so the lens has noticeable barrel distortion at the wide end. Real wide-end coverage on the IMX296 may exceed the pinhole values by about 3–5°.

### Clearance frustum

- **File:** `C:\Users\Yakub\Desktop\TrueShot\cad\library\electronics\lens_fov_cone_wide.step+`.
- **Frame:** the lens native frame, with H along X.
- **Shape:** a ruled loft from Z 34.9 to Z 633.4. The apex is at the front glass (Z 33.4), and the frustum runs 600 out.
- **Half-angles:** **H 44.89° and V 36.83°**. These are the wide pinhole values plus 3° of margin.

When placing the camera, rotate the frustum so H stays aligned with the sensor's long axis (camera X). Check it for clearance against the barrel, flash hider, handguard and housing (brief §3.1).

## Orchestrator ruling: lens flange position for design

- The back-focus ring sets where the lens sits; with the ring fully home the CS seat is at camera-frame `Z = 11.55`, and the ring travels about 4.9 mm forward.
- Design the housing for a **nominal lens flange at Z = 13.5** in camera coordinates (lens front at Z ≈ 48.4).
- Leave **±2 mm axial float** around the lens: in the nose bore and in front of the window ring, so that real back-focus can be anywhere in Z = 11.55 .. 15.5.
- Reserve a Ø43 band over the zoom and focus knobs, or provide access windows.
- Confirm on hardware: check the lens focuses at infinity at both 2.8 and 12 mm before the nose is fixed.

# TrueShot: Sensor Module BOM

- MPNs and prices come from `procurement.md` §1, §6–§12. Items with no procurement entry are marked ESTIMATE; confirm them before ordering.
- CAD paths are relative to `cad/ar15/`.
- Layout, verification and §3a compliance: `layout_sensor_module.md`.

## Purchased: electronics

| # | Item | MPN / spec | Qty | Unit (USD) | CAD | Notes |
|---|---|---|---|---|---|---|
| 1 | SBC | Raspberry Pi 5, 4 GB | 1 | 110.00 | `library/electronics/rpi5.step+` | Powered via the GPIO 5 V/GND pins (§3a) |
| 2 | AI accelerator | Raspberry Pi AI HAT+ 26 TOPS (Hailo-8) | 1 | 110.00 | `library/electronics/rpi_ai_hat_plus_26t.step+` | Supplied 16 mm stacking header, spacers and screws are used |
| 3 | Cooler | Raspberry Pi Active Cooler | 1 | 5 ESTIMATE | `library/electronics/rpi5_active_cooler.step+` | |
| 4 | Camera | Raspberry Pi Global Shutter Camera (IMX296) | 1 | 50.00 | `library/electronics/rpi_gs_camera.step+` | Plus a Standard–Mini FFC, 200 mm |
| 5 | Lens | Chuangwei CW-VM2812-3MP (Pimoroni CAM012) | 1 | ~16 | `library/electronics/lens_cw_vm2812.step+` | |
| 6 | Front window | 37 mm clear/UV filter (e.g. Tiffen 37UVP) | 1 | ~10 ESTIMATE | `library/electronics/filter_37mm_window.step+` | Bonded into the nose |
| 7 | IMU | Adafruit BNO085, #4754 | 1 | 29.50 | `library/electronics/adafruit_bno085.step+` | |
| 8 | 5 V regulator | Pololu D36V50F5, #4091 | 1 | 44.95 | `library/electronics/pololu_d36v50f5.step+` | Kept per contract. Pin edge checked against the Pololu drawing: it faces +Y toward the caps and the Pi (layout §5) |
| 9 | 6 V regulator | Pololu S13V25F6, #4981 | 1 | 18.95 | `library/electronics/pololu_s13v25f6.step+` | |
| 10 | Power switch | NKK S1AL (+ AT503M face nut, AT537 O-ring) | 1 | 20.19 | `library/electronics/nkk_s1al_toggle.step+` | |
| 11 | Indicator LED | APEM Q8F7BZZRYG02E | 1 | 14.04 | `library/electronics/apem_q8_led.step+` | |
| 12 | Power inlet | Switchcraft EN3P3M16X (male panel, 3 × #16) | 1 | ~8 | `library/electronics/en3_panel_rear_3p.step+` | MPN to confirm (procurement EN3 note) |
| 13 | Umbilical receptacle | Switchcraft EN3P6FX (female panel, 6 × #20) | 1 | 25.20 | `library/electronics/en3_panel_rear_6p.step+` | |
| 14 | **Hold-up capacitor, D36 input** | **1000 µF 16 V low-ESR electrolytic, Ø10 × 20, 105 °C** (e.g. Panasonic FR or Nichicon HE class) | **2** | 0.60 ESTIMATE | `library/electronics/cap_1000uf_16v.step+` | **§3a.3.** C1000A/B in cradles at X 335 / 360 (lead tips 3.0 and 2.0 from the next can); 2 ties each. Confirm the can is Ø10 × 20. |
| 15 | **Hold-up capacitor, Pi 5 V rail** | **470 µF low-ESR electrolytic, Ø10 × 20**, 25–35 V rating chosen to fill the can (e.g. Panasonic FR class) | **1** | 0.60 ESTIMATE | proxy: `cap_1000uf_16v.step+` (same can) | **§3a.3.** C470 on the 5 V lead at the Pi end of the D36 output. A smaller 16 V can needs a printed sleeve (contract proposal 2). |
| 16 | Fuse | Resettable PTC, radial, ≈ 6 A hold, ≥ 16 V (e.g. Littelfuse 30R600 class) | 1 | 0.80 ESTIMATE | — | §3 "fuse/polyfuse". Soldered inline after the NKK and sleeved. Not a blade fuse in a friction holder (§3a.1). |

## Purchased: wiring and §3a hardening

| # | Item | Spec | Qty | Unit (USD) | Notes |
|---|---|---|---|---|---|
| 17 | Wire, silicone 18 AWG, red + black | battery path: EN3 → NKK → PTC → regulators | 2 × 0.25 m | ESTIMATE | All joints soldered |
| 18 | **Wire, silicone 20 AWG, red + black** | **D36 VOUT/GND → Pi GPIO pins 2+4 / 6+14** | 4 × 60 mm | ESTIMATE | **§3a.2:** ≤ 60 mm path (CAD ≈ 47 mm from the VOUT pins), soldered both ends on the GPIO underside |
| 19 | Wire, silicone 22–24 AWG, assorted | servo PWM, ARM, LED, signals | 1 set | ESTIMATE | |
| 20 | **Zip ties, nylon 6/6, 2.5 mm wide × 100 mm** | **tie anchors A1–A8, A10 (9) and 3 × 2 capacitor straps** | **20 (15 used + spares)** | 0.02 ESTIMATE | **§3a.5.** Slots 2.8 × 1.4; tunnels 2.4 × 1.2. Use UV-stabilised black. |
| 21 | Heat-shrink, adhesive-lined 3:1 | on every soldered wire joint and on all capacitor leads | 1 set | ESTIMATE | |
| 22 | **Potting** | neutral-cure RTV silicone or hot-melt | 1 tube | ESTIMATE | **§3a.5:** over the solder pads at the D36, S13, Pi GPIO, capacitor leads and EN3 cups |
| 23 | Latched crimp connector (optional, for a serviceable split) | JST-XH 2-pin with latch, or Molex Micro-Fit 3.0 | 0–2 | ESTIMATE | Only if a harness break is wanted. Every other power joint is soldered (§3a.1). |
| 24 | M2 × 6 self-tapping screw for plastic (e.g. PT/Delta-PT class) | D36 (3) + S13 (2) to the Ø1.6 pilot holes | 5 | 0.05 ESTIMATE | §3a.5: boards screwed down |

## Purchased: fasteners

| # | Item | Spec | Qty | CAD | Use |
|---|---|---|---|---|---|
| 25 | M-LOK T-nut | standard | 3 | `library/fasteners/mlok_tnut.step+` | Lid to handguard (X 310/350/390) |
| 26 | BHCS M5×12 | ISO 7380, A2 | 3 | `library/fasteners/bhcs_m5x12.step+` | Lid to handguard. The X 390 one sits in a 1.4-deep counterbore (camera clearance 0.57). **M5×12 only at X 390** (tip 1.0 from the handguard); never substitute a longer screw. |
| 27 | SHCS M3×40 | ISO 4762, A2 | 6 | `library/fasteners/shcs_m3x40.step+` | Tub to lid, through the columns |
| 28 | BHCS M3×8 | ISO 7380, A2 | 9 | `library/fasteners/bhcs_m3x8.step+` | Rear panel (4), nose (3), camera mount (2) |
| 29 | Knurled thumbscrew M3×8 | DIN 653, A2 | 2 | `library/fasteners/thumbscrew_m3x8_din653.step+` | Lens access door |
| 30 | SHCS M2.5×5 | ISO 4762, A2 | 8 | `library/fasteners/shcs_m25x5.step+` | GS camera (4), BNO085 (4) |
| 31 | Heat-set insert M3 × 5, OD 4.6 | brass | 17 | `library/fasteners/heatset_insert_m3x5.step+` | Lid (6), rear (4), nose (3), door (2), camera mount (2) |
| 32 | Heat-set insert M2.5 × 4 | brass | 12 | `library/fasteners/heatset_insert_m25x4.step+` | Pi pillars (4), camera (4), IMU (4) |
| 33 | Epoxy, 2-part structural | — | — | — | Window thread into the nose |

Fastener prices: ≈ $6 total, ESTIMATE.

## Printed

| # | Part | Material | Volume (cm³) | CAD / export | Orientation |
|---|---|---|---|---|---|
| P1 | chassis (lid, with 6 × 6 gasket stiffening ribs on both long edges) | ASA, dark grey #2E3033 | 98.0 | `sensor_module/chassis.step+`, `export/{step,stl}/sensor_module_chassis.*` | Underside on the bed (lugs and ribs up) |
| P2 | shell_lower (tub; capacitor cradles, 9 tie anchors, regulator standoffs, 4 vent hoods) | ASA, dark grey #2E3033 | 119.2 | `sensor_module/shell_lower.step+`, `export/{step,stl}/sensor_module_shell_lower.*` | Floor on the bed; support only under the door recess and EN3 pocket |
| P3 | rear_panel | ASA, dark grey #2E3033 | 18.6 | `sensor_module/rear_panel.step+`, `export/{step,stl}/sensor_module_rear_panel.*` | Upright (bottom edge down), brim, tree supports |
| P4 | nose | ASA, dark grey #2E3033 | 8.2 | `sensor_module/nose.step+`, `export/{step,stl}/sensor_module_nose.*` | Rear face down |
| P5 | lens_access_door | ASA, TrueShot orange (0.93, 0.42, 0.10) | 4.6 | `sensor_module/lens_access_door.step+`, `export/{step,stl}/sensor_module_lens_access_door.*` | Inner face down (label up) |
| P6 | camera_mount | ASA, TrueShot orange (0.93, 0.42, 0.10) | 12.0 | `sensor_module/camera_mount.step+`, `export/{step,stl}/sensor_module_camera_mount.*` | Plate face down |
| P7 | gasket_lid (cord 1.0 × 1.6 free) | **TPU 85A**, black | 0.61 | `sensor_module/gasket_lid.step+`, `export/.../sensor_module_gasket_lid.*` | Flat |
| P8 | gasket_rear (sheet 1.35 free) | **TPU 85A**, black | 1.40 | `sensor_module/gasket_rear.step+`, `export/.../sensor_module_gasket_rear.*` | Flat |
| P9 | gasket_nose (cord 0.9 × 1.6 free) | **TPU 85A**, black | 0.16 | `sensor_module/gasket_nose.step+`, `export/.../sensor_module_gasket_nose.*` | Flat |
| P10 | gasket_door (cord 1.0 × 1.6 free) | **TPU 85A**, black | 0.21 | `sensor_module/gasket_door.step+`, `export/.../sensor_module_gasket_door.*` | Flat |

**Print settings (ASA):**
- 0.2 mm layers, 4 perimeters (1.8 mm, so the 2.4–3 mm walls are near-solid), 40 % gyroid infill;
- enclosure ≥ 45 °C;
- insert holes sized for heat-setting at 245 °C.

**TPU gaskets:**
- 100 % infill, printed **at modelled size**. The CAD carries the free height: 1.6 in 1.2-deep grooves = 25 % squeeze, < 90 % groove fill. Do not scale.
- **Material: TPU 85A (specified).** Do not substitute 95A: at 25 % squeeze it needs ≈ 3.3× the closing load and would bow the lid past the 0.2 mm limit (risk 2; layout §6, "Lid bow check").

## Totals (ESTIMATE)

**Cost:**
- Electronics (items 1–16): ≈ $465.
- Wiring and hardening (17–24): ≈ $10.
- Fasteners (25–33): ≈ $6.
- **Purchased total ≈ $480**, excluding the EN3 cord plugs (system BOM, procurement 7c/7e).

**Mass:**

| Group | Mass |
|---|---|
| Printed ASA | ≈ 205 g at the settings above (278 g at 100 %; the lid ribs add ≈ 11.5 g) |
| TPU | ≈ 3 g |
| Electronics | ≈ 265 g |
| Fasteners and inserts | ≈ 57 g |
| Wiring, ties, potting | ≈ 25 g |
| **Total** | **≈ 0.56 kg** (≈ 0.63 kg with 100 % prints) |

Electronics masses used:

| Part | Mass (g) |
|---|---|
| Pi 5 | 46 |
| AI HAT+ | 25 |
| Cooler | 23 |
| GS camera | 34 |
| Lens | 53 |
| Window | 10 |
| BNO085 | 2.5 |
| D36 | 6 |
| S13 | 3 |
| NKK | 12 |
| LED | 5 |
| EN3 6p | 20 |
| EN3 3p | 15 |
| Capacitors | 3 × 3 |

## Risks

1. **D36V50F5 pin edge**: resolved against the Pololu dimension drawing. The library block has no pins; layout §5 records the pin edge (local y = 0, world Y +1.4, facing +Y) and the pin order. Confirm on the real board before soldering.
2. **Gasket squeeze:**
   - All gaskets are modelled at free height with 25 % squeeze, and the lid closes in CAD.
   - **Gaskets are TPU 85A.** Line load ≈ 3.8 N/mm at 25 % squeeze: ≈ 1.44 kN total, ≈ 240 N per M3×40 (ESTIMATE, E from Shore A). 95A would be ≈ 3.3× that.
   - **Lid bow: checked** (layout §6, "Lid bow check"). Without stiffening, the X 300–372 span bowed 0.32 mm (FEA), over the 0.2 limit. The 6 × 6 rib along each long lid edge brings it to 0.14 (hand calc 0.11), plus ≈ 0.03 for the tub wall. That is ≤ 0.17 total; no extra screw is needed.
   - Residual: the FEA ignores handguard bearing (conservative), and the TPU 85A modulus varies by brand. Check the squeeze on the first print (feeler gauge or witness marks).
3. **Vent baffles**: internal hoods behind all four vent banks. Spray is blocked line-of-sight, and each hood has a Ø2 floor drain.
   - The −Y exhaust hood is open below Z -41.2 (EN3 clearance), so its drip path is downward into the cavity.
   - Airflow loss through the hoods is not analysed (ESTIMATE: small, since the hood openings are larger than the slot area).
   - The −Y exhaust hood top is a 12 mm bridge; print it with the tub floor down (no support needed).
4. **LED sight-line margin** is 1.27 mm to the upper receiver. It passes, but is sensitive to the eye-point assumption and LED bezel tolerance.
5. **GS camera to the X 390 M5 head: 0.57 mm** (≥ 0.5). This comes from a 1.4-deep counterbore at that screw only. Its tip now reaches Z +1.4: 1.0 below the handguard, 5.05 from the barrel. **M5×12 only at X 390.** Do not substitute a longer screw there.
6. **Thin local features:**
   - 0.5 mm blind skins at the camera_mount M2.5 insert ends;
   - 1.0 mm walls around the Pi pillar inserts;
   - 0.9 mm tie-slot roofs at A4 and some tunnel edges.
   - Heat-set slowly, and support the skin when pressing.
7. **Pi stack** rests 0.03 mm above the pillar tops in the model; the real seat is set by the HAT kit spacers.
8. **Capacitor leads**: resolved. The cradles are spaced so lead tips stop 3.0 (C470 → C1000A) and 2.0 (C1000A → C1000B) from the next can. Still heat-shrink every lead.
9. **Flash hider in frame:** 0.32 % of the image (top 4 % of rows) at the 2.8 mm end with the distortion margin; 0 % at 12 mm and for the pinhole model.
10. **IMU PCB thickness** is taken from the library model; check the shelf screw length on the real board.
11. **Tub geometry check and wordmark**: resolved.
    - The TRUESHOT wordmark (0.4 deep, −Y side, interfaces.md §6) is **active**.
    - Tub with the wordmark: watertight, 1 solid, 1 shell, 0 free or non-manifold edges, 0 slivers, B-rep valid. The STEP re-validates as 1 solid, and the STL has 0 unpaired or non-manifold edges.
    - The OCCT self-intersection checker cannot run on glyph faces (tool limit). With the wordmark suppressed it runs and passes.
    - Wall: 2.6 behind the engraving; the 0.51 local minimum is the land between letters.
12. **Door**: resolved. Full length (X 408.2..441.8), with a uniform 0.2 parting gap to the recess and nose. No run-out gap.

## Contract changes (accepted)

Accepted by the orchestrator and being written into `interfaces.md`; listed in `layout_sensor_module.md` §10:
1. GPIO-only wording in §3.
2. 470 µF can size in §3a.3.
3. Servo bulk capacitor at the trigger-set end.
4. Rear-panel features to |Y| ≤ 45.
5. Local wall exceptions to §6.
6. Signal joints clarified in §3a.1.

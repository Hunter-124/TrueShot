# TrueShot: reference CAD for power, interconnect and HMI

All models are in `cad/ar15/library/electronics/` as native `.step+`. Units are mm. Every model uses real features, except the two Pololu boards, which are imported meshes/B-rep taken from the vendor STEPs.
Sources: `design/ar15/procurement.md` §§6–10, and the vendor files in `reference/vendor/<part>/`. Values I measured from image-only drawings are marked (meas.). Values I could not find in any source are marked **ESTIMATE**.

## Frame conventions

- **Panel-mount parts** (EN3 receptacles, toggle, LED):
  - Origin is on the part axis at the panel **outer** face (Z=0).
  - +Z points out of the enclosure; the body is at −Z.
  - The D-flat or keyway is on +Y.
- **Rear-mounted parts** (EN3 receptacles, NKK toggle) seat on the panel **inner** face. They are therefore modelled for a **nominal 3.0 mm wall**: inner face at Z = −3.0.
  - For a wall of thickness *t*, translate the model by −(t − 3) along Z. The nut stays on the outer face.
  - The APEM LED seats its bezel on the outer face, so its frame is exact for any wall.
- **Cord plug**:
  - Origin is at the mating plane, +Z toward the cable.
  - To mate, place it at the receptacle's mating plane, **Z = +10.5** in the receptacle frame.
- **Cell**: origin at the centre of the negative end face, +Z toward the positive end.
- **PCBs**:
  - Origin is at the lower-left corner of the board, viewed from the component side.
  - Z=0 is the PCB bottom; +Z is the component side.

---

## 1. Switchcraft EN3 rear-mount receptacles: `en3_panel_rear_3p.step+`, `en3_panel_rear_6p.step+`

Source: Switchcraft drawings `en3p_f_cd.pdf` and `en3p_m_cd.pdf` (image-only, so values were measured from renders), bulletin `switchcraft_en3_npb.pdf` pp. 4–5, and procurement §6.

| Dimension | Value | Source |
|---|---|---|
| Panel cutout | **Ø15.49, D-flat at 14.78** (flat on +Y) | procurement / bulletin |
| Thread | 5/8"-27 UNS; modelled as Ø15.3 with flat at y = 6.95 | see discrepancy D1 |
| Thread length from the flange seat | 8.3 (meas.) | drawing |
| Flange OD × thickness | Ø20.6 (0.81") × 2.82 | drawing 0.296" − 0.19" |
| Flange seat (panel inner face) to front | 13.5 (0.53") | drawing |
| Overall length | 21.0 (0.83") | drawing (procurement 0.827") |
| Rear block | about 13.5 square × 4.7 (0.19") | drawing (meas. for the width) |
| Solder cups | 5.6 (0.22") long; Ø2.2 (3p, #16), Ø1.6 (6p, #20) | drawing |
| Front shell | Ø13.6, Z 5.3–10.5, two bayonet lugs at ±X | meas. |
| Hex nut | **20.6 A/F**, 23.8 A/C, 3.6 thick, thermoplastic | meas.; see D5 |
| Max panel | 4.8 (0.188") | bulletin |
| Nut torque | 8–10 in·lb | bulletin |
| Contact layout | 3p: triangle (±2.425, 1.4), (0, −2.8). 6p: 5 on Ø6.4 + centre | drawing (meas.) |

Model positions (nominal 3.0 wall):

| Feature | Z |
|---|---|
| Cups | −16.12 to −10.52 |
| Rear block | −10.52 to −5.82 |
| Flange | −5.82 to −3.0 |
| Thread | −3.0 to 5.3 |
| Nut | 0 to 3.6 |
| Front shell | 5.3 to 10.5 |
| **Receptacle mating plane** | **+10.5** |

- **Bbox (both)**: X ±11.89, Y ±10.3, Z −16.12 to +10.5.
- **Accepted panel**: about 1.0 to 4.8. Exposed thread is 8.3, and the nut needs 3.6.
- **Keep-outs**:
  - Nut wrench: Ø34 clear on the outer face, Z 0 to 5.
  - Grip around the coupling ring: Ø32 clear from Z 0 to 16.
  - Behind the panel: Ø22 × 13.2 below the inner face for the body, plus about 12 for wire dress. Reserve **25 behind the inner face**.

## 2. Switchcraft EN3 cord plug (mated envelope): `en3_cord_plug.step+`

Sources: `en3c_m_cd.pdf`, `en3c_f_cd.pdf`, bulletin, and procurement §6.

| Dimension | Value | Source |
|---|---|---|
| Body OD | Ø16.3 (0.64") coupling ring; **Ø17.8 (0.70") over the grip ribs** | drawing / bulletin |
| Body length | 40.1 (1.58") without the cable nose; **41.8 (1.65") overall** | drawing / bulletin |
| Boot + clamp | 27.7 (1.09") | bulletin |
| Nose | Ø11.3 × 3.6; ring 9.5 long; neck Ø12.9; clamp Ø14.6; boot 14.5 to 12.9 | meas. |

Positions in the plug frame:

| Feature | Z |
|---|---|
| Nose front | −8.8 |
| Ring front | −5.2 (sits 0.1 short of the receptacle thread end) |
| Boot end | +33.0 |
| Cable stub (Ø5) | to +48 |

Key slot on +Y.

- **Bbox**: X ±8.9, Y ±8.15, Z −11.3 to 48.0. The body alone ends at Z = 33.0.
- **Mated**: the boot end is **43.5 beyond the panel outer face** (10.5 + 33.0) for a 3.0 wall.
  - Add the cable bend: with cable Ø5 and R ≥ 25, reserve **about 75 from the outer face** for a straight exit, or about 50 + a 25 bend radius sideways.
- **Mating check**: placed at Z = 10.5 in the 3p receptacle frame, check_interference found **no interference, with a 0.05 minimum gap**.
- Procurement's "45–50 mated" ESTIMATE is replaced by 43.5 + cable.

## 3. NKK S1AL toggle (M12 bushing): `nkk_s1al_toggle.step+`

Sources: `nkk_stoggleslowcap.pdf` p. A105, `nkk_hardware_accessories.pdf` (AT503, AT508, AT537), and procurement §7.

| Dimension | Value | Source |
|---|---|---|
| Panel cutout | **Ø12.2, flat at 11.2** (flat on +Y) | datasheet |
| Bushing | M12 × 1, **12.0 long** from the collar face; thread 7.5 | datasheet |
| Bushing keyway / flat | flat at y = 5.0 on +Y | datasheet (keyway width meas.) |
| Collar | 5.0 long, Ø16 (**ESTIMATE** for the diameter) | datasheet 17.0 − 12.0 |
| Body | 18.0 (X) × 30.0 (Y) face × 18.0 deep | datasheet |
| Lugs | 5.7 long, 4.8 × 0.8, Ø2.4 hole; pitch ±10 **ESTIMATE** | datasheet |
| Depth behind the panel inner face | **28.7** (5.0 + 23.7) | datasheet; see D2 |
| Face nut AT503 | **14.0 A/F**, 16.0 A/C, 2.4 thick | accessories |
| Lockwasher AT508 | Ø15.8 / Ø12.1 × 0.5 | accessories |
| O-ring AT537 | Ø12.5 / 15.5 × 1.5, under the collar | accessories |
| Lever | 26.4 beyond the bushing tip; tip cap Ø10.7; shank Ø7.4/7.8 | datasheet |
| Throw | **24° total (±12°)** | datasheet |
| Max panel | 4.0 | datasheet |

- **Positions** (3.0 wall):
  - Collar face (inner panel face): Z −3.
  - Bushing tip: Z +9.0.
  - Washer: Z 0 to 0.5. Nut: Z 0.5 to 2.9.
  - Lever tip: Z **+35.4**.
  - Body: Z −26 to −8. Lug tips: Z −31.7.
- **Throw**:
  - The default saved state is the lever in the **centre** position.
  - Suppressed copies:
    - `Lever_ON_minus12degX_tip+Y`: tip toward the keyway side. This is ON, terminals 1-3, "down" per NKK.
    - `Lever_OFF_plus12degX_tip-Y`: OFF.
  - The pivot is assumed at Z = 0, 9 below the bushing tip (**ESTIMATE**).
- **Bbox (centre)**: X ±9, Y ±15, Z −31.7 to +35.4.
- **Accepted panel**: about 0.8 to 4.0. Thread above the collar is 7.5, and needs washer + nut 2.9 + 1 thread of engagement.
- **Keep-outs**:
  - Lever swing: tip arc ±12° → tip Y excursion ±7.4 + Ø10.7 cap → **sweep envelope Y ±13, Z to +35.4**.
  - Finger access: Ø30 clear above the panel.
  - Nut wrench: Ø24 clear, Z 0 to 4. A 14 mm deep socket passes over the lever cap, which is Ø10.7.
  - Behind the panel: 18 × 30 × 28.7 plus about 10 for wiring.

## 4. APEM Q8F7BZZRYG02E tri-colour LED indicator: `apem_q8_led.step+`

Source: `indicators_serie_Q8.pdf`, procurement §8. The part-number code decodes as:

- F = flush
- 7 = short body with wires
- B = black chrome
- ZZ = tri-colour, RYG
- 02 = no resistor
- E = IP67

| Dimension | Value | Source |
|---|---|---|
| Panel cutout | **Ø8.0** (round, no flat) | datasheet |
| Thread | M8 × 0.75, 8.75 from the panel face | datasheet |
| Bezel | **Ø9.5 × 1.0 proud** | datasheet |
| Body end behind the panel outer face | **17.6** | datasheet; see D3 |
| Nut | **10 A/F** (11.55 A/C) × 2.0; torque 20–25 cN·m | datasheet |
| O-ring | under the bezel (seals on the outer face) | datasheet |
| Wires | 200 ± 10 mm, 24 AWG. Model has 25 mm stubs; red at +Y = anode, black = cathode | datasheet |

- **Positions** (exact for any wall; washer and nut shown for 3.0):
  - Bezel: Z 0 to 1.0.
  - Thread: Z −8.75 to 0.
  - Spring washer: Z −3.5 to −3.0. Nut: Z −5.5 to −3.5.
  - Body: to Z −17.6. Wire stubs: to −42.6.
- **Bbox**: X ±5.77, Y ±5.0, Z −42.6 to +1.0. The body alone ends at Z −17.6.
- **Accepted panel**: about 0.5 to **6.25** (derived: 8.75 − 2.0 nut − 0.5 washer). See D4.
- **Keep-outs**:
  - Nut wrench behind the panel: Ø18 clear, from the inner face to −6 below it.
  - Wire exit: about 10 below the body end, plus a bend.
  - Nothing beyond Z = +1.0 on the outer face.

## 5. Molicel INR21700-P45B cell: `molicel_p45b_21700.step+`

Sources: procurement §9.1 (Molicel datasheet values; the datasheet is not in vendor/).

| Dimension | Value | Source |
|---|---|---|
| Diameter | **21.55 max** | procurement |
| Length | **70.15 max** | procurement |
| Positive button | Ø9.5, 0.8 proud of the shoulder at Z 69.35 | **ESTIMATE** |
| Crimp groove | Z 66.5–67.3 | **ESTIMATE** |
| Negative end | flat Ø18.6 nickel can bottom | **ESTIMATE** |
| Mass | 70 g max | procurement |

- **Bbox**: X/Y ±10.775, Z 0 to 70.15.
- Wrap: teal (0, 112, 130).

## 6. Tenergy 2S PCM, P/N 32175: `tenergy_pcm_2s_32175.step+`

Source: procurement §9.3. There is no vendor drawing; only the 34 × 16 × 4.5 envelope is sourced.

| Dimension | Value | Source |
|---|---|---|
| Envelope | **34 × 16 × 4.5** | procurement |
| PCB | 1.6 thick | **ESTIMATE** |
| Pads | B− (x 0.5–4.5), BM (x 15–19), B+ (x 29.5–33.5) on the y = 0 edge; P− / P+ on the y = 16 edge | **ESTIMATE** |
| Components | 4 × MOSFET 5 × 6 × 1.2; IC 3 × 3; NTC bead to 4.5 | **ESTIMATE** |

- **Bbox**: X 0 to 34, Y 0 to 16, Z 0 to 4.5.

## 7. Pololu D36V50F5 (5 V 5.5 A): `pololu_d36v50f5.step+`

Source: the official Pololu STEP, imported, plus the Pololu dimension PDF.

- **Re-frame**: the vendor STEP has its components on −Z. I rotated it 180° about Y and translated it by [25.4, 0, 1.5748], so the components point to +Z and the board is in the first quadrant.

| Dimension | Value | Verified in the model |
|---|---|---|
| Board | **25.4 × 25.4 × 1.57** | yes |
| Mounting holes | **3 × Ø2.18** at (2.16, 2.16), (23.24, 2.16), (23.24, 23.24); 21.1 apart | yes, via query_geometry |
| Height | 6.1 above the PCB, 1.8 below | yes: Z −1.8 to 7.67 |
| Pins | 12 × Ø1.02 at 2.54 pitch | from the PDF |

- **Bbox**: X 0 to 25.4, Y 0 to 25.4, Z −1.8 to 7.67.
- **Keep-out**: 1.8 below the PCB. Use standoffs of 2.5 or more.

## 8. Pololu S13V25F6 (6 V 2.5 A buck-boost): `pololu_s13v25f6.step+`

Source: the official Pololu STEP, imported, plus the Pololu dimension PDF. The vendor frame already matches the convention, so no transform was applied.

| Dimension | Value | Verified in the model |
|---|---|---|
| Board | **22.86 × 22.86 × 1.57** | yes |
| Mounting holes | **2 × Ø2.18** at (2.16, 2.16), (20.70, 2.16); 18.5 apart | yes |
| Height | 8.0 above the PCB (electrolytic cap) | yes: Z 0 to 9.57 |
| Pins | 5 × Ø1.02 + 4 × Ø1.52 | from the PDF |

- **Bbox**: X 0 to 22.86, Y 0 to 22.86, Z 0 to 9.57.

## Discrepancies with procurement.md (not edited)

- **D1, EN3 thread vs cutout.** A 5/8" nominal thread (Ø15.875) cannot pass through a Ø15.49 hole. Switchcraft's own cutout implies the actual major diameter is below 15.49, so I modelled Ø15.3. Verify with a caliper on the first part before cutting panels.
- **D2, NKK depth.** Procurement says 29.4 behind the panel. The datasheet gives 5.0 collar + 23.7 body-to-lug-tip = **28.7** behind the inner panel face, plus the wall thickness behind the outer face.
- **D3, Q8 depth.** Procurement says 16.6. The datasheet, for the short body with wires, gives **17.6** behind the panel outer face.
- **D4, Q8 max panel.** Procurement says ≤ 7, which I did not find in the datasheet. Derived from the thread length, the maximum is about 6.25 with the nut and washer.
- **D5, EN3 nut.** Procurement estimates about 22 A/F. Measured from the drawing: **20.6 A/F, 23.8 A/C, 3.6 thick**.
- **D6, EN3 mated length.** Procurement estimates 45–50. The model gives **43.5 from the outer face** (3 mm wall) plus the cable bend.
- **D7, pack height.** A wrapped pack is 23.55, not 21.55. See §9.

## Uncertainty summary

- **EN3**:
  - All axial and diametral values come from measurements of image-only drawings, ±0.2 typical.
  - The front-shell diameter, bayonet lug size and nut size are measured, not tabulated.
  - The contact positions are approximate (±0.2).
- **NKK**:
  - The collar diameter (Ø16), lug pitch (±10) and lever pivot location are **ESTIMATE**.
  - The lever profile is approximate between the tabulated diameters.
- **APEM**:
  - The body diameter (Ø7.2) and the O-ring cross-section are estimates.
  - Wires are 25 mm stubs.
- **P45B**: cap, groove and negative-end details are **ESTIMATE**. The envelope is exact (maximum values).
- **PCM**: only the envelope is sourced; all internal layout and pad positions are **ESTIMATE**.
- **Pololu**: from the vendor STEPs, and verified against the PDFs.
- **Pack**:
  - The strip thicknesses (0.15) and the insulator gap (0.5) are typical.
  - The wrap is idealised as a uniform 1.0 shell.

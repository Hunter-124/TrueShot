# TrueShot: Compute reference models (Raspberry Pi 5, Active Cooler, AI HAT+ 26T, stack)

Units are mm. All files are in `cad/ar15/library/electronics/`.

## Common native frame (all four files)

- **Origin**: centre of the Pi's **lower-left mounting hole** (H1), viewed from the component side. The USB/Ethernet edge is on the right (+X). This hole sits 3.5 / 3.5 in from the board corner.
- **+X** runs along the 85 mm board length (hole spacing 58). **+Y** runs along the 56 mm width (hole spacing 49). **+Z** is up, toward the components.
- **Z = 0** is the **bottom face of the Pi PCB**.
- Mounting holes are at (0,0), (58,0), (0,49) and (58,49), so the board spans X −3.5..81.5 and Y −3.5..52.5.
- The HAT and cooler use the same hole positions, so all parts stack with **zero XY offset**.
- In the HAT's standalone file, Z = 0 is the HAT's own PCB bottom. The stack lifts it by +17.336 (see below).

---

## 1. `rpi5.step+`: Raspberry Pi 5

| | |
|---|---|
| File | `cad/ar15/library/electronics/rpi5.step+` |
| Source | **Vendor STEP**: `reference/vendor/rpi5/step/rpi-5b_no_graphics.step` (official Raspberry Pi). Checked against `reference/vendor/rpi5/raspberry-pi-5-mechanical-drawing.pdf`. |
| Processing | Translated by (−3.5, −3.5, 0) from the vendor frame (board corner) to H1. The vendor Z = 0 is already the PCB bottom. The original has 2689 solids; this file keeps **200 key solids**. Dropped: small passives with footprint < 2.5 mm, top Z ≤ 3.5 and bottom Z ≥ −0.9. This keeps the file within archive limits. All connectors, ICs, headers, the PCB and the microSD socket are kept. The single import feature is `RPi5_official_STEP_reframed_hole1_origin`. |
| Colours | PCB green; USB, Ethernet, USB-C, HDMI shells and SoC lid silver; everything else black. |
| **Overall bbox** | **X −3.95..84.55, Y −5.13..52.50, Z −1.45..17.53** (88.50 × 57.63 × 18.98) |

### Verified dimensions

All rows were checked against the vendor STEP and the drawing PDF, page 1 (plan view and profile).

| Item | Drawing | Model (native frame) |
|---|---|---|
| Board outline | 85 × 56, R3 corners | X −3.5..81.5, Y −3.5..52.5 ✓ |
| Mounting holes | Ø2.7, 58 × 49, 3.5 from the edges | (0,0), (58,0), (0,49), (58,49), r 1.35 ✓ |
| PCB thickness | ≈1.3–1.4 (profile) | Z 0..1.336 (top of copper and finish) |
| Cooler push-pin holes | Ø3 (plan) | Ø3.1 at (0,6) and (58,43) ✓ |
| USB-C centre from the left edge | 11.2 | X 7.7 (11.2 − 3.5) ✓ |
| micro-HDMI 0 and 1 centres | 25.8 and 39.2 | X 22.3 and 35.7 ✓ |
| Ethernet centre from the bottom edge | 10.2 | Y 6.7 ✓ |
| USB pair centres from the bottom edge | 29.1 and 47 | Y 25.5 and 43.5 ✓ |
| USB/Ethernet overhang past the board edge | 3 | X max 84.55 (board edge 81.5) ✓ |
| Tallest part (USB 2/3 stack) | profile ≈16 above the PCB | Z max 17.526 |
| Ethernet height | — | Z max 14.64 |
| GPIO header | 2 × 20, 2.54 pitch | body X 3.6..54.4, Y 46.46..51.54, Z 1.34..3.88; pins to Z 9.88 |
| SoC (BCM2712) lid | — | X 21.15..38.15, Y 10.75..27.75, Z top 3.71 |
| Front-edge connectors (Y min) | — | micro-HDMI faces at Y −5.13; USB-C at Y −4.7 |
| microSD socket (underside) | — | X −1.25..10.15, Y 18.6..30.6, Z −1.42 |

### Mounting interfaces

- 4 × M2.5 holes at the pattern above.
- 2 × cooler push-pin holes at (0,6) and (58,43).

### Connector positions in native coordinates

- PCIe FFC: left edge, X −2.4..0.66, Y 19.6..33.3, Z to 5.29.
- CAM/DISP FFC 0/1: X 43.6..46.7 and X 49.8..52.9, Y −3.4..13.4.
- Fan header: about (63, 48).
- Power button: left edge, X −3.95..−0.55, Y 12.65..17.15.

### Keep-outs

- **Cable mating space** in front of every edge connector:
  - USB-C, micro-HDMI ×2 and the FFC connectors: −Y edge.
  - USB ×4 and Ethernet: +X edge.
  - PCIe FFC: −X edge.
- Plug bodies need about 25–35 mm in front of USB-A, RJ45 and USB-C. Micro-HDMI needs about 20 mm.
- The microSD card sticks out past the −X edge underneath.

### Uncertainties

- About 2490 tiny SMD parts were dropped. None is taller than 3.5 above the board top or deeper than 0.9 below the board bottom.
- The full vendor solid set is still available in the vendor STEP if it is ever needed.

---

## 2. `rpi_ai_hat_plus_26t.step+`: Raspberry Pi AI HAT+ (Hailo-8, 26 TOPS)

| | |
|---|---|
| File | `cad/ar15/library/electronics/rpi_ai_hat_plus_26t.step+` |
| Source | **Modelled from the drawing**: `reference/vendor/rpi_ai_hat_plus/aihat-plus-mechanical.png` and `raspberry-pi-ai-hat-plus-product-brief.pdf` (p.4 mechanical drawing; p.3 for the 16 mm stacking header and spacers). Feature positions were scaled from the drawing at 11.8 px/mm. |
| Frame | Same XY as the Pi. **Z = 0 is the HAT PCB bottom.** The supplied spacers, stacking header and screws are included; they reach **down to Z = −16**, which is the Pi PCB top. |
| Features | `HAT_PCB_Outline` sketch (fully constrained) and `HAT_PCB` extrude (1.6); `PCB_OuterCorners_R3`; `HAT_Holes` and `HAT_Holes_Cut`; `Hailo8_26T_Package_17x17`; `PCIe_FFC_Connector_Body` and `_Actuator`; `GPIO_StackingHeader_FemaleBody_2x20`; `GPIO_StackingHeader_Pin` with the `_Pins_2x20` pattern; `Spacer_M2_5_16mm_H1..H4`; `Screw_M2_5_Head_H1..H4`. |
| Colours | PCB green; Hailo package, FFC connector and header body black; pins, spacers and screws silver. |
| **Overall bbox** (own frame) | **X −3.5..61.5, Y −3.5..53.0, Z −16.0..4.6** (65.0 × 56.5 × 20.6) |
| In the stack (Pi frame) | Z 1.336..21.936. The HAT PCB occupies Z 17.336..18.936. |

### Key dimensions

All rows come from the drawing (PNG, and PDF p.4).

| Item | Drawing | Model |
|---|---|---|
| PCB outline | 65 × 56.5 | X −3.5..61.5, Y −3.5..53 ✓ |
| Mounting holes | Pi pattern 58 × 49, Ø2.7 | (0,0), (58,0), (0,49), (58,49), r 1.35 ✓ |
| FFC notch, left edge | 18 long, starts 17.5 below the top, 5 deep | X −3.5..1.5, Y 17.5..35.5 ✓ |
| Camera/display FFC cut-out, bottom edge | 10 wide × 16 tall, 47.5..57.5 from the left edge | X 44..54, Y −3.5..12.5 ✓ |
| Hailo-8 package | 17 × 17 | X 19.15..36.15, Y 15..32; height 1.9 (**estimate**) |
| PCIe FFC connector | position from the drawing | X 2.4..7.0, Y 18.9..34.2; height 2.0 (**estimate**) |
| Push-pin clearance holes | drawn circles | Ø2.9 at (0,6) and (58,43). These line up with the cooler push-pins. |
| Other drawn holes | — | Ø2.7 at (58, 9.75); Ø2.9 at (39.15, 35.1) and (16.1, 12.0) |
| GPIO pass-through | 2 × 20, 2.54 pitch, centre (29, 49) | Female body 50.8 × 5.08 × 8.5, Z −13.456..−4.956 (sits on the Pi header body top at Pi Z 3.88). Pins 0.64 sq run up to 3.0 above the HAT top. |
| Standoff height | "16mm stacking header, spacers" (brief p.3) | Spacers are Ø5 × 16. The HAT underside is 16.0 above the Pi PCB top (Pi Z 17.336). |
| Tallest point above the HAT PCB | — | Header pin tips at +3.0 above the top face; screw heads +1.7; Hailo +1.9 |

### Mounting interfaces

- 4 × M2.5 through the Pi pattern, on 16 mm spacers.
- GPIO stacking header.
- PCIe FFC cable routed through the left-edge notch to the Pi's PCIe connector at Pi X −2.4..0.66.

### Keep-outs

- **FFC cable bend** at the left-edge notch: X −8..2, Y 18..35, Z from 5 (Pi) to 19 (HAT).
- **Camera/display FFC passage** through the bottom cut-out: X 44..54.
- The top of the Hailo package should face a heatsink or airflow, or have at least 3 mm of free space above it.

### Uncertainties

- Component heights are **estimates**: Hailo 1.9, FFC connector 2.0, header pin protrusion 3.0, female socket height 8.5. The drawing has no profile view.
- Spacers are drawn round (Ø5). The real parts are hex M2.5 spacers, about 5 AF.
- The **16 mm** stacking height is the vendor's stated header/spacer length. It is taken as Pi PCB top to HAT PCB bottom.
- Hidden, clipped text on the brief p.4 (2.55, 14.5 and 16.5 beside a partial side-view artefact) could not be identified. It may be a connector or header detail, and could mean a slightly different stack height. **Measure a real unit.**
- The holes at (39.15, 35.1) and (16.1, 12.0) are drawn but their purpose is not stated (possibly tooling or a heatsink).

---

## 3. `rpi5_active_cooler.step+`: Raspberry Pi Active Cooler

| | |
|---|---|
| File | `cad/ar15/library/electronics/rpi5_active_cooler.step+` |
| Source | **Modelled from the drawing**: `reference/vendor/rpi5_active_cooler/raspberry-pi-active-cooler-mechanical-drawing.pdf`. Pin-hole positions were cross-checked against the Pi 5 vendor STEP bores. |
| Frame | **Pi frame.** The file is already placed in its installed position on the Pi; Z is Pi Z. |
| Features | `BasePlateOutline` and `BasePlate` (Z 4.0..5.4); `PinLobe_BL`; `PinHole_BL`/`TR`; `PinFinSeed`, `PinFin` and `PinFinArray_6x9` (fins 2.2 × 2.8, Z to 13.1); `BlowerFan_30x30` (Z 5.4..13.25); `FanIntakeRecess`; `FanHub`; `FanBoss_1..3` (to 14.4); push-pin shaft, barb, spring and hex head at (0,6) and (58,43); `FanCable_Run1/2`, `FanCable_Drop`, `FanPlug_JST_SH4`. |
| Colours | Fins and base 6061-T6 aluminium; fan black; pins dark grey; cable black. |
| **Overall bbox** | **X −3.0..64.7, Y 2.84..51.0, Z 0.8..14.5** (67.7 × 48.16 × 13.7) |

### Key dimensions

All rows come from the drawing PDF, page 1.

| Item | Drawing | Model |
|---|---|---|
| Heatsink footprint | 63.50 × 42.50 | Base outline X −1.7..60.54 (≈62.2 plate plus pin lobe), Y 5.4..45.48 ≈ 40.1 plate. The 63.5 / 42.5 envelope includes the pin heads and lobes. |
| Height (pin tip to top) | 13.70 | Z 0.8..14.5 = 13.70 ✓ |
| Blower | 30 × 30 | Box 30 × 30, X 24.05..54.05, Y 14.5..44.5 ✓ |
| Push-pins | diagonal corners | (0,6) bottom-left and (58,43) top-right, matching the Pi STEP Ø3.1 bores ✓ |
| Fin field | 6 columns × 9 rows, left of the fan | 6 × 9 array at a pitch of 3.41 × 4.65 |
| Base above the PCB | — | Base underside at Z 4.0. This sits above the SoC lid (3.71) on a thermal pad (**estimate**). |

### Mounting interfaces

- 2 spring push-pins through the Pi at (0,6) and (58,43). The barbs sit under the Pi PCB, down to Z 0.8.
- The fan cable runs to the Pi fan header at about (63, 48). The JST-SH 4-pin plug reaches X 64.7.

### Keep-outs and airflow

- **Intake**: from **above**, through the fan's top face (Z 13.25–14.4). In the stack, the HAT underside is at Z 17.336, which leaves only **≈2.9–4 mm** of plenum under the HAT. The intake must be fed **from the sides** of this gap, so keep the sides of the 17.3 mm layer open.
- **Exhaust**: sideways out of the fin field toward **−X / −Y** (the GPIO and USB-C corner, the left edge of the board). Keep **≥10 mm free** in front of the exhaust (procurement §2.3).
- **Vents**: R9 forbids upward vents. Route the exhaust downward or sideways through the housing wall.
- **Mating space**: the fan plug needs about 5 mm above it to unplug.

### Uncertainties

- Fin size, fin pitch and the base-plate outline (including its diagonal cut) were scaled from the drawing.
- The thermal-pad thickness, and so the base Z of 4.0, is an estimate. Only the 13.70 overall height is dimensioned.
- The cable route is nominal.

---


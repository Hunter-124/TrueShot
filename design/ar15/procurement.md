# TrueShot: Procurement

Status: **draft for orchestrator review**, 2026-12-02. Works from [brief.md](brief.md). Units mm, g, USD.
Every dimension cites its source. **ESTIMATE** marks a number derived by reasoning instead of read from a primary source.
Vendor files are in `reference/vendor/<part>/` (§13). CAD modelling is not done here.

---

## 1. Summary

| # | Function (req) | Pick | MPN / SKU | Vendor URL | Unit USD | Qty |
|---|---|---|---|---|---:|---:|
| 1a | SBC (R1) | Raspberry Pi 5, 4 GB | Raspberry Pi 5 4GB (distributor SKU not verified) | https://www.raspberrypi.com/products/raspberry-pi-5/ | 110.00 | 1 |
| 1b | AI accelerator (R1) | Raspberry Pi AI HAT+ **26 TOPS** (Hailo-8) | AI HAT+ 26 TOPS | https://www.raspberrypi.com/products/ai-hat/ | 110.00 | 1 |
| 10 | Cooling (R9) | Raspberry Pi Active Cooler for Pi 5 | Active Cooler | https://www.raspberrypi.com/products/active-cooler/ | 5 (ESTIMATE, list price not in brief) | 1 |
| 2 | Camera (R2) | Raspberry Pi Global Shutter Camera (IMX296, colour) | GS Camera | https://www.raspberrypi.com/products/raspberry-pi-global-shutter-camera/ | 50.00 | 1 |
| 2b | Camera cable | Raspberry Pi camera cable Standard–Mini 200 mm (15-way to 22-way) | Camera Cable Std–Mini 200 | https://www.raspberrypi.com/products/camera-cable/ | ~1–3 (ESTIMATE) | 1 |
| 3 | Varifocal lens (R3) | 2.8–12 mm F1.4 CS-mount, 1/2.7" | Chuangwei CW-VM2812-3MP (Pimoroni CAM012) | https://shop.pimoroni.com/products/wide-angle-2-8-12mm-lens-for-the-raspberry-pi-high-quality-camera | ~16 (£12.50) | 1 |
| 4a | Front window + filter thread (R4) | 37 mm clear/UV protective filter, bonded into housing nose | any 37 mm UV/clear (e.g. Tiffen 37UVP) | major camera retailers (B&H/Adorama) | ~10 (ESTIMATE) | 1 |
| 4b | ND filter (R4) | 37 mm ND 0.9 (ND8), screw-in | Tiffen 37ND9 | https://www.adorama.com/tf37nd8x.html | 16.69 | 1 |
| 5 | Power switch (R5) | NKK S1AL locking-lever toggle, SPST, IP67 panel seal | S1AL (+ AT503M face nut, AT537 O-ring) | https://www.digikey.com/en/products/detail/nkk-switches/S1AL/1006963 | 20.19 | 1 |
| 6 | Indicator LED (R6) | APEM Q8 8 mm IP67, red/green(/yellow), black-chrome flush bezel | Q8F7BZZRYG02E | https://www.digikey.com/en/products/detail/apem-inc/Q8F7BZZRYG02E/4376561 | 14.04 | 1 |
| 7a | Power connector, battery pod (R7) | Switchcraft EN3 panel, female, 3 × #16 | EN3P3F16X (see note) | https://www.switchcraft.com/ (EN3 series) | ~8 | 1 |
| 7b | Power connector, sensor module | Switchcraft EN3 panel, male, 3 × #16 | EN3P3M16X (see note) | as above | ~8 | 1 |
| 7c | Power jumper plugs | EN3 cord male 3 × #16 (pod end) + cord female 3 × #16 (module end) | EN3C3M16X + EN3C3F16X | as above | ~14 each | 1+1 |
| 7d | Umbilical connector, sensor module | Switchcraft EN3 panel, female, 6 × #20 | EN3P6FX | https://www.digikey.com/en/products/detail/switchcraft-inc/EN3P6FX/2080471 | 25.20 | 1 |
| 7e | Umbilical cable plug | EN3 cord male 6 × #20 | EN3C6MX | https://www.digikey.com/en/products/detail/switchcraft-inc/EN3C6MX/2080463 | 18.54 | 1 |
| 8a | Cells (R8) | Molicel INR21700-P45B, 2S1P | INR21700-P45B | https://www.molicel.com/inr21700-p45b/ | ~6–9 | 2 |
| 8b | Pack protection | Tenergy 2S PCM, 10 A working, 22 A trip, NTC | Tenergy P/N 32175 | https://power.tenergy.com/protection-circuit-module-pcb-for-7-2v-7-4v-2s-li-ion-battery-pack-working-10a-cutoff-22a-ntc | 22.99 | 1 |
| 8c | 5 V rail (Pi stack) | Pololu D36V50F5, 5 V 5.5 A step-down | Pololu #4091 | https://www.pololu.com/product/4091 | 44.95 | 1 |
| 8d | 6 V servo rail | Pololu S13V25F6, 6 V buck-boost | Pololu #4981 | https://www.pololu.com/product/4981 | 18.95 | 1 |
| 9 | IMU (R10) | Adafruit BNO085 9-DoF breakout, STEMMA QT | Adafruit 4754 | https://www.adafruit.com/product/4754 | 29.50 | 1 |

**Total ≈ $570** (prices are list or distributor snapshots; check live before ordering).
**Budget variant ≈ $480**: Pi 5 2 GB ($77.50), AI HAT+ 13 TOPS (Hailo-8L, $70; still meets R1 on Hailo's own Pi 5 figure, §2), Pololu D24V50F5 for the 5 V rail. The $400 target is not reachable without giving up the sealed EN3 connectors or R1 margin. I recommend the full build: R1 is the priority, and the connectors are about $95 of the total.

EN3 note: the Switchcraft EN3P_F / EN3P_M / EN3C_F drawings confirm that the **3 × #16 (13 A)** insert exists for female panel, male panel and cord connectors. The 3-pin MPNs above are built from the ordering code on those drawings (`EN3` + `P/C` + `3` + `F/M` + `16`), by analogy with the distributor-listed 2-pin parts EN3P2F16X and EN3C2M16X. **Confirm the exact 3-pin part numbers at DigiKey/Mouser before ordering.** Fallback: the 2-pin parts (EN3P2F16X, EN3P2M16X, EN3C2M16X, EN3C2F16X), with in-pod charging moved to a separate balance port (§9.4).

---

## 2. SBC + AI accelerator (R1)

### 2.1 Decision: Raspberry Pi 5 + AI HAT+ 26 TOPS (Hailo-8)

| Criterion | **Pi 5 + AI HAT+ 26T (pick)** | Pi 5 + AI HAT+ 13T (Hailo-8L) | Jetson Orin Nano Super dev kit | RK3588 SBC (Radxa Rock 5 / Orange Pi 5) |
|---|---|---|---|---|
| Published YOLO figure | Hailo-8: yolov8s 640×640 **491 FPS** (PCIe Gen3 x4 host) [1] | Pi 5 + Hailo-8L: yolov8s 640×640 **127.85 FPS** (batch 8, PCIe Gen3, Hailo staff) [2] | none on NVIDIA page [3] | yolov8s **38.6 FPS**, yolov8n 76.3 FPS, single NPU core, inference only [4] |
| Meets ≥60 FPS @640 | yes, ~2× the Hailo-8L figure | yes, 2.1× margin | yes (67 TOPS) [3] | only yolov8n |
| Power | Hailo-8 typ **2.5 W** [5] + Pi 5 (800 mA typical bare-board [6]) | lower than Hailo-8 | **7–25 W** [3] | ~8–12 W (ESTIMATE) |
| Size | 85 × 56 Pi + 65 × 56.5 HAT, stacked [7][8] | same | 100 × 79 × 21 [9] | 100 × 72 class (ESTIMATE) |
| Camera | 2 × 4-lane MIPI, native GS camera support in libcamera/rpicam [7] | same | CSI, but no official Pi GS camera driver (unverified) | vendor MIPI cameras, weak Pi-camera support |
| Price | 110 + 110 | 110 + 70 | 249 [9] | ~130–200 (ESTIMATE) |
| Free official CAD | Pi 5 STEP (official), HAT/cooler/camera drawings | same | dev-kit STEP needs an NVIDIA developer login (not tried) | varies |

**Why it wins:** it meets R1 with large margin at about 1/3 of the Jetson's power budget. The Pi 5 STEP is official and free, and the GS camera / ISP / Hailo pipeline is first-party (rpicam-apps runs Hailo post-processing natively [8]). The AI HAT+ auto-switches the Pi 5 to PCIe Gen 3 [10].
Hailo-8 over Hailo-8L: the 127.85 FPS Hailo-8L figure is batch-8 raw throughput. At batch 1, with camera ISP, letterboxing and NMS in the loop, the margin narrows. Hailo-8 keeps ≥60 FPS for yolov8s/yolo11s-class models with headroom, for $40.

**Lost:**
- **Jetson Orin Nano Super:** 7–25 W needs roughly double the battery. Larger board, more expensive. Uncertain support for the GS camera.
- **RK3588:** yolov8s is only 38.6 FPS per core (inference only), so it fails R1 for anything beyond nano models.
- **AI HAT+ 2 (Hailo-10H, 40 TOPS, 8 GB on-board RAM) [11]:** its extra capability targets LLM/VLM work, which we don't need. It also needs its own heatsink. Brief saved for reference.

### 2.2 Raspberry Pi 5 mechanical data [7]
Datum: board bottom-left corner (USB-C edge = bottom, GPIO edge = top), +x along the 85 edge toward USB/Ethernet.
- Board 85 × 56, PCB 1.6 (ESTIMATE, standard).
- 4 × mounting holes **Ø2.7** (M2.5): centres (3.5, 3.5), (61.5, 3.5), (3.5, 52.5), (61.5, 52.5). Pattern **58 × 49**.
- USB/Ethernet stack on the +x edge overhangs the board edge by **3** [7].
- Bottom-edge connectors (centre x from left edge): USB-C power **11.2**, micro-HDMI0 **25.8**, micro-HDMI1 **39.2** [7].
- Ethernet centre 10.2 from the bottom edge; USB pairs at 29.1 / 47 [7].
- Two 22-way FPC camera/display connectors sit between the HDMI ports and the Ethernet jack. The PCIe FPC is on the left edge. GPIO 2×20 is along the top edge. Take exact positions from the official STEP.
- Max component heights above PCB (profile view): 3.2 USB-C, 3.4 / 4.4 HDMI, 4.1. Ethernet/USB stack is about 16 (ESTIMATE from drawing proportion; read from the STEP).
- Power: 5 V / 5 A via USB-C PD, or 5 V into GPIO pins 2/4 [6]. Without a PD source the Pi limits downstream USB to 600 mA [6]. That is fine here (no USB loads).
- Official STEP: `reference/vendor/rpi5/step/rpi-5b_no_graphics.step`.

### 2.3 AI HAT+ mechanical data [8]
Datum: same orientation as the Pi (the HAT overlays the Pi, holes coincident).
- Board **65 × 56.5**. Holes coincide with the Pi's 58 × 49 pattern, 3.5 from the left and bottom edges [8].
- Notch for the PCIe FFC on the left edge: 18 long, starting 17.5 below the top edge, 5 deep. FFC connector beside it.
- Cut-out at the bottom-right: 10 wide × 16 tall, between x = 47.5 and 57.5, leaving a 7.5 tab carrying the hole.
- Hailo-8 package **17 × 17** near board centre. Its left edge is level with the GPIO header's left third [8].
- Supplied with a **16 mm stacking header**, spacers and screws, so it fits over the Active Cooler [8].
  - HAT PCB underside ≈ **16 above the Pi PCB top** (ESTIMATE from the 16 mm header; measure on receipt).
  - Stack height, Pi PCB bottom to Hailo lid: ≈ 1.6 + 16 + 1.6 + ~2 ≈ **21–22** (ESTIMATE). Underside parts (microSD etc.) add ≈ 2.
- Operating ambient 0–50 °C [8].
- The Hailo-8 ships bare (no lid heatsink). Provide airflow over it (§11).

---

## 3. Camera (R2): Raspberry Pi Global Shutter Camera

Source: product brief + mechanical drawing [12][13]; camera docs [14].
- Sensor **Sony IMX296LQR-C, colour**, 1456 × 1088, 3.45 µm pixels, **1/2.9" (6.3 mm diag)**, global shutter. **1456 × 1088 p60** [14].
  - Active area 5.02 × 3.75 mm (computed: 1456 × 3.45 µm and 1088 × 3.45 µm).
- Mount: **CS** (C via the supplied C-CS adapter). Back focus adjustable **12.5–22.4** via the knurled mount ring with locking screw [12].
- Form factor 38 × 38 × 19.8 (29.5 with adapter and dust cap). Mass **34 g** (41 g with adapter and cap) [12].
- PCB **38 × 38**. **4 × Ø2.5** holes, **4** in from each edge, so a **30 × 30** square centred on the optical axis [13]. Datum: optical axis = board centre; holes at (±15, ±15).
- Lens mount: knurled back-focus ring **Ø36**, mount body Ø30.75, clear bore Ø22.4 [13].
- The **13.97**-wide feature on the drawings is the **tripod mount block**, not an FPC tab (correction after reference modelling; see refs_optics.md). The 15-way FFC connector sits on the board's -Y edge (camera frame) and the cable exits along the board plane. Allow ≥ 10 for the FFC bend (ESTIMATE).
- Side view [13]: overall depth front-of-mount to back cover **25.07**; rear cover **39.5 × 39.5**. Rear cover has 4 × Ø5.99 corner recesses on a 30 pitch and 2 × Ø2.5 screws. 1/4"-20 tripod thread [12].
  - Other stack dims on the drawing: 1.2 / 5.8 / 5.02 / 10.35 / 1.4 / 6.49 / 7.62 / 12.04. Use the drawing PDF directly.
- Pi 5 needs the **Standard–Mini** cable (15-way camera to 22-way Pi 5 FPC) [14][15]. 200 / 300 / 500 mm lengths exist [15].
- No official STEP: model from the drawing.

**Alternates:**
- **Raspberry Pi HQ Camera (IMX477):** same 38 × 38 board and C/CS mount. Rolling shutter, 1/2.3", 1332 × 990 p120 / 2028 × 1080 p50 [14]. Lost: rolling shutter skews under recoil and fast motion.
- **Camera Module 3 (IMX708):** fixed lens, so it fails R3 [14].

---

## 4. Varifocal lens (R3): 2.8–12 mm CS-mount, 1/2.7"

**Pick: Chuangwei CW-VM2812-3MP** (sold by Pimoroni as CAM012, "Adjustable wide angle lens", £12.50; also The Pi Hut). Datasheet [16]:
- 2.8–12 mm, **F1.4**, **CS mount**, image format **1/2.7"** (covers the 1/2.9" IMX296). 3 MP rating.
- Manual zoom, focus and iris, each with a thumb-screw lock. MOD 0.2 m. −20 to +80 °C.
- Horizontal FOV **93°–28.7°** (on 1/2.7").
- Dimensions [16]:
  - Body **Ø30**, max ring **Ø31.6**, rear mount Ø29, thread **1"-32 (CS)**.
  - Overall length **38.9**, including the **4** thread length.
  - Steps from the rear: 4 thread, 11.8, 20.8, 38.9. The rear ring zone (to 11.8) is iris/focus; the zoom ring sits mid-body.
- Two thumb-screw levers protrude radially (drawn, not dimensioned). Allow **Ø50 sweep / 6 radial** keep-out (ESTIMATE). The levers must stay reachable (brief §3.1): put them on the side or bottom access window.
- Length vs zoom: the datasheet gives one length. CCTV varifocals of this type do not extend externally (ESTIMATE; confirm on receipt).
- Mass **53 g**. **No front filter thread** (none on the drawing).
- Placement: thread 4 engages the camera's CS mount. The lens body projects **34.9 in front of the mount face** (38.9 − 4).

**Field of view on the IMX296 (pinhole, ESTIMATE):**
| | f = 2.8 (wide) | f = 12 (tele) |
|---|---|---|
| HFOV | 83.7° | 23.8° |
| VFOV | 67.7° | 17.8° |

The datasheet's 93° on a 1/2.7" sensor implies about 6% barrel distortion. **For the barrel / handguard / flash-hider clearance frustum use 90° H × 72° V at the wide end**, apex at the lens front.

**Alternate: Arducam C20280M12** 2.8–12 mm C-mount (with C-CS adapter). Φ44.5 × 58.5, 140 g, F1.6 [17]. Lost: 2.6× the mass and 50% longer. Arducam's site blocks automated access, so no data could be verified there.
**Not available:** Kurokesu L169/L059 2.8–12 CS (1/2.7", 70–80 g) are out of stock / production paused [18].

---

## 5. ND filter (R4) — housing-integrated 37 mm filter thread

No compact 1/2.7" CS varifocal I could find has a filter thread (Pimoroni/Chuangwei, Tamron 13VM, Kurokesu and Sanyo listings all show none).

**Solution:** the sensor-module nose carries a **37 mm × 0.75 filter thread** made from a real metal part.
- A **37 mm clear/UV protective filter** has its male thread bonded (epoxy) or clamped (printed retaining ring) into the printed nose, directly in front of the lens front.
- It is a sealed front window that keeps debris out.
- Its female 37 mm front thread takes any standard **37 mm ND** filter, which is swappable without tools.

Parts:
- Nose window: any 37 mm clear/UV filter (e.g. Tiffen 37UVP). Mass ≈ 10 g; frame ≈ Ø39–40 OD × 5 thick (ESTIMATE, typical filter ring).
- **ND primary: Tiffen 37ND9** (ND 0.9 = ND8, 3 stops), $16.69 at Adorama [19]. Mass reported ~40 g including packaging (secondary listing). Treat the filter itself as ≈ 8 g (ESTIMATE).
- ND for bright sun: 37 mm ND 1.8 (ND64) of any brand, e.g. B+W 37 mm 806 / Hoya ND64.
- **Avoid variable ND at the wide end:** crossed-polariser VNDs show an "X" pattern beyond ~60–70° FOV. K&F 37 mm ND2-400 (7.0 thick, $18.59 [20]) is fine at mid/tele zoom only.

Design rules for the nose:
- Inner clear aperture ≥ Ø32 so it does not vignette the 93° wide end.
- Window glass ≤ 3 in front of the lens front face (ESTIMATE; check with the frustum).
- Filter stack OD ≈ Ø40. Allow Ø44 for gloved grip.

---

## 6. Power switch (R5): NKK S1AL

Source: NKK S-series datasheet p.A104–A105 [21]; NKK hardware catalogue p.8-01 [22].
- SPST on-off, **locking lever** (pull to move, locked in both positions). This guards against accidental actuation without a separate cover, and the lever stays glove-operable.
- **20 A @ 30 V DC** resistive (15 A @ 125 V AC). ≥ 25,000 electrical operations.
- **IP67 panel seal** (front).
- It is wired in series with the battery + feed **before both DC-DC converters**, so it physically cuts servo power (R5 interlock).
- Bushing thread **M12 × 1**. Panel cutout **Ø12.2 with a flat at 11.2** (anti-rotation). Panel ≤ **4.0** thick.
- Lever 23.5 / 26.4 (drawing), tip Ø7.4–7.8. About **22 protrudes** in front of a 3 mm wall (ESTIMATE).
- Depth behind panel: body 18.0 × 30.0 × **23.7** + 5.7 solder lugs ≈ **29.4**. Lugs have Ø2.4 holes.
- Hardware: **AT503M** hex face nut, 14.0 A/F × 2.4; lockwasher; **AT537** O-ring. Torque 2.94 N·m with two nuts.
- Mass not published.
- Price $20.19 (DigiKey); ~22-week factory lead time, distributor stock in the hundreds.

**Alternate: NKK S1AW + APEM CSG25KS2 flip guard** (guard 17 × 43 footprint, 22 tall closed / 54 open; data from a distributor mirror). Lost: bigger snag, and fit of the guard's keyway to the NKK flat is unverified.
**Rejected:** APEM 5000 (4 A @ 30 V DC), NKK M2012 (3–4 A DC), IP67 latching push-buttons (2–3 A DC).

---

## 7. Indicator LED (R6): APEM Q8F7BZZRYG02E

Source: APEM Q8 datasheet (Farnell copy) [23].
- 8 mm IP67 indicator, black-chrome **flush** bezel. Red + green with **common cathode**; both on = yellow.
- No internal resistor: drive from Pi GPIO (3.3 V) via series resistors.
  - Vf 2.0 V red / 2.2 V green, If ≤ 20 mA.
  - Suggested 3.3 V: 68 Ω red (≈ 19 mA), 56 Ω green (≈ 20 mA).
  - For more brightness, drive through a transistor from 5 V.
- States: green = power, yellow = armed, red = fault.
- Cutout **Ø8.0 (+0.15/−0)**, thread **M8 × 0.75**, nut 10.0 A/F × 2.0. Panel ≤ 7. Torque 20–25 cN·m.
- Bezel **Ø9.5**, **1.0** proud of the panel. Total length 17.6, so ≈ **16.6 behind the panel** plus wire bend radius.
- Wires 200 mm, 24 AWG UL1061.
- Brightness flush 15/10/6 mcd (R/G/Y). If too dim in daylight, use the recessed-bezel code **Q8R7BZZRYG02E** (60/15/13 mcd, 3.0 proud). That MPN is built from the ordering code and not confirmed stocked.
- Price $14.04 (DigiKey, 18-week lead).
- Mount rear-facing (toward the shooter).

**Alternate: APEM Q10 RGB** (10 mm, stainless, IP67, common anode, $44.72). Lost: only 12/24 V internal-resistor versions, so it is dim from 8.4 V and needs transistor drive; 3× the price.
**Rejected:** Dialight 559 (snap-in, no IP rating).

---

## 8. Inter-module connectors (R7): Switchcraft EN3

Source: Switchcraft EN3 bulletin + customer drawings EN3P_F, EN3P_M, EN3C_M, EN3C_F [24].
- Bayonet quarter-turn coupling. IP66/IP68/IP69K, NEMA 6P (series bulletin). Thermoplastic glass-filled shell, gold contacts.
- Life ≥ 300 cycles (drawings). Temperature −40 to +65 °C.
- Current: **13 A per #16 contact** (2/3-pin inserts); **7.5 A per #20** (2–6 pin); 6.5 A for 7/8-pin.

### 8.1 Panel receptacle (all EN3P variants) [24]
- **Rear-mounted:** the connector goes in from inside the housing (moulded gasket on the flange face), and a thermoplastic hex nut goes on the outside.
- Panel cut-out **Ø0.610" (15.49)** with a single D-flat, **0.582" (14.78)** flat to opposite edge.
- Thread **5/8"-27**. Nut torque 8–10 in·lb (max 10).
- Flange **Ø0.812" (20.6)**, inside the housing. Needs a flat land ≥ Ø21 for the gasket.
- Body length **0.827" (21.0)** from flange to front.
- Solder cups project **0.22" (5.6)** behind the flange, so allow ≥ **12** behind the inner wall face for wiring (ESTIMATE).
- Panel thickness ≤ 4.8 (bulletin). Front protrusion ≈ 21 − 5.6 − wall, ≈ **10–11** at a 3 mm wall (ESTIMATE). Nut A/F not stated: model ≈ 22 A/F (ESTIMATE) and measure.

### 8.2 Cord plugs [24]
- Female cord plug: Ø**0.64" (16.3)**, length **1.58" (40.1)**.
- Male cord plug: Ø17.8, 41.8 long, cable OD 4.1–6.7 (standard boot).
- Contacts crimp or solder per drawing (follow the Switchcraft assembly steps).
- Mated length from panel face ≈ 45–50 (ESTIMATE).

### 8.3 Allocation and keying
| Link | Pod / source side | Cable | Module side |
|---|---|---|---|
| **Power** (battery pod → sensor module) | **EN3P3F16X** female panel on pod (live side shrouded) | EN3C3M16X (pod end) – 18 AWG 2-core – **EN3C3F16X** (module end) | **EN3P3M16X** male panel on module |
| **Umbilical** (module → trigger set) | **EN3P6FX** female panel on module rear face | **EN3C6MX** male plug; trigger-set end hard-wired | — |

- Power pinout: 1 = BAT+, 2 = BAT−, 3 = balance mid-tap.
  - Pin 3 is used only for charging. It is **not wired in the jumper**, and has a 1 A polyfuse in the pod (ESTIMATE value).
  - **In-pod charging:** unplug the jumper and plug a charge adapter (EN3C3M16X → XT60 + JST-XH-3) into the pod.
- Umbilical pinout: 1 = SERVO +6 V, 2 = SERVO GND, 3 = PWM, 4 = ARM button, 5 = signal GND, 6 = SERVO GND (paralleled).
- **Keying:**
  - The 3 × #16 and 6 × #20 inserts have different contact layouts, so they cannot mate.
  - The power link has a male receptacle on the module while the umbilical has a female one, so a power plug cannot even engage the umbilical socket.
  - Both shells are the same size: add colour bands (red = power, blue = trigger).
- Current: power peak ≈ 4.6 A at 6.0 V pack (§10) vs 13 A, so **2.8× margin**. Servo stall 2.5 A vs 7.5 A per pin.

**Alternate: Binder 763 M12-A 5-pin, 86 4232 1002 00005** [25] (front-mount PG9, IP67, 4 A / 60 V, Ø21 × 19.5, cutout Ø15.3 or 13.5 across double flats, 2–4.5 wall).
- Could serve the umbilical if a physically different shell is wanted.
- Lost: 4 A, 22 AWG solder cups, ~100 cycles, and it cannot carry the power link.
**Rejected:** M8 (≈ 3–4 A); M12 K/L power codings (bulky); GX12/GX16 aviation (not IP67, no traceable datasheet).

---

## 9. Battery pod (R8)

### 9.1 Cells: 2S1P Molicel INR21700-P45B
Source: Molicel product page [26]. The datasheet INR21700P45B-01 Ver 0.2 was read from a reseller-hosted copy because Molicel gates it behind a form; not saved to vendor/.
- 4.5 Ah typ / 4.35 Ah min, 3.6 V nominal, **45 A** continuous.
- Max **Ø21.55 × 70.15**, **70 g** max.
- Pack: **7.2 V nominal, 8.4 V full, 6.0 V empty**; 32.4 Wh; 140 g of cells.
- Buy from an authorised reseller (IMR Batteries / 18650 Battery Store / Battery Junction), $6–9 each (snapshots). Spot-welded nickel strip, not soldered.

### 9.2 Pod layout (fits brief §3.2)
- Two cells **side by side along X**, single layer.
  - Width 2 × 21.55 = 43.1, plus 2 × 2.5 walls = **48.1** (limit 60).
  - Height above the rail top: 2.0 floor + 21.55 + 2.0 lid = **25.6** (limit 28), leaving 2.4 spare.
  - Nothing may sit on top of the cells.
- Length (ESTIMATE):
  - wall 2.5 + cells 70.2 + end bay 20 (PCM 34 × 16 × 4.5 laid across Y, plus the pin-3 polyfuse) + EN3P3F16X behind-panel depth ≈ 12 + wall 3
  - total ≈ **108**.
- From X = 330 the pod ends at ≈ X = 438, about 5 past the handguard rail end (X ≈ 433). Fine for a cantilevered nose, or start at X = 325 if the orchestrator allows.
- Recoil lug: the clamp sits under the cell bay, so no extra height. Pod mass ≈ 140 cells + 15 electronics + 60–80 print/hardware ≈ **220–240 g** (ESTIMATE).

### 9.3 Protection: Tenergy 2S PCM, P/N 32175 [27]
- 34 × 16 × 4.5. 10 A working, 22 ± 5 A over-current trip.
- Over-charge 4.28 V, over-discharge 2.40 V/cell, 10 kΩ NTC.
- **No balancing:** balance during charging (§9.4).
- Firmware also shuts down at 6.4 V pack (3.2 V/cell), reading pack voltage through a divider and ADC (future electronics detail).

### 9.4 Charging
- **Chosen (COTS):** charge in the pod through the power connector (pin 3 = balance tap) with a charge-adapter lead and any 2S Li-ion **balance charger** (many hobby chargers run from USB-C PD). This meets "rechargeable in the pod" and keeps the pod sealed.
- **USB-C PD in the pod (preferred by R8) is not met with COTS:** I found no reputable small 2S USB-C board with protection and balancing.
  - The proper solution is a small custom board around **TI BQ25887** (5 V USB boost-charge to 2S, integrated cell balancing, up to 2 A) [28].
  - Reserve a 35 × 25 × 6 volume in the pod end bay (ESTIMATE) so it can drop in later.
- Rejected:
  - DFRobot DFR0564: discontinued, no balancing.
  - IP2326 generic modules: no traceable datasheet or vendor.

---

## 10. Power budget and DC-DC

### 10.1 Budget
| Load | Avg W | Peak W | Source |
|---|---:|---:|---|
| Pi 5 (CPU + ISP + pre/post-processing) | 6.0 | 8.0 | ESTIMATE; Pi docs give 800 mA typical bare-board [6], i.e. 4 W idle-active |
| Hailo-8 | 2.5 | 3.0 | typ 2.5 W [5]; peak ESTIMATE |
| GS camera | 0.85 | 0.85 | ESTIMATE (typical IMX296 module) |
| Active Cooler fan + LED + IMU | 0.6 | 0.8 | ESTIMATE |
| **5 V rail** | **9.95** | **12.65** | |
| → at battery (÷ 0.93, D36V50F5 efficiency [29]) | 10.7 | 13.6 | |
| Servo idle / stall at 6 V, via S13V25F6 (÷ 0.8 light, ÷ 0.9 heavy) | 0.75 | 16.7 (2.5 A stall × 6 V) | MG996R stall from brief |
| **Total at battery** | **11.4** (13.7 with 20 % margin) | **≈ 30** | |
| Battery current @ 7.2 V | 1.6–1.9 A | 4.2 A | |
| Battery current @ 6.0 V (empty) | 2.3 A | **5.0 A** | sizes switch, connector, PCM |

**Runtime:** usable energy 32.4 Wh × 0.85 = **27.5 Wh** (cut-off and ageing margin).
- **2.0 h** at 13.7 W, the full inference load with margin.
- **1.0 h** even at 27 W continuous with the servo stalled the whole time, which is unrealistic.
- **Meets R8 (≥ 45 min)** with 2.6× margin. The 2S2P P28A layout (§12) gives 40 Wh if more runtime is ever wanted.

### 10.2 5 V rail: Pololu D36V50F5 (#4091) [29]
- 5.0 V ± 4 %, 5.5 A.
- Dropout ≈ 0.9 V @ 2.5 A / 1.0 V @ 3 A, so it holds regulation down to the 6.0 V pack cut-off at our 2–2.5 A.
- Efficiency ≈ 96 % @ 6 V in / 2 A; ≈ 93–94 % @ 7.4 V (read from curve, ESTIMATE).
- Board **25.4 × 25.4**. **3 × Ø2.18 holes** (M2/#2): two along one edge 21.1 apart, third 21.1 above one of them, each 2.2 from the edges.
- Height 6.1 above PCB + 1.57 PCB + 1.8 below. Mass 7.0 g.
- Pin row: 12 × Ø1.02 on 2.54 pitch along one edge. Official STEP and DXF in vendor/.
- Feed the Pi through GPIO pins 2/4 + GND, or through a short USB-C pigtail, with ≤ 100 mm of 18–20 AWG.
- The Pi expects 5.1 V. At 5.0 V − 4 % there is little headroom, so keep the leads short. Set `PSU_MAX_CURRENT=5000` in the bootloader EEPROM (or `usb_max_current_enable=1`) to stop the "not 5 A" warning and USB limiting; confirm on hardware.

### 10.3 6 V servo rail: Pololu S13V25F6 (#4981) [30]
- Buck-boost 6 V, ≈ 3.3–3.5 A continuous over 6–8.4 V in (curve), 5.1 A current limit, 10–20 mA idle.
- Board **22.9 × 22.9**, **2 × Ø2.18 holes, 18.5 apart, 2.2 from the edges**, 9.7 tall. STEP + DXF in vendor/.
- A buck-boost is required: buck-only D36V50F6 / D36V28F6 need ≥ 6.5 / 6.3 V in and would drop out in the bottom of the pack.
- Stall 2.5 A < 3.3 A continuous.
- Add a 470–1000 µF low-ESR cap at the servo connector for actuation transients, reusing the `cap_1000uf_16v` part.

### 10.4 Topology
- **Pod:** cells → PCM → EN3P3F16X.
- Jumper.
- **Module:** EN3P3M16X → **NKK S1AL** → 7.5 A blade or polyfuse (ESTIMATE value) → split:
  - D36V50F5 → Pi stack
  - S13V25F6 → EN3P6FX pins 1/2/6 → servo
- PWM and ARM go from Pi GPIO to EN3P6FX pins 3/4.

**Alternates:**
- **Pololu D24V50F5** (5 V 5 A, smaller, 3 g, cheaper): needs about 6.2 V in at 5 A, so it drops out sooner. Fallback for the budget build.
- **S18V20F6:** only 2 A.

---

## 11. Cooling (R9): Raspberry Pi Active Cooler [31][32]
- Footprint **63.5 × 42.5**, height **13.7** above the Pi PCB (including the push-pin heads).
- Blower **30 × 30** at the GPIO / USB end. Max 1.09 CFM, 8000 rpm, 5 V PWM + tach from the Pi FAN header.
- Two spring push-pins into dedicated holes on the Pi 5 (on the board diagonal, see drawing).
- Do not remove once fitted. Fits under the AI HAT+ (16 mm header).
- Airflow:
  - The blower pulls from above, which here is under the HAT. It exhausts sideways through the fin field toward the board's GPIO/USB-C corner.
  - The housing needs an **intake on the module side or bottom** feeding the gap between Pi and HAT, and an **exhaust grille on the side/bottom** beside the fin block (R9: no upward vents).
  - The air passing over the HAT's Hailo-8 is the only cooling for it. Add a 14 × 14 × 6 stick-on aluminium heatsink on the Hailo-8 lid if testing shows throttling (ESTIMATE; the AI HAT+ 26T has no official heatsink).
- Keep-out: 10 mm free in front of the cooler's side exhaust.

---

## 12. IMU (R10): Adafruit BNO085, #4754
- **25.6 × 22.7 × 4.6**, 2.5 g. On-chip sensor fusion (rotation vector, game rotation vector), I²C/SPI/UART.
- **4 × Ø2.5 holes on a 20.32 × 17.78 rectangle, 2.54 in from the edges**. 2 × STEMMA QT (JST-SH 4-pin).
- $29.50. Official STEP (Adafruit_CAD_Parts) in vendor/.
- Mount it on the same rigid bracket as the camera (R10). Use M2.5 screws into heat-set inserts.

**Alternate: Adafruit ISM330DHCX #4502** (25.4 × 17.8, 2 × Ø2.5 holes 20.32 apart, $19.95). Raw 6-axis data, better gyro bias stability but no fusion. ICM-42688-P breakouts not evaluated.

---

## 13. Alternates that lost (consolidated)
| Function | Alternate | Why it lost |
|---|---|---|
| Compute | Jetson Orin Nano Super ($249, 67 TOPS) | 7–25 W, bigger board, GS camera support unclear, CAD behind login |
| Compute | RK3588 SBC | yolov8s 38.6 FPS/core, fails R1 |
| Compute | AI HAT+ 13 TOPS | meets R1 (127.85 FPS yolov8s batch 8) but small margin at batch 1 with full pipeline; budget option |
| Compute | AI HAT+ 2 (Hailo-10H) | LLM-oriented, needs its own heatsink, no YOLO gain we need |
| Camera | Pi HQ Camera | rolling shutter |
| Camera | Camera Module 3 | fixed lens |
| Lens | Arducam C20280M12 (C-mount 2.8–12) | 140 g, Ø44.5 × 58.5 |
| Lens | Kurokesu L169/L059 | out of stock / paused |
| ND | Variable ND | X-artefact at wide angle |
| Switch | NKK S1AW + APEM CSG25KS2 guard | bigger, guard fit unverified |
| LED | APEM Q10 RGB | 12/24 V-only versions, 3× cost |
| Connectors | Binder M12-A | 4 A, can't carry power |
| Connectors | GX12/16 | not sealed / no datasheet |
| Cells | 2S1P P28A | 17 Wh, too little margin at peak |
| Cells | 2S2P P28A | 40 Wh but 184 g and more welding |
| Charger | DFR0564 / IP2326 boards | discontinued / untraceable |
| 5 V | D24V50F5 | earlier dropout |
| 6 V | D36V50F6 / D36V28F6 | buck-only, drop out below 6.3–6.5 V |

---

## 14. Downloaded files (`reference/vendor/`)
Parts that were considered but not chosen are filed under `reference/vendor/_alternates/`.
All files come from official manufacturer sites or major distributors. Nothing was executed. The one zip was extracted with `python -I` inside its own folder.

| Local path | Source URL | Type |
|---|---|---|
| `rpi5/raspberry-pi-5-product-brief.pdf` | https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-product-brief.pdf | brief |
| `rpi5/raspberry-pi-5-mechanical-drawing.pdf` | https://datasheets.raspberrypi.com/rpi5/raspberry-pi-5-mechanical-drawing.pdf | drawing |
| `rpi5/rpi-5_3D_STEP_no_graphics.zip` → `rpi5/step/rpi-5b_no_graphics.step` (+ LICENSE.txt) | https://pip-assets.raspberrypi.com/categories/892-raspberry-pi-5/documents/RP-010083-CA-1-rpi-5%203D%20STEP%20-%20No%20Graphics%20small%20file.zip | **official STEP** |
| `rpi_ai_hat_plus/raspberry-pi-ai-hat-plus-product-brief.pdf` | https://datasheets.raspberrypi.com/ai-hat-plus/raspberry-pi-ai-hat-plus-product-brief.pdf | brief + drawing |
| `rpi_ai_hat_plus/aihat-plus-mechanical.png` | https://www.raspberrypi.com/documentation/accessories/images/aihat-plus-mechanical.png | drawing |
| `_alternates/rpi_ai_hat_plus_2/raspberry-pi-ai-hat-plus-2-product-brief.pdf` | https://pip-assets.raspberrypi.com/categories/1319-raspberry-pi-ai-hat-2/documents/RP-009655-MM-6-raspberry-pi-ai-hat-plus-2-product-brief.pdf | brief (alternate) |
| `rpi_gs_camera/gs-camera-product-brief.pdf` | https://datasheets.raspberrypi.com/gs-camera/gs-camera-product-brief.pdf | brief + drawing |
| `rpi_gs_camera/gs-camera-mechanical-drawing.pdf` | https://datasheets.raspberrypi.com/gs-camera/gs-camera-mechanical-drawing.pdf | drawing |
| `rpi5_active_cooler/raspberry-pi-active-cooler-product-brief.pdf` | https://datasheets.raspberrypi.com/cooling/raspberry-pi-active-cooler-product-brief.pdf | brief |
| `rpi5_active_cooler/raspberry-pi-active-cooler-mechanical-drawing.pdf` | https://pip-assets.raspberrypi.com/categories/993-raspberry-pi-active-cooler/documents/RP-008187-DS-1-raspberry-pi-active-cooler-mechanical-drawing.pdf | drawing |
| `lens_cs_2p8-12_cw-vm2812-3mp/CW-VM2812-3MP.pdf` | https://cdn.shopify.com/s/files/1/0174/1800/files/CW-VM2812-3MP.pdf (linked from the Pimoroni product page) | datasheet + drawing |
| `nkk_s_toggle/nkk_stoggleslowcap.pdf` | https://www.nkkswitches.com/pdf/stoggleslowcap.pdf | datasheet |
| `nkk_hardware_accessories/nkk_hardware_accessories.pdf` | https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/2573/Hardware%20%26%20Accessories.pdf | hardware catalogue |
| `apem_q8_multicolour/indicators_serie_Q8.pdf` | https://www.farnell.com/datasheets/2236501.pdf | datasheet |
| `_alternates/apem_q10_rgb/APEM_LED_INDICATOR_SELECTION_GUIDE.pdf` | https://www.apem.com/api/asset/en/3vN8o3SQaNky2Wdo4RW72o/LED_INDICATOR_SELECTION_GUIDE.pdf | overview (alternate) |
| `switchcraft_en3_series/switchcraft_en3_npb.pdf` | https://www.switchcraft.com/assets/1/27/switchcraft_en3_npb.pdf | series bulletin |
| `switchcraft_en3_series/en3p_f_cd.pdf` | https://www.switchcraft.com/assets/1/24/en3p_f_cd.pdf | drawing, female panel |
| `switchcraft_en3_series/en3p_m_cd.pdf` | https://www.switchcraft.com/assets/1/24/en3p_m_cd.pdf | drawing, male panel |
| `switchcraft_en3_series/en3c_m_cd.pdf` | https://www.switchcraft.com/assets/1/24/en3c_m_cd.pdf | drawing, male cord |
| `switchcraft_en3_series/en3c_f_cd.pdf` | https://www.switchcraft.com/assets/1/24/en3c_f_cd.pdf | drawing, female cord |
| `_alternates/binder_m12a_5pin_86-4232-1002-00005/datasheet_86-4232-1002-00005.pdf` | https://www.binder-connector.com/uk/products/datasheet-86-4232-1002-00005-m12-a-female-panel-mount-connector-contacts-5-unshielded-solder-ip67-ul-pg-9.pdf | datasheet (alternate) |
| `pololu_d36v50f5/d36v50fx-step-down-voltage-regulator-dimensions.pdf` | https://www.pololu.com/file/0J1732 | drawing |
| `pololu_d36v50f5/d36v50fx-step-down-voltage-regulator.step` | https://www.pololu.com/file/0J1733 | **official STEP** |
| `pololu_d36v50f5/reg24d-drill.dxf` | https://www.pololu.com/file/0J1734 | drill DXF |
| `pololu_d36v50f5/eff.png`, `dropout.png`, `maxcur.png` | https://a.pololu-files.com/picture/0J10746, 0J10753, 0J10751 | curves |
| `pololu_s13v25f6/step-up-step-down-voltage-regulator-s13v25fx-dimensions.pdf` | https://www.pololu.com/file/0J1959 | drawing |
| `pololu_s13v25f6/step-up-step-down-voltage-regulator-s13v25fx.step` | https://www.pololu.com/file/0J1960 | **official STEP** |
| `pololu_s13v25f6/reg29b-drill.dxf` | https://www.pololu.com/file/0J1958 | drill DXF |
| `pololu_s13v25f6/eff.png`, `maxcur.png` | https://a.pololu-files.com/picture/0J12089, 0J12094 | curves |
| `_alternates/pololu_d24v50f5/*` (dimensions PDF, STEP, reg15d01-drill.dxf) | https://www.pololu.com/file/0J1436, 0J1437, 0J1026 | alternate |
| `adafruit_bno085/4754_BNO085_STEMMA_QT.step` (+ .jpg) | https://raw.githubusercontent.com/adafruit/Adafruit_CAD_Parts/main/4754%20BNO085%20STEMMA%20QT/ | **official STEP** |
| `_alternates/adafruit_ism330dhcx/4502_6DoF_IMU.step` (+ .jpg) | https://raw.githubusercontent.com/adafruit/Adafruit_CAD_Parts/main/4502%206DoF%20IMU/ | STEP (alternate) |
| `_alternates/ti_bq25887/bq25887.pdf` | https://www.ti.com/lit/ds/symlink/bq25887.pdf | datasheet (future USB-C charger) |

**CAD status for the reference-modelling stage (R12):**
- **Official STEP available:** Raspberry Pi 5, Pololu D36V50F5, Pololu S13V25F6, Adafruit BNO085.
- **Model from the drawings in vendor/:** AI HAT+, GS camera, Active Cooler, CW-VM2812 lens, Switchcraft EN3 receptacles and plugs, NKK S1AL, APEM Q8.
  - Switchcraft and NKK offer no free STEP. APEM and Binder STEPs are behind browser-only or verification gates, so they were skipped.
- **Model from the datasheet table:** Molicel P45B (Ø21.55 × 70.15 cylinder), Tenergy PCM (34 × 16 × 4.5 block), 37 mm filters (ESTIMATE rings, measure on receipt).

---

## 15a. Errata from reference modelling (supersedes figures above)

Found while modelling the parts; see `refs_power.md` and `refs_optics.md`. Where these disagree with the sections above, these win.

| Item | Was | Corrected | Source |
|---|---|---|---|
| EN3 receptacle thread | 5/8"-27 (Ø15.875) | Cannot pass the Ø15.49 cutout; modelled Ø15.3. **Measure a real part with calipers before cutting panels.** | Switchcraft drawing |
| EN3 panel nut | ~22 A/F | 20.6 A/F | Switchcraft drawing |
| EN3 mated plug | — | Plug boot ends 43.5 beyond the panel outer face; reserve ~75 for cable bend | refs_power.md |
| NKK S1AL depth behind panel | 29.4 | 28.7; max panel 4.0 | NKK datasheet |
| APEM Q8 depth behind panel | 16.6 | 17.6; max panel ~6.25 | APEM Q8 datasheet |
| 2S1P pack height | 21.55 | 23.55 including wrap | refs_power.md |
| GS camera 13.97 feature | "FPC tab" | Tripod mount block | refs_optics.md |
| BNO085 board | 25.6 × 22.7 | 25.40 × 22.86 | Adafruit STEP |
| Lens flange | 12.5 above sensor | Design nominal Z = 13.5 in camera frame, ±2 float | refs_optics.md (orchestrator ruling) |

**Pod height impact:** a 23.55 pack plus a 2 mm floor and a 2 mm lid gives 27.55 above the rail, only 0.45 under the 28 limit. The pod designer may:
- use thinner walls over the cells, or
- set the cell axis along X with a recessed floor between the rail clamp jaws.

## 15. Open risks / actions
1. **EN3 3-pin MPNs** (EN3P3F16X / EN3P3M16X / EN3C3M16X / EN3C3F16X) are derived from the ordering code. Confirm with the distributor. Fallback: 2-pin parts plus a separate balance port.
2. **Lead times:** NKK S1AL ~22 wk factory, APEM Q8 ~18 wk, EN3P6FX ~14 wk (when distributor stock runs out). Order early, or accept an S1AW + guard / alternate LED.
3. **Lens availability:** the CW-VM2812 is a generic CCTV lens from hobby distributors. Buy two. Verify on receipt that the external length is constant with zoom and that it covers the IMX296 at 2.8 mm without vignetting.
4. **ND / window vignetting at 2.8 mm:** prototype the nose (print and test) before freezing.
5. **Hailo-8 thermal in an enclosed module:** add a heatsink if `hailortcli` reports throttling. Ambient limit is 50 °C (HAT) [8].
6. **5.0 V vs 5.1 V Pi supply:** verify no under-voltage flags under load with the chosen leads.
7. **USB-C PD in the pod (R8 preference)** is deferred to a custom BQ25887 board. The pod charges through the power connector with a balance charger.
8. **Pod length ≈ 108** runs ≈ 5 past the handguard rail end if started at X = 330. Orchestrator to accept, or shift.
9. Prices are snapshots, several from search results because distributors blocked automated access. Re-check before ordering.

---

## References
1. Hailo Model Zoo, HAILO8 object detection table — https://github.com/hailo-ai/hailo_model_zoo/blob/master/docs/public_models/HAILO8/HAILO8_object_detection.rst
2. Hailo Community, "Raspberry Pi 5 with Hailo-8L expected performance" (Hailo staff table) — https://community.hailo.ai/t/raspberry-pi-5-with-hailo-8l-expected-performance/746
3. NVIDIA Jetson Orin Nano Super dev kit page — https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/jetson-orin/nano-super-developer-kit/
4. Rockchip rknn_model_zoo benchmark (RK3588 single core) — https://github.com/airockchip/rknn_model_zoo
5. Hailo-8 product page ("typical power consumption of 2.5W") — https://hailo.ai/products/ai-accelerators/hailo-8-ai-accelerator/
6. Raspberry Pi computer hardware docs, power supply table — https://www.raspberrypi.com/documentation/computers/raspberry-pi.html
7. Raspberry Pi 5 product brief (Nov 2026) + mechanical drawing — vendor/rpi5/ (URLs in §14)
8. Raspberry Pi AI HAT+ product brief (Oct 2024) + docs — vendor/rpi_ai_hat_plus/; https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html
9. SparkFun Jetson Orin Nano Super dev kit listing (100 × 79 × 21, $249) — https://www.sparkfun.com/nvidia-jetson-orin-nano-developer-kit.html ; NVIDIA blog ($249) — https://blogs.nvidia.com/blog/jetson-generative-ai-supercomputer
10. Raspberry Pi news, AI HAT+ launch — https://www.raspberrypi.com/news/raspberry-pi-ai-hat/
11. AI HAT+ 2 docs — https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html
12. GS camera product brief — vendor/rpi_gs_camera/ ; price: https://www.raspberrypi.com/news/new-raspberry-pi-global-shutter-camera/ ($50)
13. GS camera mechanical drawing — vendor/rpi_gs_camera/
14. Raspberry Pi camera docs — https://www.raspberrypi.com/documentation/accessories/camera.html
15. Raspberry Pi camera cable — https://www.raspberrypi.com/products/camera-cable/
16. Chuangwei CW-VM2812-3MP datasheet (via Pimoroni) — vendor/lens_cs_2p8-12_cw-vm2812-3mp/ ; product page above
17. Arducam 2.8–12 mm C-mount listing (search-result data; site blocks bots) — https://www.arducam.com/arducam-2-8-12mm-varifocal-c-mount-lens-for-raspberry-pi-hq-camera-with-c-cs-adapter.html
18. Kurokesu — https://www.kurokesu.com/item/L169-FZA-2.8Z12-CS , https://www.kurokesu.com/item/L059-FZA-2.8Z12-CS
19. Tiffen 37 mm ND 0.9 — https://www.adorama.com/tf37nd8x.html (price snapshot)
20. K&F Concept 37 mm ND2-400 — https://www.kfconcept.com/kfconcept/KF01.1381V1_nd2-400-37mm-variable-neutral-density-filter-nano-klear
21. NKK S-series toggle datasheet — vendor/nkk_s_toggle/
22. NKK hardware & accessories — vendor/nkk_hardware_accessories/
23. APEM Q8 datasheet — vendor/apem_q8_multicolour/
24. Switchcraft EN3 bulletin + drawings — vendor/switchcraft_en3_series/
25. Binder 86 4232 1002 00005 datasheet — vendor/_alternates/binder_m12a_5pin_86-4232-1002-00005/
26. Molicel INR21700-P45B — https://www.molicel.com/inr21700-p45b/ (datasheet copy read from https://www.kronium.cz/uploads/p45b-datasheet.pdf, not saved)
27. Tenergy 2S PCM — https://power.tenergy.com/protection-circuit-module-pcb-for-7-2v-7-4v-2s-li-ion-battery-pack-working-10a-cutoff-22a-ntc
28. TI BQ25887 — https://www.ti.com/product/BQ25887
29. Pololu D36V50F5 — https://www.pololu.com/product/4091 ; drawing vendor/pololu_d36v50f5/
30. Pololu S13V25F6 — https://www.pololu.com/product/4981 ; drawing vendor/pololu_s13v25f6/
31. Raspberry Pi Active Cooler product brief — vendor/rpi5_active_cooler/
32. Raspberry Pi Active Cooler mechanical drawing — vendor/rpi5_active_cooler/

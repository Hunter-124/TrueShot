# TrueShot: Module Interface Contract (orchestrator)

Both design teams work to this contract. Changes go through the orchestrator. All coordinates are in the gun frame; see `layout_rifle.md` §1 and `brief.md`.

## 1. Battery pod ↔ sensor module: power link

| Item | Battery pod | Sensor module |
|---|---|---|
| Connector | `en3_panel_rear_3p` (female, live side shrouded) | `en3_panel_rear_3p` (male) |
| Location | gun-left (+Y) side face, rear half of the pod; axis horizontal along +Y, or tilted up to 30° downward | gun-left (+Y) side wall, rear half; axis along +Y, or tilted up to 30° downward |
| Pins | 1 = BAT+ (8.4 V max), 2 = BAT− , 3 = mid-cell balance tap | same |

- Cable: an EN3 cord plug at each end, 2-core 18 AWG plus a 24 AWG balance lead. It runs down the gun-left (9 o'clock) side of the handguard and is held by an M-LOK wire clip in a 9 o'clock slot near `X = 350`.
- Each panel needs a clear cone at least Ø36 out to 75 mm from its outer face, for the plug body plus the cable bend.

## 2. Sensor module ↔ trigger set: umbilical

| Item | Sensor module |
|---|---|
| Connector | `en3_panel_rear_6p` (female) |
| Location | rear face (−X), lower half, axis along −X |
| Pins | 1 = SERVO+ (6 V, switched), 2 = SERVO GND, 3 = SERVO PWM, 4 = ARM button, 5 = signal GND, 6 = spare |

- The trigger-set end is hard-wired, with no connector on the trigger set.
- The cable runs rearward along the 6 o'clock M-LOK slots.
- Leave ≥ 75 mm clear behind the face for the plug and the cable bend.

## 3. Power architecture (inside the sensor module)

`EN3 power in` → `NKK S1AL switch` (cuts BAT+ to everything) → fuse/polyfuse → two regulators:
- `Pololu D36V50F5` (5 V) → Pi 5, via GPIO 5 V/GND pins only (soldered leads ≤ 60 mm, see §3a); USB-C is not used
- `Pololu S13V25F6` (6 V) → umbilical pin 1

The switch is upstream of both regulators, so switching off physically removes servo power (R5).

### 3a. Recoil hardening (mandatory; the first build's field failure was power cuts under recoil)

The likely first-build cause is intermittent contacts: barrel jack, lever connectors, push-on leads and a sprung pack connection. A loose regulator is less likely. Rules:

1. **Power path:** no barrel jacks, lever/Wago connectors, Dupont jumpers or friction-fit plugs. Every power joint is either soldered or a positively latched crimp connector (JST-XH/PH with latch, or Molex Micro-Fit). The only inter-module joints are the threaded EN3s.
2. **Pi power input:**
   - Short (≤ 60 mm) 20 AWG leads soldered to the regulator, landing on the Pi 5 GPIO 5 V/GND pins through a latched or soldered joint. Do not use the friction-fit USB-C port.
   - Set `usb_max_current_enable=1` in config.txt.
3. **Hold-up:** 2× 1000 µF 16 V low-ESR electrolytic on the regulator input, plus 470 µF on the 5 V rail at the Pi (a 25–35 V part, or a sleeved 16 V part, is allowed so it fills the Ø10 × 20 pocket). Allowing a 7.4 → 5.5 V droop at ~1.5 A gives about 2.5 ms of ride-through, which covers typical contact bounce. Reserve a Ø10 × 20 pocket for each capacitor, strapped down.
4. **Battery:** cells are joined with spot-welded nickel strip, with no spring contacts. PCM leads are soldered.
5. **Signal joints:** the IMU connector and the camera FFC are signal joints, so latched/soldered isn't required, but they are still tied down within 20 mm. The servo-rail bulk capacitor (470 µF) lives at the trigger-set end of the umbilical, heat-shrunk into the harness.
6. **Mechanical:**
   - Every board is screwed to bosses, with no friction-fit or tape.
   - Every wire is tied down within 20 mm of each joint (strain relief) and potted or hot-glued at board pads.
   - Capacitors and the inductor-side are not left cantilevered on their leads.

## 4. Human interface (sensor module)

- **Power switch:** on the module's rear face, reachable by the support-hand thumb. The lever must not stick out past the rear-face silhouette by more than its own length. Add side guard ears to resist snagging (the lever's lock already prevents accidental throws).
- **Indicator LED:** on the rear face at an outboard upper corner, `|Y| ≥ 30`. Rear-panel features (LED boss, switch guards) may reach `|Y| ≤ 45`.
  - The handguard sits between the eye and anything directly under it, so only outboard corners are visible.
  - It must have an unobstructed straight line to the nominal eye point `(X = -250, Y = 0, Z = +80)`. Verify with a thin cylinder, Ø3, from the LED to the eye, against the upper, handguard and rail.
- **Lens access:** the zoom and focus rings must be adjustable without tools and without opening the housing, through a sealed access window/door or exposed knurled rings. Choose one and justify it.

## 5. Mounting

- **Sensor module:**
  - Mounts to the 6 o'clock M-LOK flat (`Z = -5`) using the slots at `X = 270, 310, 350, 390` (use ≥ 2, ideally 3).
  - Hardware: `library/fasteners/mlok_tnut` + `bhcs_m5x12` (as in the first build).
  - The module top face sits on `Z = -5`, with ≥ 0.3 mm clearance to the 45° facets.
  - Exception: the lid's 6 × 6 stiffening ribs may rise to `Z = +1` at `|Y| = 34..40`, outboard of the handguard. The power jumper drapes over the +Y rib on its way to the side-recess EN3, so the rib's top edge must be blended (≥ R2).
- **Battery pod:**
  - Clamps on the top Picatinny rail (top face `Z = +46.84`, 21.2 wide, MIL-STD-1913 profile from the handguard ref) with a rail-grabber jaw and a cross-bolt or thumbscrew.
  - A recoil lug sits in slot `i` (`X = 96.5 + 10.01·i`).
  - Body within `X = 315 .. 430`, `|Y| ≤ 30`, `Z ≤ 74.8`.
  - The side-mounted EN3 receptacle shell (to `Y ≈ 35`) and the mated plug (to `Y ≈ 68`) are exempt from the `|Y| ≤ 30` limit; it applies to the body only.

## 5a. Orchestrator rulings after layout studies

| Topic | Ruling |
|---|---|
| Sensor-module front limit | Body stays within `X ≤ 442`. The nose and window ring may extend to `X ≤ 455`. The lens front glass stays `≤ 447` (15 mm behind the muzzle) at every back-focus setting. Reason: pushing the lens forward reduces barrel/hider occlusion (0.43 % at X 445 vs 1.6 % at X 433, 2.8 mm with margin). |
| M-LOK attachment | The top plate (`chassis`) is a separate lid, bolted to the handguard first. The electronics tub then screws up into it from below. Approved. |
| Power switch | Sideways lever throw is acceptable. The lever's lock-pull plus guard ears still satisfy R5. |
| EN3 power inlet | May sit in a side recess to keep the body within `|Y| ≤ 45`. The plug clear zone (§1) still applies. |
| LED sight line | The plan shows only ~1.4 mm clearance; it must be verified in CAD. If it is under 1 mm, move the LED further outboard or up the corner chamfer. |
| Battery-pod width | See §5: the EN3 shell and plug are exempt from `|Y| ≤ 30`. The clamp knob counts as body (outer face at `Y = −29.5`). |
| Battery-pod end-cap screws | Accepted deviation from §6: `bhcs_m3x12_iso7380` button heads sit on the flat nose face (1.65 proud), not counterbored. Any counterbore on that axis leaves < 1.2 mm of wall. Button heads are a finished, intentional detail, not exposed threads. |

## 6. Shared design language (both teams)

- Material ASA or PETG, black/dark-grey printed body. Small accent parts may be orange, the TrueShot accent colour.
- Walls ≥ 2.0 mm, nominally 2.4. Exception: local walls of ≥ 0.8 mm are accepted at heat-set insert bosses and tie anchors, where they are not structural to the enclosure. External edges get R2 fillets; the large silhouette uses R4–R6 blends; parting lines get a 0.6 mm chamfer.
- Fasteners: M3 ISO 4762/7380 into brass heat-set inserts, counterbored flush. No exposed threads; no exposed wires.
- Sealing: a 1.5 mm cord or printed-TPU gasket groove on every lid joint. Vents face down or sideways only, behind baffles.
- An embossed or debossed `TRUESHOT` wordmark, 0.4 mm deep, on one side of each module.

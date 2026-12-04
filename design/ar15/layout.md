# TrueShot: System Layout

Top-level layout contract for `cad/ar15/trueshot_ar15.step+`. Units are mm, in the gun frame (see [layout_rifle.md](layout_rifle.md) §1):
- `+X` points toward the muzzle, `+Y` is gun-left and `+Z` is up.
- The bore axis is at `Y = 0, Z = 15.977`.

Detail lives in the module docs:
- [layout_sensor_module.md](layout_sensor_module.md)
- [layout_battery_pod.md](layout_battery_pod.md)
- [interfaces.md](interfaces.md), the contract between the modules
- [brief.md](brief.md), the requirements

## 1. Top assembly

Exported as `cad/ar15/export/step/trueshot_ar15.step` (504 solids, all valid). Renders: `media/renders/ar15/trueshot_ar15_{iso,side,front_low,left}.png`.

Every component sits at the identity pose. Each sub-assembly is authored in the gun frame, so it drops in with no transform. All paths are relative to `cad/ar15/`.

| Component | File | Role |
|---|---|---|
| Trigger set (includes lower, trigger, grip) | `trigger_set/trigger_set.step+` | Actuator, arming button, TrueShot grip; see [layout_trigger_set.md](layout_trigger_set.md) |
| Upper receiver | `rifle/ar15_upper.step+` | Reference |
| 13.5" M-LOK handguard | `rifle/ar15_handguard_13in_mlok.step+` | Reference; both modules mount to it |
| 16" barrel + A2 hider | `rifle/ar15_barrel_16in.step+` | Reference |
| M4 stock | `rifle/ar15_stock_m4.step+` | Reference |
| Battery pod | `battery_pod/battery_pod.step+` | Top Picatinny rail, X 315–430 |
| Sensor module | `sensor_module/sensor_module.step+` | 6 o'clock M-LOK, X 240.6–455 |

## 2. Module envelopes (as built)

| Module | X | Y | Z | Brief limit | Status |
|---|---|---|---|---|---|
| Battery pod, body | 315 … 430 | ±24.3; knob face at −29.5 | 38.42 … 73.39 | X 315–430, \|Y\| ≤ 30, Z ≤ 74.8 | Pass (1.41 height margin) |
| Battery pod, EN3 shell | at X 329 | to +35.4 | at Z 55.5 | exempt (interfaces §5) | — |
| Sensor module, body | 276 … 442 | ±40 | −69 … −5 | X 240–442, \|Y\| ≤ 45, Z −5 … −78 | Pass |
| Sensor module, overall | 240.6 … 455 | −44 … +45 | −71.7 … +1.55 (lid ribs at \|Y\| 34–40, interfaces §5) | nose ≤ 455 (interfaces §5a) | Pass |

## 3. Mounting

- **Battery pod:**
  - Clamps on the top Picatinny rail between a fixed jaw and a moving jaw, with an M3×40 cross bolt through rail slot 29 (X 386.79, Z 45.49).
  - An integral recoil lug sits in slot 27, with its front face at X 369.40 bearing on the slot's front wall.
- **Sensor module:**
  - The chassis lid bolts to the 6 o'clock M-LOK slots at X 310 / 350 / 390 with `mlok_tnut` + `bhcs_m5x12`.
  - The electronics tub then screws up into the lid from below.
  - The X 390 position must not take a screw longer than M5×12, or it would reach the handguard.

## 4. Inter-module wiring (interfaces §1–§3)

```
Battery pod EN3-3F (+Y face, X 329) ── jumper, 9 o'clock side, M-LOK clip at X≈350 ──► Sensor module EN3-3M (+Y side recess)
Sensor module EN3-6F (rear face, axis −X) ── umbilical along the 6 o'clock slots ──► trigger set (hard-wired)
```

Inside the sensor module, power runs: EN3 in → NKK S1AL switch (cuts everything) → polyfuse → D36V50F5 5 V (Pi, via GPIO pins) and S13V25F6 6 V (servo, umbilical pin 1).

## 5. System verification (top assembly, 2026-12-03)

`check_interference` across all 7 top-level components:

| Pair | Result |
|---|---|
| Battery pod ↔ handguard | Seated on the rail top flat (contact). The cross-bolt insert clears the rail flank by 0.30, the bolt clears the slot floor by 0.15 and the jaw flank clears by 0.15. |
| Sensor module ↔ handguard | Lid flush on the M-LOK flat (contact); the T-nuts sit in the slots. |
| Sensor module ↔ barrel | 5.05 clear (tip of the X 390 M5 screw) |
| Battery pod ↔ barrel | 17.1 clear |
| Battery pod ↔ sensor module | 37.9 clear |
| Every other pair | Clear, or the expected rifle-to-rifle contacts (upper/lower, upper/barrel) |

Checks run at module level. The results are in the module layout docs.

| Check | Result |
|---|---|
| Camera FOV at the 2.8 mm end, including a 3° margin | 0.32 % of the image clipped by the barrel/hider (top 4 % of rows); centre clear. 0 % at 12 mm. |
| LED sight line, Ø3 to the eye point (−250, 0, 80) | Clears the upper by 1.27 and the handguard/rail by 2.11 (≥ 1.0 required) |
| EN3 plug zones, Ø36 × 75 | Both clear of the rifle and the modules |
| Pod EN3 cone | Clears the handguard by 12.3 and the barrel by 23.4 |

## 6. Appearance

- ASA in dark grey `#2E3033` for every housing.
- TrueShot orange (0.93, 0.42, 0.10) for the touch points: the pod clamp knob, the lens access door and the camera mount.
- TPU gaskets and pads in black.
- A `TRUESHOT` wordmark on the gun-left side of each module.

## 7. Open items (hardware)

1. Measure the EN3 receptacle thread before cutting the panel (refs.md open item 1).
2. Check lens back-focus at 2.8 and 12 mm before fixing the nose.
3. Gasket closing force: TPU 85A. The lid is stiffened with ribs; the FEA bow check gives ≈ 0.17 mm on a 70 mm span (limit 0.2).
4. Cross-bolt insert wall in the pod is 1.7 (cells above; documented exception). If the first print cracks, switch to a 4 mm insert.
5. Confirm the 3-pin EN3 MPNs (EN3P3F16X / EN3P3M16X) with Switchcraft.

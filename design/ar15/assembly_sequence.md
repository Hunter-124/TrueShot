# TrueShot: Trigger Set Assembly Sequence

> **Safety notice:** Turn the sensor-module power switch (NKK S1AL) OFF and unplug the EN3 power jumper from the battery pod, and verify the rifle chamber is clear, before installing or servicing any actuator or electronics component. Sensor module and battery pod assembly steps are in [layout_sensor_module.md](layout_sensor_module.md) and [layout_battery_pod.md](layout_battery_pod.md).

## Phase 1: Heat-Set Inserts & Bench Prep
1. Press **7 × M3 × 5.7 brass heat-set inserts** into `trigger_mount_L`: `P1`, `B1`, `B2` bridge tie bores + 4 × `MG996R` ear bores.
2. Drop **1 × M3 hex nut** into the trapped hex pocket on `trigger_mount_L` rear ear (`X = -50.86, Y = +8.8..+11.4, Z = -61.72`).

## Phase 2: Trigger Set (`cad/ar15/trigger_set/trigger_set.step+`)
1. **Verify Lower Receiver:** Remove existing AR-15 trigger guard (knock out rear roll pin, depress front spring detent).
2. **Mount `trigger_mount_L`:** Slip the bridge (`Y = ±5.45`) into the lower receiver trigger-guard ear gap (`11.125 mm`).
   - Press the **`Ø3.15 × 15 mm` dowel pin** from gun-right (`-Y`) through the right ear, bridge, and into the blind left ear (`1.45 mm` engagement).
   - Slide `button_plate_R` onto the `-Y` side (captures the dowel pin flush against `Y = -8.75`).
   - Install **`M3 × 25` CSK** through the rear ear into the trapped M3 hex nut, plus **3 × `M3 × 12` CSK** (`P1` upper plug, `B1`, `B2`).
3. **Install Button & Servo:**
   - Mount `btn_e429` into `button_plate_R` (`(-35.0, -20.5, -52.0)`) with its M7 hex nut before or after clamping; route the 2 switch leads cleanly forward.
   - Bolt `MG996R` onto `trigger_mount_L` (`Y = +21.5`) with **4 × `M3 × 8` CSK** (cable exiting `-X`).
   - Power/command servo to `REST (-55 deg)` on the bench, fit the cut single-arm horn (`mg996_arm_1pad_cut`) into `trigger_cam` (`M2 × 8` pan screw), and secure onto the servo spline with **`M3 × 18` CSK** through the `Ø7.5 mm` access bore in `button_plate_R`.

## Phase 3: Grip
1. Remove the stock grip; keep the selector detent spring.
2. Drop the detent spring into the lower's detent hole, slide `grip_trueshot` up onto the grip lug so the spring enters the grip's Ø3.2 bore.
3. Drop the **1/4-28 × 1" SHCS** with its **high-collar lock washer** into the storage core and drive it with a 3/16" hex key through the base until the grip seats on the lug face.
4. Snap `grip_cap` into the base (pry notch at the rear lip).

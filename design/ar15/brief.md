# TrueShot: Handguard Module Redesign Brief

Status: **complete**. This is the requirements record for the handguard system (sensor module, battery pod, inter-module links). Results: [layout.md](layout.md), [BOM.md](BOM.md).

Units: mm, degrees. Frame: the **gun frame** from [layout_rifle.md](layout_rifle.md) §1:
- `+X` points toward the muzzle; `+Y` is gun-left; `+Z` is up.
- `Z = 0` is the upper/lower deck plane.
- The bore axis is `Y = 0, Z = +15.977`.

## 1. Goals

Replace the first-build under-handguard front module with a system that:

1. **Runs a real image classifier at high frame rate.** Target: YOLO-class detector at **≥ 60 FPS** at ≥ 640×640 input.
2. Uses a **colour camera** with a **variable focal length (varifocal / zoom) lens** and an **ND filter**.
3. Moves the **battery into a separate pod on the top Picatinny rail**, mounted the way a weapon light/laser mounts (rail-grabber clamp).
4. Has a **power switch**, a **housing indicator LED**, and proper **inter-module connectors**:
   - battery pod ↔ sensor module (power)
   - sensor module ↔ trigger set (servo power, servo PWM, arm-button signal)
5. Looks like a **professional product**, not a prototype:
   - clean, coherent industrial design
   - consistent chamfers and fillets
   - no exposed wires
   - serviceable without tools beyond a hex key

The **trigger set** (`cad/ar15/trigger_set/trigger_set.step+`) keeps its actuator; this work only adds the umbilical to it.

## 2. Fixed interfaces (measured from the current reference models)

| Item | Value |
|---|---|
| Handguard | `cad/ar15/rifle/ar15_handguard_13in_mlok.step+`, 13.5" octagonal free-float, `X = 90 .. 433` |
| Handguard width across the 3/9 o'clock flats | 38.10 (`Y = ±19.05`) |
| 6 o'clock M-LOK flat | `Z = -5.00`, 16 wide (`Y = ±8`) |
| 6 o'clock M-LOK slots | 32 long × 7 wide, centres `X = 110 .. 390` at 40 pitch |
| 3/9 o'clock M-LOK slots | at `Y = ±19.05`, centred `Z = 15.977`, same X stations |
| Top Picatinny rail (MIL-STD-1913) | top face `Z = +46.84`, width 21.2 |
| Top Picatinny slots | 5.26 wide; slot `i` centre at `X = 96.5 + 10.01·i`, `i = 0..33` (last at X ≈ 426.8) |
| Upper receiver | `cad/ar15/rifle/ar15_upper.step+`; its rail continues the handguard rail behind `X = 90` |
| Barrel | `cad/ar15/rifle/ar15_barrel_16in.step+` |
| Gas block | Ø25, `X = 240 .. 262` (inside the handguard) |
| A2 flash hider | Ø22.2, to `X ≈ 517` |
| Muzzle | `X ≈ 462` |
| Trigger set umbilical | 2-wire servo power + 3-wire (PWM, button, GND), routed along the handguard 6 o'clock to the lower receiver |

## 3. Envelope and placement rules

### 3.1 Sensor module (compute + camera)
- Mounts **under the handguard** on the 6 o'clock M-LOK slots.
- Allowed envelope: `X = 240 .. 442` (nose and window to `X ≤ 455`; see interfaces.md §5a), `|Y| ≤ 45`, `Z = -5 .. -78`. Smaller is better.
- Target ≤ 90 wide, ≤ 70 tall below the handguard flat.
- It must:
  - leave room for a support hand forward of the magwell, so nothing may sit behind `X = 240`
  - keep the camera FOV at the **widest** zoom clear of the barrel, flash hider, handguard and the module itself (check the frustum)
  - keep the lens front ≥ 15 mm behind the muzzle plane where practical, and never forward of `X = 470`
  - expose the lens zoom/focus rings, or provide access to them, so they can be set without disassembly

### 3.2 Battery pod
- Mounts on the **top Picatinny rail** with a rail-grabber clamp (thumb-screw or cross-bolt with recoil lug in a rail slot), like a top-mounted laser/light.
- It must:
  - sit **forward on the handguard** and stay entirely on the rail: pod body `X = 315 .. 430`. The rail ends at `X ≈ 433`; last slot `i = 33` is at `X = 426.8`. The pod is ~108 long (procurement §9.2), so `X ≥ 330` was infeasible; relaxed by the orchestrator.
  - stay **≤ 28 above the rail top** (`Z ≤ 74.8`) so it stays below a co-witnessed optic sight line (~35 above the rail)
  - fit within ±30 in `Y`
- Recoil retention: a lug engaging a rail slot, with the battery positively captured.

### 3.3 Cabling
- Battery pod → sensor module: power cable routed around the handguard side, clipped to the 3 or 9 o'clock M-LOK slots, with connectors at both ends (detachable).
- Sensor module → trigger set: detachable connector at the module's rear face, cable clipped along the 6 o'clock slots.

## 4. Functional requirements

| ID | Requirement |
|---|---|
| R1 | SBC plus AI accelerator sustains ≥ 60 FPS YOLO-class inference (vendor-published benchmark). |
| R2 | Colour camera with global shutter preferred (recoil/motion), ≥ 60 FPS at ≥ 720p, standard C/CS or M12 lens mount. |
| R3 | Varifocal/zoom lens, manual zoom/focus acceptable; widest end ≤ 6 mm, longest end ≥ 12 mm (for a ~1/2.9"–1/2.3" sensor). |
| R4 | ND filter, ND8–ND64, swappable. The chosen lens has no filter thread (procurement §5), so the housing nose carries a bonded 37 mm clear window ring and ND filters screw into its front thread. Fixed ND only; variable ND shows an X pattern at 2.8 mm. |
| R5 | Main power switch on the sensor module, glove-operable, guarded against accidental actuation. **The switch must physically cut servo power** (hardware safety interlock, independent of software). |
| R6 | Panel-mount indicator LED on the housing, visible to the shooter, preferably RGB/bi-colour (power / armed / fault). Rear- or side-facing, never forward-facing. |
| R7 | Circular, locking, sealed (IP67 preferred) connectors between modules, rated for the current with margin; keyed so power and trigger cables cannot be swapped. |
| R8 | Battery: Li-ion, ≥ 45 min runtime at full inference load, onboard BMS/protection, rechargeable in the pod (USB-C PD preferred) or easily swapped. |
| R9 | Thermal: SBC and accelerator need active or passive cooling sized for the sustained load; vents must not let in debris from above, so vent downward or to the side. |
| R10 | Keep the IMU (GY-521 or better: e.g. BNO085 / ICM-42688 breakout) rigidly coupled to the camera. |
| R11 | Printable housings (PLA+/PETG, or ASA/CF-nylon preferred for heat and outdoor use) with heat-set inserts; no unsupported overhangs > 45° on the chosen print orientation; wall ≥ 2.0. |
| R12 | Every component has a dimensionally verified reference model in `cad/ar15/library/` before design starts. |

## 5. Deliverables and file layout

| Stage | Output |
|---|---|
| Procurement | `design/ar15/procurement.md`: chosen part per function with MPN, vendor URL, price, key dimensions with source, power, CAD source; plus alternates and power budget. |
| Vendor downloads | `reference/vendor/<part>/` (datasheets, vendor STEP). Download from **official manufacturer or major distributor sites only**; never execute anything. |
| Reference models | `cad/ar15/library/electronics/<part>.step+`, each in a documented native frame. Notes in `design/ar15/refs.md`. |
| Design | Each module folder holds its assembly plus its printed parts: `cad/ar15/sensor_module/sensor_module.step+` and `cad/ar15/battery_pod/battery_pod.step+`. Top level: `cad/ar15/trueshot_ar15.step+` (rifle + `trigger_set` + both modules). Also `design/ar15/layout.md` (layout contract) and `design/ar15/BOM.md`. |
| Portability | Component paths must be relative to the assembly file (e.g. `../library/electronics/x.step+`). No absolute paths, ever. |

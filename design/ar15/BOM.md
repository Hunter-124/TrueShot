# TrueShot: System BOM

Top-level bill of materials for `cad/ar15/trueshot_ar15.step+`. Each module has its own detailed BOM, giving every line item, printed part, colour and print orientation:

| Module | Detailed BOM | Purchased (ESTIMATE) | Mass (ESTIMATE) |
|---|---|---|---|
| Sensor module (compute, camera, power) | [BOM_sensor_module.md](BOM_sensor_module.md) | ≈ $480 | ≈ 0.56 kg |
| Battery pod (2S1P P45B, top rail) | [BOM_battery_pod.md](BOM_battery_pod.md) | ≈ $50 | ≈ 0.24 kg |
| Trigger set + TrueShot grip | [BOM_trigger_set.md](BOM_trigger_set.md) | see module BOM | see module BOM |
| System items (below) | this file | ≈ $50 | ≈ 0.06 kg |
| **Sensor + pod + system total** | | **≈ $580** | **≈ 0.86 kg** |

Sources: MPNs and prices come from [procurement.md](procurement.md). Items marked ESTIMATE are not quoted.

## System items (between the modules)

| # | Item | MPN / spec | Qty | Unit (USD) | Notes |
|---|---|---|---|---|---|
| S1 | EN3 cord plug, male, 3 × #16 (power jumper, pod end) | Switchcraft EN3C3M16X | 1 | ~14 | procurement 7c |
| S2 | EN3 cord plug, female, 3 × #16 (power jumper, module end) | Switchcraft EN3C3F16X | 1 | ~14 | procurement 7c; the keying makes it impossible to swap with the umbilical (interfaces §1) |
| S3 | Power jumper cable, 2 × 18 AWG, silicone jacket | — | ≈ 0.30 m | ESTIMATE | Pins 1/2 only; pin 3 (balance) is not wired in the jumper (procurement §9) |
| S4 | EN3 cord plug, male, 6 × #20 (umbilical) | Switchcraft EN3C6MX | 1 | 18.54 | procurement 7e |
| S5 | Umbilical cable, 5-core 22 AWG, shielded | — | ≈ 0.55 m | ESTIMATE | Hard-wired at the trigger-set end (interfaces §2) |
| S6 | Servo bulk capacitor, 470 µF 16 V low-ESR | — | 1 | ESTIMATE | At the trigger-set end of the umbilical, heat-shrunk into the harness (interfaces §3a.5) |
| S7 | M-LOK wire clip | printed, `cad/ar15/sensor_module/mlok_wire_clip.step+` | 3 | — | 1× at 9 o'clock near X 350 for the power jumper; 2× at 6 o'clock for the umbilical |
| S8 | Heat-shrink, zip ties, adhesive-lined boots | — | as needed | ESTIMATE | Strain relief at both ends of each cable (interfaces §3a.6) |

## Firmware/config items (not purchased)

- `config.txt`: `usb_max_current_enable=1`. The Pi is fed through its GPIO 5 V pins, so it can't detect a 5 A supply (interfaces §3).
- AI HAT+: PCIe Gen 3 is enabled automatically (procurement §2).

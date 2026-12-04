# TrueShot: Battery Pod BOM

MPNs and prices come from `procurement.md` §8, §9 and §15. Generic hardware has no procurement entry; those prices are ESTIMATEs. CAD paths are relative to `cad/ar15/`.

## Purchased

| # | Item | MPN / spec | Qty | Unit (USD) | CAD | Notes |
|---|---|---|---|---|---|---|
| 1 | Li-ion cell 21700, 4.5 Ah | Molicel INR21700-P45B | 2 | ~6–9 | `library/electronics/molicel_p45b_21700.step+` | 2S1P; series link at the rear (cell B −, cell A +) |
| 2 | 2S protection board, 10 A / 22 A trip, NTC | Tenergy P/N 32175 | 1 | 22.99 | `library/electronics/tenergy_pcm_2s_32175.step+` | Front bay, in the TPU cushion |
| 3 | EN3 panel receptacle, female, 3 × #16 | Switchcraft EN3P3F16X | 1 | ~8 | `library/electronics/en3_panel_rear_3p.step+` | Rear-mount from inside, +Y face. MPN derived from the ordering code; confirm (procurement §15 #1). |
| 4 | EN3 cord plug, male, 3 × #16 (jumper, pod end) | Switchcraft EN3C3M16X | 1 | ~14 | — | Listed in the system BOM (procurement 7c); shown here for the interface |
| 5 | Socket head cap screw M3×40, A2 | ISO 4762 | 1 | 0.30 ESTIMATE | `library/fasteners/shcs_m3x40.step+` | Cross bolt; knob pressed on the head |
| 6 | Button head cap screw M3×12, A2 | ISO 7380 | 2 | 0.10 ESTIMATE | `library/fasteners/bhcs_m3x12_iso7380.step+` | End cap; 2.0 mm hex key |
| 7 | Washer M3, A2 | DIN 125-A (3.2 × 7 × 0.5) | 1 | 0.05 ESTIMATE | `library/fasteners/washer_m3_din125.step+` | Under the cross-bolt head |
| 8 | Heat-set insert M3 × 5, brass, OD 4.6 | e.g. Ruthex RX-M3x5.7 class (bore Ø4.0) | 3 | 0.15 ESTIMATE | `library/fasteners/heatset_insert_m3x5.step+` | 1 in the fixed jaw, 2 for the end cap |
| 9 | Seal cord, NBR 70, Ø1.5 | cut length ≈ 125 mm, butt-joined with cyanoacrylate | 1 | 0.50 ESTIMATE | — | Radial seal on the cap spigot |
| 10 | Wire, silicone, 18 AWG red + black | — | 2 × 0.15 m | ESTIMATE | — | PCM P+/P− to EN3 pins 1/2 |
| 11 | Wire, silicone, 24 AWG | — | 0.15 m | ESTIMATE | — | Mid tap to EN3 pin 3 (balance) |
| 12 | Nickel strip 0.15 × 8, Kapton tape, fish paper ring (21700) | — | as needed | ESTIMATE | — | Series link, insulation, harness tie-down |
| 13 | Polyfuse on pin 3 (balance lead) | ESTIMATE 0.5 A hold | 1 | ESTIMATE | — | Per procurement §9 end-bay note |

## Printed

| # | Part | Material | CAD / export | Orientation |
|---|---|---|---|---|
| P1 | pod_body (integral fixed jaw, recoil lug) | ASA, dark grey #2E3033 | `battery_pod/pod_body.step+`, `export/{step,stl}/battery_pod_body.*` | Rear face down |
| P2 | pod_end_cap | ASA, dark grey #2E3033 | `battery_pod/pod_end_cap.step+`, `export/{step,stl}/battery_pod_end_cap.*` | Nose down |
| P3 | clamp_jaw | ASA, dark grey #2E3033 | `battery_pod/clamp_jaw.step+`, `export/{step,stl}/battery_pod_clamp_jaw.*` | Outer face down |
| P4 | clamp_knob | ASA, orange (TrueShot accent) | `battery_pod/clamp_knob.step+`, `export/{step,stl}/battery_pod_clamp_knob.*` | Inner face down |
| P5 | battery_pads (rear pad 1.0 + front cushion 5.35) | TPU 95A, black | `battery_pod/battery_pads.step+`, `export/{step,stl}/battery_pod_pads.*` | Flat |

## Totals (ESTIMATE)

- **Purchased, pod only (items 1–3, 5–13):** ≈ $50. The cells set the range.
- **Mass:**
  - printed ≈ 75 g (ASA at 100 % equivalent, ≈ 70 cm³)
  - cells 2 × ~70 g
  - PCM, EN3 and hardware ≈ 25 g
  - **≈ 240 g total**

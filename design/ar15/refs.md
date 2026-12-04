# TrueShot: Reference Model Index

Every purchased handguard-system part has a reference model in `cad/ar15/library/electronics/`, each in a documented native frame. Details for each part are in three notes:
- [refs_compute.md](refs_compute.md): frame conventions, verified dimensions with sources, mounting interfaces, keep-outs and uncertainties for the compute stack
- [refs_optics.md](refs_optics.md): the same for the camera, lens, window and IMU, plus the FOV table and the lens-flange ruling
- [refs_power.md](refs_power.md): the same for the connectors, switch, LED, cells and power boards

Corrections to the procurement figures are in [procurement.md §15a](procurement.md).

## Parts

| Function | Model | Native frame origin | Overall size / key interface |
|---|---|---|---|
| SBC | `rpi5.step+` (vendor STEP) | lower-left M2.5 hole, Z=0 PCB bottom | 88.5 × 57.6 × 19.0; holes 58 × 49 |
| AI accelerator | `rpi_ai_hat_plus_26t.step+` | same as Pi (own Z=0 at HAT PCB bottom) | 65 × 56.5; sits at Z 17.34 on the Pi |
| Cooler | `rpi5_active_cooler.step+` | same as Pi | top Z 14.5; blows sideways toward the GPIO/USB-C corner |
| Camera | `rpi_gs_camera.step+` | optical axis at PCB front face, +Z to scene | 38 × 38 PCB, holes 30 × 30; FFC exits −Y |
| Lens | `lens_cw_vm2812.step+` | optical axis at CS flange, +Z to scene | Ø31.6 × 38.9; reserve Ø43 over knobs; design flange at camera Z = 13.5 ±2 |
| Window / ND carrier | `filter_37mm_window.step+` | rear face of ring shoulder | Ø39.5, 37 × 0.75 thread |
| FOV check body | `lens_fov_cone_wide.step+` | lens frame | 2.8 mm FOV plus 3° margin per half-angle, to 600 mm |
| IMU | `adafruit_bno085.step+` (vendor STEP) | lower-left hole, Z=0 PCB bottom | 25.40 × 22.86, holes 20.32 × 17.78 |
| Power link (pod side) | `en3_panel_rear_3p.step+` | axis at panel outer face, +Z out | Ø15.49 D-cut (flat 14.78); mating plane Z = +10.5 |
| Umbilical (module side) | `en3_panel_rear_6p.step+` | same | same cutout |
| Cord plug | `en3_cord_plug.step+` | mating plane | boot ends 43.5 out from panel; reserve ~75 for cable |
| Power switch | `nkk_s1al_toggle.step+` | axis at panel outer face, +Z out | Ø12.2 cutout, flat 11.2; 28.7 deep; lever throws ±12° |
| Indicator LED | `apem_q8_led.step+` | axis at panel outer face, +Z out | Ø8.0 cutout; 17.6 deep |
| Cell | `molicel_p45b_21700.step+` | centre of negative end | Ø21.55 × 70.15 |
| Battery protection | `tenergy_pcm_2s_32175.step+` | lower-left corner | 34 × 16 × 4.5 |
| 5 V regulator | `pololu_d36v50f5.step+` (vendor STEP) | lower-left corner | 25.4 × 25.4 × 9.5 |
| 6 V servo regulator | `pololu_s13v25f6.step+` (vendor STEP) | lower-left corner | 22.86 × 22.86 × 9.6 |


## Open items to check on hardware

1. **EN3 receptacle thread:** measure it before cutting any panel; the drawing's thread doesn't fit its own cutout.
2. **Lens back focus:** check focus at infinity at both 2.8 mm and 12 mm before fixing the nose.
3. **AI HAT+ stack height:** confirm the 16 mm board-to-board spacing.
4. **Cooler fan cable route:** it passes 0.34 mm from a HAT spacer in the model; route it away from that corner.

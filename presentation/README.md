# Presentation

`TrueShot_presentation.pptx` is the project deck as presented: 20 slides. It runs from the mission and how the
machine works, through the hardware, reverse engineering, the trigger, timing, calibration and testing (simulation,
replay, a hawk over the yard), to the two range days, what broke, safety and next steps. Four clips play inside
PowerPoint:

- the front module going together in CAD
- one simulated skeet clay (`trueshot simviz --clay-zoom`)
- the 14 m hit of 2026-11-19 beside the gun's own camera
- a CAD turntable

Fonts are Segoe UI.

The clips as files are in [`media/video/`](../media/video/):

- `hit_IMG_0585.mp4`: the last phone clip of 2026-11-19, real time then 4x slow with a zoom on the clay. The clay
  breaks 0.12 s after the blast. No press was kept for this shot.
- `synced_160357_IMG_0565.mp4`: phone beside the gun camera, lined up on the bang (pairing good to 5 ms).
- `synced_160243_IMG_0575.mp4`: the same for press 160243, with the pairing corrected on 2026-11-20
  (see `software/docs/RANGE_MEDIA.md`).
- `cad_turntable.mp4`: the full assembly, one orbit.

# TrueShot: Gun Frame and Rifle Reference

All dimensions are in millimetres and angles in degrees unless stated otherwise.
Units: mm (MMGS). This is the single definition of the gun frame and the rifle datums; every other layout doc refers here.

## 1. Gun Coordinate Frame and Datums

- **Axes (Right-Handed):** `+X` toward the muzzle, `+Y` toward gun-left, `+Z` up.
- **Origin `(0, 0, 0)`:**
  - `Z = 0.0` is the **upper-to-lower receiver mating deck** (plane `F602dc7` of `ar15_lower.sldprt`).
  - `Y = 0.0` is the **rifle longitudinal symmetry plane**.
  - `X = 0.0` is the **magwell rear outer wall / front trigger-guard ear datum plane** (plane `Fd4190e` / `F4cf75c` of `ar15_lower.sldprt`).
- **Transformation from Reference Lower (`reference/ar15_lower/ar15_lower.sldprt`):**
  - Source axes `(x_p, y_p, z_p)` map to Gun Frame `(X, Y, Z) = (y_p, -z_p, -x_p)` (rotate `-90 deg` about Z, then `+90 deg` about X; `det = +1`).

## 2. AR-15 Reference Landmarks (Measured from `ar15_lower.sldprt` & Mil-Spec TDP)

### 2.1 Lower Receiver (`cad/ar15/rifle/ar15_lower.step+`)
- **Upper/Lower Deck:** `Z = 0.0`, `X = -88.9 .. +73.0`.
- **Front Pivot Pin:** `(X = +73.000, Z = -6.350)`, `Ø6.375 mm` (`0.251"`).
- **Rear Takedown Pin:** `(X = -88.925, Z = -6.350)`, `Ø6.375 mm` (`0.251"`).
- **Buffer Tube / Bore Centerline:** `Y = 0.0`, `Z = +15.977 mm` (`0.629"` above upper/lower deck, coaxial with `ar15_lower.sldprt` buffer tube threads `Ø28.55 mm`).
- **Hammer Pin:** `(X = -18.542, Z = -15.875)`, `Ø3.962 mm` (`0.156"`).
- **Trigger Pin:** `(X = -39.954, Z = -23.851)`, `Ø3.962 mm` (`0.156"`).
- **Safety Selector Bore:** `(X = -68.529, Z = -18.136)`, `Ø9.550 mm` (`0.376"`). Keep-out radius `22.0 mm` on `Y = +11.5 .. +22.0` (`Z >= -40.1` behind `X = -46.5`).
- **Trigger Slot (Receiver Underside):** Floor plane at `Z = -34.036 mm` (pocket floor `Z = -31.725`). Slot spans `X = -44.018 .. -26.746`, `Y = -3.962 .. +3.962` (`7.925 mm` wide).
- **Front Trigger Guard Ears:**
  - Pin centerline: `(X = -4.026, Z = -61.722)`, `Ø3.175 mm` (`0.125"`).
  - Inner gap between ears: `Y = -5.563 .. +5.563` (`11.125 mm`).
  - Right ear (`-Y`): `Y = -8.649 .. -5.563` (**through-hole** `Ø3.175 mm`).
  - Left ear (`+Y`): `Y = +5.563 .. +8.649` (**blind hole** `1.66 mm` deep from `Y = +5.563` to `+7.226`, bottom face `F97ccb9`).
  - Ear bottom tip: `Z = -66.040`, outer radius `R3.962 mm`.
- **Rear Trigger Guard Ears:**
  - Pin centerline: `(X = -50.864, Z = -61.722)`, `Ø3.175 mm` (`0.125"`). Center-to-center ear span: `46.838 mm` (`1.844"`).
  - Inner gap between ears: `Y = -5.563 .. +5.563` (`11.125 mm`).
  - Both ears (`±Y`): `Y = ±5.563 .. ±8.649` (**through-holes** `Ø3.175 mm`), bottom tip `Z = -66.040`.
- **Magwell Envelope:** `X = 0.0 .. +66.0`, `Y = -14.29 .. +14.29`, `Z = -66.04 .. 0.0`.
- **Pistol Grip Mounting Lug:** Behind `X = -59.157`, flat mounting face at `30 deg` from vertical (`centroid (-77.62, 0, -48.89)`), width `Y = ±4.76`.

### 2.2 Mil-Spec Curved Trigger (`cad/ar15/rifle/ar15_trigger_milspec.step+`)
- Pivots about `+Y` at `(X = -39.954, Z = -23.851)`. Positive `+Y` rotation = pull (`-X`).
- Shoe width: `6.80 mm` (`Y = ±3.40`, inside `7.925 mm` slot).
- Rest pose (`0 deg`): front contact face passes through `(-33.5, -34.0)` down along a crescent curve (`belly (-34.5, -45.5)`) to tip `(-32.2, -51.5)`.
- Travel: break at `+7.5 deg` (`~3.2 mm` rearward travel at `Z = -46`), over-travel stop at `+9.5 deg` (`~4.1 mm`).
- Pull force: Mil-Spec `24.5–37.8 N` (`5.5–8.5 lbf`), design load **`40 N`**.

### 2.3 Pistol Grip
- The TrueShot grip (`cad/ar15/trigger_set/grip_trueshot.step+`) replaces the stock grip. Its interface and geometry are in [layout_trigger_set.md](layout_trigger_set.md) §2.

### 2.4 Upper Receiver, Barrel, Stock & Slim M-LOK Handguard
- **Reference models** (all modelled in the gun frame and placed at the origin):
  - `cad/ar15/rifle/ar15_upper.step+`: A3 flat-top upper (forward assist, ejection port, charging handle, BCG stub). Rear takedown lug `X = -94.5 .. -81.0` (`13.5 mm`): `0.07 mm` clear of the lower's lug pocket.
  - `cad/ar15/rifle/ar15_handguard_13in_mlok.step+`: 13.5" octagonal M-LOK handguard, `X = 90 .. 433`, with a full-length top rail.
  - `cad/ar15/rifle/ar15_barrel_16in.step+`: barrel (`X = 50 .. 462`), barrel nut, gas block (`X = 240 .. 262`), A2 flash hider to `X ≈ 517`.
  - `cad/ar15/rifle/ar15_stock_m4.step+`: buffer tube (`X = -118 .. -298`), castle nut, end plate, M4-style stock.
- **Bore Axis:** `Y = 0.0`, `Z = +15.977 mm`; 16" barrel (`Ø19.05 mm` contour), muzzle at `X ≈ +462 mm`, flash hider tip `X ≈ +517 mm`.
- **Top Picatinny Rail slots:** `5.26 mm` wide, slot `i` centred at `X = 96.5 + 10.01·i` (`i = 0..33`).
- **6 o'clock M-LOK slots (current handguard ref):** centres at `X = 110 .. 390`, `40 mm` pitch; matching 3/9 o'clock slots at `Y = ±19.05`, `Z = 15.977`.
- **Top Picatinny Rail:** `Z = +46.84 mm` (`1.215"` above bore).
- **Slim Octagonal Free-Float Handguard (13.5"):** `X = +90.0 .. +433.0 mm`.
  - Outer width across 3/9 o'clock flats: `38.10 mm` (`1.50"`, `Y = ±19.05`).
  - Inner diameter across flats: `33.00 mm` (`1.30"`), wall thickness `2.55 mm`.
  - **6 o'clock M-LOK bottom flat:** `Z = -5.00 mm` (`20.98 mm` below bore, inner wall `Z = -2.45 mm`), flat width `16.0 mm` (`Y = ±8.0`), `45 deg` chamfered 4:30/7:30 facets rising from `(Y = ±8.0, Z = -5.0)` to `(Y = ±19.05, Z = +6.05)`.
  - **6 o'clock M-LOK slots (Magpul Spec):** Width `7.00 mm` (`Y = ±3.50`), length `32.00 mm` (`R2.38` corner radius), pitch `40.00 mm` (`8.00 mm` web between slots). Centers at `X = 150, 190, 230, 270, 310, 350, 390`.

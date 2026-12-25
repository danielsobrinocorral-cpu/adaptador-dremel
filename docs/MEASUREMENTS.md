# Calibrated Measurements, Hardware Specs & Fit Deltas

> **Calibration method:** Sony/DSLR **105 mm** telephoto lens (`6000 × 4000 px`, minimal barrel/perspective distortion) taken perpendicular to the bench plane with the digital caliper opened to **`100.0 mm`** in-plane as the scale reference (`12.835 px/mm` lateral, `13.030 px/mm` top).
> **Rule:** Never assume unverified values. Every confirmed constant here drives [`scripts/dremel_4250_torno_horizontal.py`](../scripts/dremel_4250_torno_horizontal.py).

---

## 1. Dremel 4250 — Verified Photogrammetry (*EZ Twist* Cap Installed)

> **Reference photos:** [`dremel_4250_lateral_100mm.jpg`](./photos/dremel_4250_lateral_100mm.jpg), [`dremel_4250_superior_100mm.jpg`](./photos/dremel_4250_superior_100mm.jpg), [`dremel_4250_inferior_100mm.jpg`](./photos/dremel_4250_inferior_100mm.jpg), [`dremel_4250_front_1.jpg`](./photos/dremel_4250_front_1.jpg), [`dremel_4250_front_2.jpg`](./photos/dremel_4250_front_2.jpg), [`dremel_4250_front_3.jpg`](./photos/dremel_4250_front_3.jpg)

### 1.1 Axial Feature Map (`X_dremel = 0` at Collet Nut Front Tip)

| `X_dremel` Range (mm) | Feature / Component | Clamp Status |
|---|---|---|
| `0 – 12` | Collet nut & protruding `Ø 3 mm` drill shank | **FREE** (bit swap access) |
| **`16 – 30`** | **Cylindrical *EZ Twist* nose collar** | **CLAMP `C1`** (center `23 mm`, width `14 mm`) |
| `45 – 60` | Spindle lock button (top) | **FREE** (`15 mm` gap behind `C1`) |
| `62 – 84` | Front angled cooling vents (sides) | **FREE** (`100 %` unobstructed) |
| `75 – 107` | Blue ON/OFF slide switch (top) | **FREE** (`10 mm` gap ahead of `C2`) |
| **`117 – 139`** | **Solid `"DREMEL 4250"` mid-body** | **CLAMP `C2`** (center `128 mm`, width `22 mm`) |
| `148 – 190` | Rear cooling vents (sides) | **FREE** (`9 mm` gap behind `C2`) |
| `192 – 210` | Blue variable-speed dial (top) | **FREE** (`100 %` unobstructed) |
| `> 160` (bottom/rear) | Wire hanging bail & strain relief boot | **FREE** (overhangs off rear of bed `X < 0`) |

### 1.2 Verified Clamp Cross-Sections

| Parameter | CAD Constant | Value (mm) | Source / Notes |
|---|---|---|---|
| `C1` *EZ Twist* collar diameter | `C1_BORE_DIA` | **`26.8 mm`** | Lateral edge gradient `26.3–27.1 mm`; concentric with spindle (`±0.4 mm`) |
| `C1` clamp width & center-to-collet | `C1_CLAMP_W` / `C1_X_CENTER` | **`14.0 mm`** / `X = 129.0` | Collet tip sits at `X = 152.0 mm` |
| `C2` mid-body width (horizontal) | `C2_BORE_W` | **`50.4 mm`** | `superior.JPG` shadow-filtered silhouette |
| `C2` mid-body height (vertical) | `C2_BORE_H` | **`57.6 mm`** | `lateral.JPG` edge gradient (`top +30.2`, `bot -27.4` avg) |
| `C2` profile curve (front-on photos) | `C2_BORE_P` | **`p = 2.35` (Lamé superellipse)** | Continuous curved shell from `dremel_4250_front_1..3.jpg` (replaces Rev 1 flat-sided rounded rectangle) |
| `C2` vertical body offset vs. spindle | `C2_Z_OFFSET` | **`+1.4 mm`** | Body centerline shifted `+1.4 mm` upward relative to drill axis |
| `C2` clamp width & center-to-center | `C2_CLAMP_W` / `C2_X_CENTER` | **`22.0 mm`** / `X = 24.0` | **`105.0 mm`** center-to-center between `C1` and `C2` |

---

## 2. Workpiece & Existing Drill Bit

> **Reference photos:** [`workpiece_plywood_15x30_m3.jpg`](./photos/workpiece_plywood_15x30_m3.jpg), [`drill_bit_din340_100mm.jpg`](./photos/drill_bit_din340_100mm.jpg)

| Parameter | Value | Notes |
|---|---|---|
| Current workpiece section | **`15 × 30 mm`** birch multi-ply | Nominal CAD pose: `Z = 64.5–79.5 mm`, `Y = -15..+15 mm` |
| Hole spec | **`Ø 3.0 mm`**, dual parallel asymmetric | Two M3 threaded rods glued into end-grain; variable stock supported |
| Owned drill bit | **`Craftomat DIN 340`**, `100 mm` total / `66 mm` flute | `118°` point, `n max 3,000 min⁻¹` (steel); `~65–70 mm` practical wood depth |
| Optional future bit (for real `100 mm`) | **`DIN 1869`** `Ø 3 × 155–160 mm` | Bed stroke (`~140 mm`) & `623ZZ` guide bridge pre-sized for it |

---

## 3. Linear Hardware (`HTA3D.com` Specs)

| Component | Key Dimensions (mm) | Qty | CAD Clearance / Fit |
|---|---|---|---|
| Calibrated smooth rod AISI 304 h9 | `Ø 10.0 × 450.0` | 2 | Fixed blocks `Ø 10.00` (split pinch); guide bridge `Ø 10.30` (`+0.15 mm/r` slip) |
| Linear ball bearing **`LM10UU`** | `ID 10.0 × OD 19.0 × L 29.0` | 4 | Pocket `Ø 19.10 × 29.2 mm` (`+0.10 mm` fit) + individual `M3` pinch slit |
| Miniature ball bearing **`623ZZ`** | `ID 3.0 × OD 10.0 × W 4.0` | 2 | Stacked (`8.0 mm` guide), pocket `Ø 10.10 mm` + `Ø 6.5 mm` outer-race lip |
| Threaded leadscrew rod **`M6`** | `Ø 6.0 × 1.0 mm` pitch | 1 (cut ×2) | Through bore `Ø 6.4 mm`, hex nut pocket `10.3 mm AF × 5.4 mm` |

---

## 4. Owned Brass Heat-Set Insert Kit *(Verified — No `M5`)*

> **Reference photo:** [`brass_inserts_m2_m4_kit.jpg`](./photos/brass_inserts_m2_m4_kit.jpg) *(330-pc Brass Hot Melt Nut Kit, M2–M4)*

| Kit Label | Nominal OD × Length | Qty Owned | Qty Used | CAD Pilot Hole (`Ø × Depth`) | Locations |
|---|---|---|---|---|---|
| **`M4*6*6`** | `Ø 6.0 × 6.0 mm` | 10 | **8** | `Ø 5.4 × 7.5 mm` | `C1` cap (2), `C2` cap (2), `C2` cal. (2), clamp bridge (2) |
| **`M4*4*6`** | `Ø 6.0 × 4.0 mm` | 10 | **2** | `Ø 5.4 × 5.5 mm` | Z-dovetail lock (1), X-dovetail lock (1) |
| **`M3*6*5`** | `Ø 5.0 × 6.0 mm` | 20 | **13** | `Ø 4.4 × 7.5 mm` | Rod pinches (6), depth stop (1), `623ZZ` cap (2), `LM10UU` (4) |

*(Note: Remaining spare kit sizes `M2*`, `M3*3/4/5/8` remain unused in reserve.)*

---

## 5. Phase 4B Fit-Gauge Deltas (`17_galga_perfil_dremel_c1_c2.stl` + `16_prueba_tolerancias_10min.stl`)

> Print [`17_galga_perfil_dremel_c1_c2.stl`](../exports/stl_bambu_a1/17_galga_perfil_dremel_c1_c2.stl) (~6 min) and [`16_prueba_tolerancias_10min.stl`](../exports/stl_bambu_a1/16_prueba_tolerancias_10min.stl) (~10 min) first in PETG on Bambu Lab A1 (`0.4 mm` nozzle, `0.20 mm` layer, `4–5` walls) and record actual fit below:

| Feature on Coupon | Nominal CAD (mm) | Actual Fit Result | Required Delta (`±0.1 mm`) | Approved? |
|---|---|---|---|---|
| `Ø 10 mm` steel rod slip bore | `Ø 10.30 mm` | `TBD` | `TBD` | [ ] |
| `M4*6*6` heat-set insert pilot | `Ø 5.4 × 7.5 mm` | `TBD` | `TBD` | [ ] |
| `M3*6*5` heat-set insert pilot | `Ø 4.4 × 7.5 mm` | `TBD` | `TBD` | [ ] |
| `M6` hex nut captive pocket | `10.3 mm AF × 5.4 mm` | `TBD` | `TBD` | [ ] |
| `60°` dovetail female notch | `base 18.0 × depth 5.0` | `TBD` | `TBD` | [ ] |
| Dremel `C1`/`C2` physical test fit | `Ø 26.8` / `50.4 × 57.6` | `TBD` | `TBD` | [ ] |

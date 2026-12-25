# Engineering Plan & Design Verification (Rev 1)

> **Date:** 2026-12-25
> **Phase:** Rev 1 Complete → Phase 4 Test-Coupon Print & HTA3D Order
> **CAD Status:** **Rev 1 VERIFIED** ([`cad/dremel_4250_assembly.step`](../cad/dremel_4250_assembly.step) — `35/35` valid closed solids, `0/595` collisions, `0` blatant defects, `16/16` watertight Bambu Lab A1 STLs)

---

## 1. Executive Verdict

The **Dremel 4250 Twin-Rail Horizontal Boring Jig** is structurally sound, thermally safe in **PETG**, strictly within the **≤ 20 € all-in hardware budget**, and fully printable on a **Bambu Lab A1 (`256 × 256 mm` bed)** using zero custom machined parts and strictly the brass heat-set inserts the user already owns (`M4*6*6`, `M4*4*6`, `M3*6*5`).

All key physical risks—**deep-hole `L/D = 33.3:1` drill deflection/whirling**, **alternating plywood-ply drift**, **rail deflection**, **coaxiality of exterior plastic clamps**, and **blocked Dremel cooling vents**—are explicitly engineered and verified below.

---

## 2. Deep-Hole Drilling Physics (`Ø 3 mm × 100 mm` in End-Grain Plywood)

### 2.1 Existing `DIN 340` vs. Extra-Long `DIN 1869`
Inspection of [`docs/photos/drill_bit_din340_100mm.jpg`](./photos/drill_bit_din340_100mm.jpg) established a critical limitation before CAD began:

| Bit Standard | Total Length | Flute Length | Collet Grip | Free Projection | Practical Hole Depth | Status |
|---|---:|---:|---:|---:|---:|---|
| **`Craftomat DIN 340` (`n max 3000` steel)** | `100 mm` | `66 mm` | `~22 mm` | **`~78 mm`** | **`~65–70 mm`** | Owned at home |
| **`DIN 1869` Extra-Long HSS** | `155–160 mm` | `105 mm` | `~22 mm` | **`~133 mm`** | **`100 mm` real** | Optional future buy |

- **RPM note:** The `3,000 min⁻¹` label on the `DIN 340` card applies to *steel*. In plywood at the Dremel 4250's minimum **`5,000 RPM`**, peck-drilling (`8–10 mm` plunge, retract to clear chips) prevents glue burning and binding.
- **Bed stroke decision:** Carriage travels **`~140 mm`** along the twin `450 mm` rods (`X = 152 mm` collet tip → `285 mm` drill tip → `432 mm` rear rod block), seamlessly accommodating both bits.

### 2.2 Critical Whirling Speed & Ply-Drift Mitigation
- A `Ø 3.0 mm` steel drill bit protruding **`133 mm`** (`L/D = 44:1` free, `33:1` hole depth) has a low first lateral resonance close to **5,000 RPM** — spinning it unsupported in air risks immediate bending/whipping.
- Simultaneously, **15 mm multi-ply birch plywood** ([`docs/photos/workpiece_plywood_15x30_m3.jpg`](./photos/workpiece_plywood_15x30_m3.jpg)) presents alternating hard/soft grain layers; just **`1.0°`** of misalignment deflects a `100 mm` hole by **`1.75 mm`**, exiting the side wall.
- **Mitigation (`08_puente_guia_broca` + `09_puente_guia_tapa_623zz`):**
  - Sliding PETG guide bridge carrying **`2× 623ZZ` ball bearings (`3 × 10 × 4 mm`) stacked (`8.0 mm` rotating guide length)** concentric with `Z = 72.0 mm`.
  - Inner bearing race spins with the drill bit (zero rubbing or flute wear); `Ø 6.5 mm` retainer bores clamp only the outer race.
  - Gravity-seated `Ø 10.30 mm` slip sleeves slide back toward the Dremel collet automatically as the carriage feeds forward to `100 mm`.

---

## 3. Twin Linear Rail Stiffness (`2× Ø 10 mm × 450 mm` AISI 304)

- **Effective free span (`L`):** `C1` front headstock ends at `X = 140 mm`; rear rod block begins at `X = 432 mm` → **`L ≈ 292 mm`** (even less with fixed-fixed clamping).
- **Moment of inertia per `Ø 10 mm` solid rod:**
  $$I = \frac{\pi d^4}{64} = \frac{\pi \cdot 10^4}{64} = 490.9\text{ mm}^4$$
- **Combined two-rod stiffness** ($E_{\text{AISI 304}} \approx 193,000\text{ MPa}$, peak axial/lateral drilling load $F \approx 20\text{ N}$ across 2 rods → $10\text{ N}$/rod):
  - Fixed-fixed mid-span deflection:
    $$\delta = \frac{F L^3}{192 E I} \approx \frac{10 \times 292^3}{192 \times 193000 \times 490.9} \approx \mathbf{0.014\text{ mm}}$$
- **Verdict:** Two `Ø 10 mm` rods provide sub-`0.02 mm` rigidity under normal wood-drilling loads at less than half the cost of `Ø 12 mm` + `LM12UU` blocks, while remaining sturdy enough for a future light-duty mini-lathe tailstock.

---

## 4. Mechanical, Thermal, DFM & DFA Risks (`M1–M4`)

| ID | Risk | Engineered Mitigation (Rev 1) |
|---|---|---|
| **M1** | **Exterior clamp coaxiality error** (clamping over plastic *EZ Twist* body instead of bare `3/4"-12` thread) | `C1` seats on the concentric cylindrical *EZ Twist* nose (`Ø 26.8 mm`). `C2` splits into base + **`±2.0 mm` slotted calibration cradle (`04_cabezal_trasero_cuna_ajustable`)**: align drill tip visually into the `623ZZ` bore, tighten both `M4*6*6` lock bolts once, then remove/re-insert the Dremel freely. |
| **M2** | **Dremel overheating from blocked vents** | Mapped every vent and control from 105 mm photos (`docs/MEASUREMENTS.md` §1). `C1` (`16–30 mm`) and `C2` (`117–139 mm`) sit strictly on solid plastic, keeping front vents (`62–84 mm`), spindle lock (`45–60 mm`), ON/OFF switch (`75–107 mm`), rear vents (`148–190 mm`), and speed dial (`192–210 mm`) **100% open**. |
| **M3** | **Long-workpiece collision & asymmetric offset repeatability** | Z-pillars sit **outside** the corridor (`Y = ±36..±50 mm`), leaving `72 mm` wide open space front-to-back; `06_bloque_trasero_varillas` tops out at `Z = 34 mm` (`30.5 mm` below the `15 × 30 mm` strip). X-dovetail & `M6` handwheel (`X = 382 mm`) clear the Z-pillars (`326–364 mm`) by `> 5 mm`. `M6 × 1.0 mm` pitch gives `1.0 mm/rev` (`0.1 mm`/tick). |
| **M4** | **PETG thermal creep, dovetail binding & printing tolerances** | Use **PETG** (HDT `~68–72 °C`, far better than PLA near the Dremel gearbox). Nominal clearances baked into `scripts/dremel_4250_torno_horizontal.py`: `0.15 mm` radial slip on guide sleeves, `0.25 mm/side` on `60°` dovetails (`0.4 mm` bottom gap), `0.10 mm` bearing pocket fit. Validate first on `16_prueba_tolerancias_10min.stl`. |

---

## 5. Bambu Lab A1 Printing & Assembly Profile

- **Material:** PETG (dry before printing if stringy).
- **Nozzle / Layer height:** `0.4 mm` nozzle, **`0.20 mm`** layer height.
- **Strength:** **4–5 perimeters (walls)**, **25–30 % gyroid infill** (prioritizes torsional stiffness around rail bores and dovetails).
- **Supports:** Minimal/none required — every STL in `exports/stl_bambu_a1/` is pre-oriented flat on `Z = 0` (`12_carro_tope_lateral_x` laid on its back face; `14_suplemento_bloque_v90` stood on its end face; `02`/`05` clamp caps flipped flat). Use **normal snug supports only if desired** on horizontal `Ø 10 mm` rod bores (`01`, `03`, `06`, `10`).
- **Self-aligning assembly order:**
  1. Print and test-fit [`16_prueba_tolerancias_10min.stl`](../exports/stl_bambu_a1/16_prueba_tolerancias_10min.stl).
  2. Install all **23 brass heat-set inserts** (`8× M4*6*6`, `2× M4*4*6`, `13× M3*6*5`) straight with a soldering iron tip.
  3. Seat `4× LM10UU` bearings in `10_carro_base_lm10uu` + `2× 623ZZ` in `08_puente_guia_broca`.
  4. Thread both `Ø 10 × 450 mm` rods through `C2`, `C1`, `07_tope_profundidad`, `08_puente_guia_broca`, `10_carro_base_lm10uu`, and `06_bloque_trasero_varillas` on your flat `~500 × 140 mm` base **before** driving the base mounting screws — guarantees dead-parallel rails.
  5. Install Dremel 4250, slide a `Ø 3 mm` bit into the `623ZZ` guide, loosen `C2` cradle calibration bolts briefly so it relaxes onto zero stress, then re-tighten.

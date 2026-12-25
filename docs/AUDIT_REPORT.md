# CAD & DFM Audit Report — Rev 2 (`dremel_4250_assembly.step`)

> **Date:** 2026-12-25
> **Tooling:** Build123d `0.12.0` / OpenCASCADE `OCP`, `gemcad_check_step` (`checks=["dfm"]`, `process="fdm"`, `nozzle_width_mm=0.4`), and `trimesh` STL watertightness check.
> **Final Verdict:** **PASS — `35/35` valid closed B-Rep solids, `0` open shells, `0/595` collisions, `0` blatant defects, `17/17` watertight STLs (`≤ 132 mm`).**

---

## 1. Defects Caught & Fixed During Rev 1 Iterations

| ID | Part(s) | Initial Audit Finding | Root Cause | Fix Applied (Verified) |
|---|---|---|---|---|
| **C1** | `10_carro_base_lm10uu` ↔ `11_carro_mesa_elevadora_z` | **`473.76 → 300.00 → 220.00 mm³`** solid overlap | (a) Dovetail connecting tab (`15 mm`) clipped pillar lips; (b) pillar gusset (`Z = 55`) touched nut arm (`Z = 53.5`); (c) nut arm (`Y = -58 ± 9`) overlapped `-Y` pillar (`Y = -50`) by `1.0 mm` | Narrowed tab to `12.6 mm`; lowered gussets to `Z = 49 mm`; shifted `Z_SCREW_Y` to `-59.5 mm` with `16 mm` nut arm (`Y = -67.5..-51.5`, **`1.5 mm` clear**) → **`0.000 mm³`** |
| **C2** | `11_carro_mesa_elevadora_z` ↔ `12_carro_tope_lateral_x` | **`13.98 → 2.93 mm³`** corner pinch inside X-dovetail | Different groove/tongue depths (`5.1` vs `4.6`) shifted the `60°` angled side-wall slope | Added `trim_bottom=0.4 mm` to `make_dovetail_xz_cut` so both male/female walls share identical `60°` slope (`depth=5.0`, `clearance=0.25/side`) → **`0.000 mm³`** |
| **C3** | `04_cabezal_trasero_cuna_ajustable` | **`0.30 mm`** paper-thin wall (`blatant_defect`) at `Y = ±25.5` | Side calibration access cutout reached inward to `25.5 mm`, only `0.30 mm` from `50.4 mm` bore (`25.2 mm`) | Shifted cutout outward (`Y = ±37.5`, width `16 mm` → starts at `29.5 mm`), leaving **`4.30 mm` solid wall** around Dremel bore and `2.65 mm` floor under `M4*6*6` inserts |
| **C4** | `11_carro_mesa_elevadora_z` | **`31.5 %`** unsupported downward overhang (`blatant_defect`) | Male Z-dovetail runners extended `4 mm` below `z_bot` (`52.5 mm`), lifting the table off the print bed | Set `dt_runner`, connecting tab, nut arm, and `M6` pocket flush on `z_bot = 52.5 mm` so the entire bottom face prints flat on the Bambu Lab A1 bed → **`0` blatant defects** |
| **C5** | Print orientation (`12`, `14`) | Suboptimal flat-bed contact for dovetail fence & V-block | `12_carro_tope_lateral_x` rested on its narrow dovetail tongue; `14_suplemento_bloque_v90` had bottom pins | Rotated `12` by `(90, 0, 0)` (flat back face) and `14` by `(0, 90, 0)` (flat end face) in `print_specs` |
| **C6** | `C2` bore profile (**Rev 2**) | Flat-sided `RectangleRounded` mismatched curved Dremel 4250 shell | Needed true curved front-on contour | Replaced with **Lamé superellipse (`50.4 × 57.6`, `p = 2.35`)** verified from `dremel_4250_front_1..3.jpg` + added 6-min **`17_galga_perfil_dremel_c1_c2.stl`** |
| **C7** | Industrial styling & print orientation (**Rev 2**) | Boxy rectangular Rev 1 caps & blocks | Aesthetic/ergonomic upgrade needed without sacrificing printability | Added concentric horseshoe arches (`02`/`04`/`05` oriented flat on `-X` face for continuous XY hoop strength!), 45° A-frame rail blocks, truss window guide bridge, arched bow clamp, engraved 5 mm scale, 5-lobe ergonomic star-grip handwheels, and Anthracite/Cobalt/Orange palette |

---

## 2. Final Rev 1 Verification Scorecard

| Check | Result | Notes |
|---|---|---|
| Total solids in `.STEP` | **`35`** | 15 printable PETG solids + 20 reference hardware/workpiece solids (`2.48 MB`, `450 × 137 × 109.5 mm`) |
| B-Rep validity (`BRepCheck_Analyzer`) | **`35 / 35` valid** | `0` invalid solids, `0` open shells |
| Exhaustive interference audit | **`0 / 595` collisions** | `interference_free = True`, `partial_audit = False` |
| Blatant DFM defects (`fdm`, `0.4 mm`) | **`0`** | Remaining heuristic warnings are assembled-orientation overhangs on horizontal bores/caps that print flat in `exports/stl_bambu_a1/` |
| Minor edge heuristics (`06`, `15`) | **Accepted (cosmetic details)** | `1.163 mm` at 45° corner bevel of recessed styling panel on `06`; `0.85 mm` at `0.75 mm` radial index tick notch on handwheels (`15`) — zero structural impact |
| Printable STLs (`exports/stl_bambu_a1/`) | **`17 / 17` watertight** | Max bounding box **`110 × 125 × 83.5 mm`** (`10_carro_base_lm10uu.stl`) — fits Bambu Lab A1 (`256 × 256 mm`) easily |
| Visual XZ cross-section inspection | **PASS** | Verified horseshoe superellipse `C2`, circular `C1`, truss guide bridge, arched bow clamp, 5-lobe handwheels, and coaxial alignment across `Ø 3 mm` bit & `15 × 30 mm` strip |

---

## 3. Printable STL Inventory (`exports/stl_bambu_a1/`)

| # | Filename | Print BBox (mm) | Watertight |
|---:|---|---|---|
| 01 | `01_cabezal_delantero_base.stl` | `22.0 × 132.0 × 70.8` | YES |
| 02 | `02_cabezal_delantero_tapa.stl` | `20.2 × 55.0 × 14.0` | YES |
| 03 | `03_cabezal_trasero_base.stl` | `24.0 × 132.0 × 38.0` | YES |
| 04 | `04_cabezal_trasero_cuna_ajustable.stl` | `34.2 × 84.0 × 22.0` | YES |
| 05 | `05_cabezal_trasero_tapa.stl` | `36.0 × 84.0 × 22.0` | YES |
| 06 | `06_bloque_trasero_varillas.stl` | `18.0 × 132.0 × 34.0` | YES |
| 07 | `07_tope_profundidad.stl` | `25.0 × 33.9 × 12.0` | YES |
| 08 | `08_puente_guia_broca.stl` | `80.1 × 100.0 × 20.0` | YES |
| 09 | `09_puente_guia_tapa_623zz.stl` | `19.0 × 36.0 × 4.0` | YES |
| 10 | `10_carro_base_lm10uu.stl` | `110.0 × 125.0 × 83.5` | YES |
| 11 | `11_carro_mesa_elevadora_z.stl` | `103.0 × 111.5 × 29.0` | YES |
| 12 | `12_carro_tope_lateral_x.stl` | `100.0 × 19.1 × 15.0` | YES |
| 13 | `13_carro_puente_prensa.stl` | `16.0 × 70.0 × 12.0` | YES |
| 14 | `14_suplemento_bloque_v90.stl` | `22.1 × 48.0 × 50.0` | YES |
| 15 | `15_volante_m6_graduado.stl` *(print ×2)* | `27.3 × 28.0 × 13.0` | YES |
| 16 | `16_prueba_tolerancias_10min.stl` *(print first)* | `55.0 × 35.0 × 12.0` | YES |
| 17 | `17_galga_perfil_dremel_c1_c2.stl` *(print first)* | `104.0 × 70.0 × 4.0` | YES |

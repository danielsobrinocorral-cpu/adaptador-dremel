# CAD & DFM Audit Report — Rev 3 (`dremel_4250_assembly.step`)

> **Date:** 2026-12-25
> **Tooling:** Build123d `0.12.0` / OpenCASCADE `OCP`, `gemcad_check_step` (`checks=["dfm"]`, `process="fdm"`, `nozzle_width_mm=0.4`), and `trimesh` STL watertightness & overhang audit.
> **Final Verdict:** **PASS — `35/35` valid closed B-Rep solids, `0` open shells, `0/595` collisions, `0` blatant defects, `0` `dfm_wall_thickness` warnings, `17/17` watertight zero-support STLs (`≤ 132 mm`, `>46°` ≤ `1.66 %` on every part).**

---

## 1. Defects & Enhancements Resolved (Rev 1 → Rev 2 → Rev 3)

| ID | Part(s) | Finding / Requirement | Root Cause / Motivation | Fix Applied (Verified) |
|---|---|---|---|---|
| **C1** | `10_carro_base_lm10uu` ↔ `11_carro_mesa_elevadora_z` | **`473.76 → 0.000 mm³`** overlap (Rev 1) | Dovetail tab/gusset/nut-arm clearance | Narrowed tab to `12.6 mm`, lowered gussets to `Z=49`, shifted `Z_SCREW_Y` to `-59.5 mm` (`1.5 mm` clear) → **`0.000 mm³`** |
| **C2** | `11_carro_mesa_elevadora_z` ↔ `12_carro_tope_lateral_x` | **`13.98 → 0.000 mm³`** pinch (Rev 1) | Different dovetail depths shifted `60°` slope | Added `trim_bottom=0.4 mm` so male/female `60°` slopes match exactly → **`0.000 mm³`** |
| **C3** | `04_cabezal_trasero_cuna_ajustable` | **`0.30 mm`** thin wall (Rev 1) | Calibration cutout clipped inner bore | Shifted cutout outward → **`4.30 mm` solid wall** |
| **C4** | `11_carro_mesa_elevadora_z` | **`31.5 %`** overhang (Rev 1) | Runners protruded below `z_bot` | Flushed bottom face to `z_bot=52.5 mm` + `45°` ramp under X-thrust block (Rev 3) → **`0.57 %`** (`>46°`) |
| **C5** | Print orientation (`01`–`09`, `12`, `14`) | Suboptimal bed faces (Rev 1–2) | `(0, 90, 0)` put recessed `+X` face down instead of flat `-X` | Fixed to **`(0, -90, 0)`** on `01`–`09`, `(90, 0, 0)` on `12`, `(0, 90, 0)` on `14` |
| **C6** | `C2` bore profile (Rev 2) | Flat `RectangleRounded` mismatched Dremel 4250 | Needed true curved front-on contour | **Lamé superellipse (`50.4 × 57.6`, `p = 2.35`, `+1.4 mm` offset)** + `17_galga_perfil_dremel_c1_c2.stl` |
| **C7** | Industrial styling (Rev 2) | Utility boxy Rev 1 blocks | Workstation 220 / Multi-Vise 2500 look | Horseshoe arches, A-frames, truss bridge, bow clamp, 5 mm scale, 5-lobe handwheels, Anthracite/Cobalt/Orange palette |
| **C8** | Support-free flat-bed pass (**Rev 3**) | `08` had `19.9 %` overhang; `01/03/06` recessed both sides; `10` floating upper Z-arm | Avoid supports completely on Bambu Lab A1 | Flushed `-X` coplanar flat on `01/03/06/08` (`08`: `19.9 % → 0.00 %`!), removed redundant upper Z-arm on `10` (`15a` raised to `Z=82.0`), styling panel on `+X` only |
| **C9** | `10_carro_base_lm10uu` (**Rev 3**) | Captured `LM10UU` bearings unrecoverable if print fails; heavy solid belly | Post-print bearing install/recovery + cut PETG mass | **Open-end `45°` teardrop `LM10UU` pockets** (`-X`/`+X`, `LM10UU_X1=304.6`, `X2=385.4`) + vertical pinch slits + **`45°`-roofed longitudinal lightening tunnel** (`−53.9 cm³` / `−68.5 g` solid). Verified **`0.000000 mm³`** linear extraction across `0..40 mm` for all 4 bearings; **`>46° = 0.42 %`** |
| **C10** | `12_carro_tope_lateral_x` (**Rev 3**) | `6 mm` fence felt fragile | Thicken + accept steel reinforcement rod | Thickened to **`11.0 mm`**, shifted M6 nut boss to `Y=26..34 mm`, added **`Ø 6.4 mm` `+Y`-peaked `45°` teardrop bore** (fits `Ø 6 mm` smooth steel rod or scrap `M6` threaded rod; `2.07 mm` solid barrier to M6 bore, `3.07 mm` to `hw_husillo_m6_x`). Overhangs in `(90, 0, 0)`: **`7.07 % → 0.17 %`** |

---

## 2. Final Rev 3 Verification Scorecard

| Check | Result | Notes |
|---|---|---|
| Total solids in `.STEP` | **`35`** | 15 printable PETG solids + 20 reference hardware/workpiece solids (`450.0 × 139.5 × 110.7 mm`) |
| B-Rep validity (`BRepCheck_Analyzer`) | **`35 / 35` valid** | `0` invalid solids, `0` open shells |
| Exhaustive interference audit | **`0 / 595` collisions** | `interference_free = True`, `partial_audit = False`, `max_interference_volume_mm3 = 0.0` |
| Blatant DFM defects (`fdm`, `0.4 mm`) | **`0`** | `0` `dfm_wall_thickness` warnings; assembled-pose `heuristic_violation` overhangs reflect Z-up hardware/rotated parts |
| `LM10UU` linear extraction/insertion sweep | **`4 / 4` PASS** | `0.000000 mm³` collision along `0..40 mm` outward (`-X` front, `+X` rear) |
| Printable STLs (`exports/stl_bambu_a1/`) | **`17 / 17` watertight** | All `volume > 0`, max bbox `110.0 × 125.0 × 77.5 mm` (`≤ 132 mm` on `01/03/06`), **`>46°` ≤ `1.66 %` on every STL** |
| Visual XZ cross-section inspection | **PASS** | Confirmed `45°` belly tunnel on `10`, open-end `LM10UU` bores, teardrop steel-rod bore on `12`, coaxial `Ø 3 mm` alignment |

---

## 3. Printable Rev 3 STL Inventory (`exports/stl_bambu_a1/`)

| # | Filename | Print BBox (mm) | Vol. (`cm³`) | `>45°` | `>46°` | Watertight |
|---:|---|---|---:|---:|---:|:---:|
| 01 | `01_cabezal_delantero_base.stl` | `70.8 × 132.0 × 22.0` | `103.00` | `1.37 %` | `1.29 %` | YES |
| 02 | `02_cabezal_delantero_tapa.stl` | `20.2 × 55.0 × 14.0` | `6.84` | `1.79 %` | `1.66 %` | YES |
| 03 | `03_cabezal_trasero_base.stl` | `38.0 × 132.0 × 24.0` | `94.84` | `1.57 %` | `1.47 %` | YES |
| 04 | `04_cabezal_trasero_cuna_ajustable.stl` | `34.2 × 84.0 × 22.0` | `27.25` | `1.52 %` | `1.45 %` | YES |
| 05 | `05_cabezal_trasero_tapa.stl` | `36.0 × 84.0 × 22.0` | `22.38` | `1.12 %` | `1.04 %` | YES |
| 06 | `06_bloque_trasero_varillas.stl` | `34.0 × 132.0 × 18.0` | `49.44` | `1.70 %` | `1.60 %` | YES |
| 07 | `07_tope_profundidad.stl` | `25.0 × 33.9 × 12.0` | `5.87` | `1.36 %` | `1.29 %` | YES |
| 08 | `08_puente_guia_broca.stl` | `80.1 × 100.0 × 20.0` | `49.92` | **`0.00 %`** | **`0.00 %`** | YES |
| 09 | `09_puente_guia_tapa_623zz.stl` | `19.0 × 36.0 × 4.0` | `1.84` | **`0.00 %`** | **`0.00 %`** | YES |
| 10 | `10_carro_base_lm10uu.stl` | `110.0 × 125.0 × 77.5` | `326.62` | `3.01 %` | **`0.42 %`** | YES |
| 11 | `11_carro_mesa_elevadora_z.stl` | `103.0 × 111.5 × 29.5` | `93.45` | `0.58 %` | **`0.57 %`** | YES |
| 12 | `12_carro_tope_lateral_x.stl` | `100.0 × 19.1 × 19.0` | `14.81` | **`0.17 %`** | **`0.17 %`** | YES |
| 13 | `13_carro_puente_prensa.stl` | `16.0 × 70.0 × 12.0` | `11.24` | **`0.00 %`** | **`0.00 %`** | YES |
| 14 | `14_suplemento_bloque_v90.stl` | `22.1 × 48.0 × 50.0` | `33.05` | `0.24 %` | **`0.23 %`** | YES |
| 15 | `15_volante_m6_graduado.stl` *(print ×2)* | `27.3 × 28.0 × 13.0` | `5.77` | `0.69 %` | `0.69 %` | YES |
| 16 | `16_prueba_tolerancias_10min.stl` *(print first)* | `55.0 × 35.0 × 12.0` | `20.42` | **`0.00 %`** | **`0.00 %`** | YES |
| 17 | `17_galga_perfil_dremel_c1_c2.stl` *(print first)* | `104.0 × 70.0 × 4.0` | `16.61` | **`0.00 %`** | **`0.00 %`** | YES |

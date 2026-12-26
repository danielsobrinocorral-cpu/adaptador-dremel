# CONTEXT.md — Project State & Cross-Device Handoff

> **Last updated:** 2026-12-26 (**Rev 3 Complete + Shaded-with-Edges 30 s 1080p Video & Upgraded 8-Page Dremel QSG Manual!** `35/35` valid closed B-Rep solids, `0` open shells, `0/595` collisions, `0` blatant defects, `17/17` watertight flat-oriented Bambu Lab A1 STLs `≤ 132 mm`)
> **Current phase:** Phase 4B — Order HTA3D Hardware & Print Fit Gauges (`17_galga_perfil_dremel_c1_c2.stl` + `16_prueba_tolerancias_10min.stl`)
> **CAD status:** **Rev 3 VERIFIED** ([`cad/dremel_4250_assembly.step`](./cad/dremel_4250_assembly.step) | [`scripts/dremel_4250_torno_horizontal.py`](./scripts/dremel_4250_torno_horizontal.py) | [`exports/stl_bambu_a1/`](./exports/stl_bambu_a1/)) · Tag: `rev3-printable` (`rev2-styling` preserved)

---

## Progress Checklist

- [x] **Phase 0 — Project Setup & Repo Sync:** Organized repository matching Antigravity cross-device structure (`AGENTS.md`, `CONTEXT.md`, `README.md`, `docs/`, `scripts/`, `cad/`, `exports/stl_bambu_a1/`, `.agents/rules/`), portable relative export paths, pushed to `https://github.com/danielsobrinocorral-cpu/adaptador-dremel.git`.
- [x] **Phase 1 — Concept & Requirements (`/plan` + `/grill-me`):** Locked modular twin-rail architecture (`≤ 20 €` all-in budget), `140 mm` carriage stroke, sliding `2× 623ZZ` drill guide bridge, open-backed X–Z `M6` fine leadscrew carriage, exterior split clamps (`C1` + `C2`, *EZ Twist* kept on), scrap workshop base (`~500 × 140 mm`), PETG + owned brass inserts (`M3`/`M4`).
- [x] **Phase 2 — Mobile Checklist & Hardware Pricing:** Generated 3-page mobile checklist PDF ([`docs/references/checklist_dremel_4250_movil.pdf`](./docs/references/checklist_dremel_4250_movil.pdf)) and verified HTA3D.com prices (`Ø 10 mm` rods, `LM10UU`, `623ZZ`).
- [x] **Phase 3 — 105 mm Photogrammetry & Inventory:** Analyzed calibrated 24 MP photos (`lateral`, `superior`, `inferior` w/ `100.0 mm` caliper scale) + front photos (`dremel_4250_front_1..3.jpg`) + workpiece (`15 × 30 mm` plywood, dual asymmetric M3 rods) + `Craftomat DIN 340` (`100/66 mm`) bit + real brass insert kit (`M4*6*6`, `M4*4*6`, `M3*6*5`; no `M5`).
- [x] **Phase 4A — Parametric CAD Rev 1 → Rev 2 → Rev 3:**
  - **Rev 2 (`rev2-styling`):** True Lamé superellipse (`p = 2.35`), Dremel Workstation 220 / Multi-Vise 2500 palette & styling, `17_galga_perfil_dremel_c1_c2.stl`.
  - **Rev 3 (`rev3-printable`):** Zero-support flat-on-bed redesign across all 17 printable parts (`-X` coplanar flat on `01/03/06/08`; flat belly + `45°` lightening tunnel + **open-end recoverable `LM10UU` teardrop bores** verified `0.000 mm³` linear extraction on `10`; `45°` ramp on `11`; **`11 mm` reinforced `12_carro_tope_lateral_x` with `Ø 6.4 mm` `+Y`-peaked teardrop steel-rod bore** dropping overhangs to **`0.17 %`**). Verified `35/35` valid closed B-Rep solids, `0/595` collisions, `0` blatant defects, `17/17` watertight STLs (`>46°` ≤ `1.66 %` on every part).
  - **Purchase & Hours PDF:** Generated clickable 2-page A4 PDF ([`docs/references/lista_compra_y_horas_dremel_4250.pdf`](./docs/references/lista_compra_y_horas_dremel_4250.pdf)) with direct HTA3D / Leroy Merlin / Brico Depôt / Obramat / Maor links + full work time log.
  - **Assembly Animation & Official Dremel-Style Manual:** Rendered real Rev 3 B-Rep assembly choreography in **Blender 5.3 EEVEE with GPv3 `LINEART` (Shaded with Edges)** (`ensamblaje_dremel_4250.mp4` `1920×1080 Full HD · 30 s · 24 fps · H.264 · 5.86 MB` + `ensamblaje_dremel_4250.gif` `640×360 · 120 frames · 4.10 MB`) and updated the **8-page A4 manual** ([`docs/references/manual_montaje_dremel_4250.pdf`](./docs/references/manual_montaje_dremel_4250.pdf), `3.72 MB`) matching the official Dremel Quick Start Guide (duotone mosaic cover, faceted blue frames, pure-white RGBA Shaded+Edges cutouts, coaxial exploded view w/ exact leader lines, authentic warm-taupe Dremel tables on Pages 4 & 7, real CAD drill-usage render on Page 7).
- [ ] **Phase 4B — Order Hardware & Print Fit Gauges (Next Active Step):** Place HTA3D order + buy `1× M6 × 1 m` threaded rod & nuts (using PDF links), print [`exports/stl_bambu_a1/17_galga_perfil_dremel_c1_c2.stl`](./exports/stl_bambu_a1/17_galga_perfil_dremel_c1_c2.stl) (~6 min) and [`exports/stl_bambu_a1/16_prueba_tolerancias_10min.stl`](./exports/stl_bambu_a1/16_prueba_tolerancias_10min.stl) (~10 min) in PETG on Bambu Lab A1, and record `±0.1 mm` fit deltas in [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md).
- [ ] **Phase 5 — Full PETG Print, Heat-Set Assembly, Calibration & Live Drilling Test:** Print remaining 15 STLs (`~5–8 h` unattended, **0 supports**), prepare `~500 × 140 mm` base, cut `M6` threaded rod (3 cuts: Z, X, `12` reinforcement), install `23` brass inserts, self-align rods, insert `4× LM10UU` + `2× 623ZZ`, trim `C2` cradle for dead-zero coaxiality, test-drill `15 × 30 mm` plywood, log final real work hours in [`docs/BOM_AND_TIME_LOG.md`](./docs/BOM_AND_TIME_LOG.md).

---

## Key Engineering Observations

1. **Existing `DIN 340` drill bit cannot reach `100 mm` in one pass:** Package photo ([`docs/photos/drill_bit_din340_100mm.jpg`](./docs/photos/drill_bit_din340_100mm.jpg)) confirms **`100 mm` total / `66 mm` flute**. Minus `~22 mm` collet grip, usable projection is **`~78 mm`** (practical depth **`~65–70 mm`**). The bed provides **`~140 mm` carriage travel** so both the current `DIN 340` (`~70 mm`) and a future **`DIN 1869` (`155–190 mm` → `100 mm` real depth)** work without redesign.
2. **Dremel 4250 vents corrected by user:** User flagged that initial sketch zones overlapped side vents. Calibrated `lateral`/`superior`/`inferior` 105 mm photos located the **exact two solid exterior clamping zones**:
   - `C1` (*EZ Twist* collar): `X_dremel = 16–30 mm`, `Ø 26.8 mm` circular.
   - `C2` (`"4250"` solid mid-body): `X_dremel = 117–139 mm`, `50.4 × 57.6 mm` (`p = 2.35` superellipse, `+1.4 mm` vertical offset), clear of blue ON/OFF switch (`75–107 mm`) and rear vents (`148–190 mm`).
3. **Budget-verified `Ø 10 mm` twin rails:** At `~280 mm` free span between `C1` and rear rod block, twin AISI 304 `Ø 10 mm` rods deflect only **`~0.012 mm`** under `20 N` thrust while keeping total HTA3D cost + shipping around **`~14.50 €`** (fitting the `≤ 20 €` all-in ceiling).
4. **Owned brass insert kit (no `M5`):** Adapted 100% of threaded joints to the user's real kit: `8× M4*6*6`, `2× M4*4*6`, `13× M3*6*5`, plus `4×` standard `M6` hex nuts.
5. **Single `M6 × 1 m` rod supplies 3 cuts:** Z-leadscrew (`~80 mm`), X-leadscrew (`~40 mm`), and `12_carro_tope_lateral_x` internal steel-rod stiffener (`~98 mm` inside `Ø 6.4 mm` teardrop bore).

---

## Hardware & Design Decisions Log

| Decision | Options Considered | Chosen | Date / Rationale |
|---|---|---|---|
| Machine scope | Boring-only vs. Modular lathe-ready vs. Full mini-lathe Day 1 | **Modular horizontal boring bed (lathe-ready twin rails)** | 2026-12-25 — Solves end-grain boring now; tailstock/tool-rest can bolt onto same rails later |
| Workpiece range | Fixed centered vs. Variable rectangular/round + asymmetric | **Variable sections (`15×30 mm` current) + asymmetric offsets** | 2026-12-25 — Drives fine X–Z carriage + removable 90° V-block |
| Drill depth & guide | Compact `70 mm` vs. Long `140 mm` ± guide bridge | **Long `~140 mm` stroke + removable sliding `2× 623ZZ` guide bridge** | 2026-12-25 — Supports current `DIN 340` (`~70 mm`) and future `DIN 1869` (`100 mm`) without whirling |
| Linear rail system & budget | Steel box tube vs. `Ø 12` / `Ø 10` / `Ø 8` smooth rods (HTA3D) | **`2× Ø 10 × 450 mm` AISI 304 + `4× LM10UU` + `2× 623ZZ` (~14.50 € w/ shipping)** | 2026-12-25 — Best stiffness/cost ratio inside `≤ 20 €` **all-in** budget (verified on HTA3D.com) |
| Workshop base | Narrow vise-mounted steel vs. Flat scrap base vs. Footed rods | **Flat scrap base (`~500 × 140 mm`, plywood `≥15 mm` or steel, `0 €`) clamped to bench** | 2026-12-25 — Self-aligns twin rods before bolting down |
| Carriage X–Z positioning | Slotted clamps vs. Shim blocks vs. `M6` fine leadscrews | **Fine `60°` dovetails driven by `M6 × 1.0` threaded rod + 10-tick handwheels (`0.1 mm`/tick)** | 2026-12-25 — Repeatable asymmetric hole placement (`1 rev = 1.0 mm`) |
| Dremel 4250 clamping | Bare `3/4"-12` thread + rear vs. Dual exterior split clamps | **Dual exterior split clamps (`C1` EZ Twist + `C2` solid mid-body w/ `±2 mm` calibration cradle)** | 2026-12-25 — Fast install/remove without removing *EZ Twist* cap; zero blocked vents/controls |
| Dremel 4250 mid-body profile (`C2`) | Rounded rectangle vs. True Lamé superellipse | **Lamé superellipse (`50.4 × 57.6 mm`, `p = 2.35`, `+1.4 mm` Z-offset) + horseshoe shell** | 2026-12-25 (Rev 2) — Matches `dremel_4250_front_1..3.jpg` silhouette continuously; prints flat on `-X` face |
| Support-free printability | Supports vs. Coplanar flat-bed faces + teardrops | **Zero-support redesign across all 17 STLs (`>46°` ≤ `1.66 %`)** | 2026-12-25 (Rev 3) — Flushed `-X` faces (`01/03/06/08`), belly tunnel (`10`), `45°` ramp (`11`), `(0, -90, 0)` orientation |
| `LM10UU` assembly & recovery | Captured closed bores vs. Open-end slide-in pockets | **Open-end teardrop `LM10UU` pockets (`-X`/`+X`) + `45°` belly lightening tunnel** | 2026-12-25 (Rev 3) — Post-print insert/recovery (`0.000 mm³` sweep collision); saves `53.9 cm³` (`~68.5 g` solid PETG) |
| X-fence stiffness (`12`) | `6 mm` plastic vs. `11 mm` + square bar vs. `11 mm` + round rod | **`11 mm` fence + `Ø 6.4 mm` `+Y`-peaked teardrop steel-rod bore** | 2026-12-25 (Rev 3) — Uses scrap `M6` threaded rod or `Ø 6 mm` smooth rod; `0.17 %` overhang on `Rx(+90°)` |

---

## Work Time-Tracking Snapshot *(Full Log: [`docs/BOM_AND_TIME_LOG.md`](./docs/BOM_AND_TIME_LOG.md))*

- **Logged active engineering/design time:** **`2 h 45 min`** (`1 h 00 min` spec/grill-me/HTA3D + `2 min` mobile PDF + `25 min` Rev 1 CAD/DFM + `10 min` Git repo setup + `15 min` Rev 2 superellipse/styling + `34 min` Rev 3 support-free redesign/STLs/purchase PDF + `11 min` Blender 5.3 animation & initial manual + `8 min` 8-page official Dremel QSG booklet restyle).
- **User prep time (photos/caliper):** *Add your actual minutes in `docs/BOM_AND_TIME_LOG.md`.*
- **Estimated remaining active labor:** **`~2 h 05 min – 2 h 50 min`** (`~5–8 h` unattended Bambu Lab A1 PETG printing + HTA3D shipping).

---

## Session Handoff Log

| Date | Machine | Summary of Work | Next Step |
|---|---|---|---|
| 2026-12-25 | Local Windows PC | Completed `/plan` + `/grill-me` interview (`12:01–13:02`, `1 h 00 min`), inspected workpiece (`15×30 mm` plywood) & `DIN 340` drill bit (`100/66 mm`), priced HTA3D hardware inside `≤ 20 €` all-in budget, and generated 3-page mobile checklist PDF (`checklist_dremel_4250_movil.pdf`). | Take calibrated 105 mm photos + upload brass insert kit photo. |
| 2026-12-25 | Local Windows PC | Processed calibrated `lateral`/`superior`/`inferior` 105 mm photos (`100.0 mm` caliper) + `brass_inserts_m2_m4_kit.jpg`; built parametric Build123d CAD (`Rev 1`), verified `35/35` valid B-Rep solids / `0/595` collisions / `0` blatant defects / `16/16` watertight STLs. | Organize repo and push to GitHub. |
| 2026-12-25 | Local Windows PC | Reorganized workspace into standard Antigravity repo (`AGENTS.md`, `CONTEXT.md`, `README.md`, `.agents/rules/`, `docs/`, `scripts/`, `cad/`, `exports/stl_bambu_a1/`), initialized `main`, and pushed to `danielsobrinocorral-cpu/adaptador-dremel`. | True Dremel profile & styling pass. |
| 2026-12-25 | Local Windows PC | **Rev 2 (`rev2-styling`):** Extracted true curved Dremel 4250 superellipse (`p = 2.35`) from `dremel_4250_front_1..3.jpg`; applied Dremel Workstation 220 / Multi-Vise 2500 industrial styling; added `17_galga_perfil_dremel_c1_c2.stl`. Verified `35/35` valid, `0/595` collisions, `17/17` watertight STLs. | Support-free printability & user feedback pass. |
| 2026-12-25 | Local Windows PC | **Rev 3 (`rev3-printable`):** Flushed `-X` faces (`01/03/06/08`), added `45°` ramp (`11`), removed floating upper Z-arm, added `45°` belly lightening tunnel (`−53.9 cm³`) + open-end recoverable `LM10UU` teardrop bores (`10`, `0.000 mm³` linear extraction verified), reinforced `12_carro_tope_lateral_x` to `11 mm` with `Ø 6.4 mm` `+Y`-peaked teardrop steel-rod bore (`0.17 %` overhang), exported all **17/17 watertight STLs** (`>46°` ≤ `1.66 %`), generated clickable 2-page A4 purchase & working-hours PDF ([`lista_compra_y_horas_dremel_4250.pdf`](./docs/references/lista_compra_y_horas_dremel_4250.pdf)), updated docs (`2 h 26 min` active logged), and pushed to GitHub. | Place HTA3D order, buy `M6 × 1 m` rod/nuts, print `17_galga` + `16_prueba`, record fit deltas. |
| 2026-12-26 | Local Windows PC | **8-Page Dremel Quick Start Guide Booklet Restyle:** Downloaded official Dremel QSG PDF reference, rendered 8 transparent-RGBA Blender 5.3 EEVEE stills composited onto pure `#FFFFFF` (zero rod erosion), generated 11 Dremel-blue duotone cover mosaic tiles, rebuilt `manual_montaje_dremel_4250.pdf` as an exact **8-page A4 booklet** matching the official Dremel style, visually verified all 8 pages (fixed Page 3 leader lines & Page 4 footer clearance), updated time log (`2 h 45 min` active), and pushed to GitHub. | Order HTA3D kit + print `17_galga` & `16_prueba` using the new Dremel-style manual. |
| 2026-12-26 | Local Windows PC | **Shaded-with-Edges 30 s 1080p Video & PDF Fixes *(no hour change — just for fun)*:** Upgraded `ensamblaje_dremel_4250.mp4` to **`1920×1080 Full HD · 30 s · 24 fps`** (`5.86 MB`) and `ensamblaje_dremel_4250.gif` (`4.10 MB`) with Blender 5.3 GPv3 `LINEART` edge lines. Fixed all 5 PDF critiques in `manual_montaje_dremel_4250.pdf` (`3.72 MB`): Shaded+Edges renders, coaxial exploded view bearings, exact Page 3 SVG leader lines, authentic flat warm-taupe Dremel tables (Pages 4 & 7), and real CAD drill-usage render (Page 7). Kept `docs/BOM_AND_TIME_LOG.md` untouched at **`2 h 45 min`**. | Order HTA3D kit + print `17_galga` & `16_prueba` using the updated manual & video. |

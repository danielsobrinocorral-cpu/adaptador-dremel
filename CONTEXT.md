# CONTEXT.md — Project State & Cross-Device Handoff

> **Last updated:** 2026-12-25 (**Rev 2 Complete — True Dremel 4250 Superellipse `p = 2.35` + Dremel Industrial Styling!** `35/35` valid closed B-Rep solids, `0` open shells, `0/595` collisions, `0` blatant defects, `17/17` watertight flat-oriented Bambu Lab A1 STLs `≤ 132 mm`)
> **Current phase:** Phase 4B — Print Fit Gauges (`17_galga_perfil_dremel_c1_c2.stl` + `16_prueba_tolerancias_10min.stl`) & Order HTA3D Hardware
> **CAD status:** **Rev 2 VERIFIED** ([`cad/dremel_4250_assembly.step`](./cad/dremel_4250_assembly.step) | [`scripts/dremel_4250_torno_horizontal.py`](./scripts/dremel_4250_torno_horizontal.py) | [`exports/stl_bambu_a1/`](./exports/stl_bambu_a1/))

---

## Progress Checklist

- [x] **Phase 0 — Project Setup & Repo Sync:** Organized repository matching Antigravity cross-device structure (`AGENTS.md`, `CONTEXT.md`, `docs/`, `scripts/`, `cad/`, `exports/stl_bambu_a1/`, `.agents/rules/`), portable relative export paths, pushed to `https://github.com/danielsobrinocorral-cpu/adaptador-dremel.git`.
- [x] **Phase 1 — Concept & Requirements (`/plan` + `/grill-me`):** Locked modular twin-rail architecture (`≤ 20 €` all-in budget), `140 mm` carriage stroke, sliding `2× 623ZZ` drill guide bridge, open-backed X–Z `M6` fine leadscrew carriage, exterior split clamps (`C1` + `C2`, *EZ Twist* kept on), scrap workshop base (`~500 × 140 mm`), PETG + owned brass inserts (`M3`/`M4`).
- [x] **Phase 2 — Mobile Checklist & Hardware Pricing:** Generated 3-page mobile checklist PDF ([`docs/references/checklist_dremel_4250_movil.pdf`](./docs/references/checklist_dremel_4250_movil.pdf)) and verified HTA3D.com prices (`Ø 10 mm` rods, `LM10UU`, `623ZZ`).
- [x] **Phase 3 — 105 mm Photogrammetry & Inventory:** Analyzed calibrated 24 MP photos (`lateral`, `superior`, `inferior` w/ `100.0 mm` caliper scale) + front photos (`dremel_4250_front_1..3.jpg`) + workpiece (`15 × 30 mm` plywood, dual asymmetric M3 rods) + `Craftomat DIN 340` (`100/66 mm`) bit + real brass insert kit (`M4*6*6`, `M4*4*6`, `M3*6*5`; no `M5`).
- [x] **Phase 4A — Parametric CAD Rev 1 & Rev 2 (True Profile + Dremel Styling):** Replaced `RectangleRounded` with verified **Lamé superellipse (`p = 2.35`)** from `dremel_4250_front_1..3.jpg`; applied Dremel Workstation 220 / Multi-Vise 2500 industrial styling (horseshoe arches, chamfered A-frames, truss guide bridge window, arched bow clamp bridge, engraved 5 mm Z-table scale, 5-lobe ergonomic star-grip handwheels, Anthracite/Cobalt/Orange palette); added 6-min **`17_galga_perfil_dremel_c1_c2.stl`**; verified `35/35` valid, `0/595` collisions, `0` blatant defects, `17/17` watertight STLs.
- [ ] **Phase 4B — Fit Gauges & HTA3D Order (Next Active Step):** Print [`exports/stl_bambu_a1/17_galga_perfil_dremel_c1_c2.stl`](./exports/stl_bambu_a1/17_galga_perfil_dremel_c1_c2.stl) (~6 min) and [`exports/stl_bambu_a1/16_prueba_tolerancias_10min.stl`](./exports/stl_bambu_a1/16_prueba_tolerancias_10min.stl) (~10 min) in PETG on Bambu Lab A1, record `±0.1 mm` fit deltas in [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md), and order HTA3D kit.
- [ ] **Phase 5 — Full PETG Print, Heat-Set Assembly, Calibration & Live Drilling Test:** Print remaining 15 STLs (`~5–8 h` unattended), prepare `~500 × 140 mm` base, cut `M6` threaded rod, install `23` brass inserts, self-align rods, trim `C2` cradle for dead-zero coaxiality against `623ZZ`, test-drill `15 × 30 mm` plywood, log final real work hours in [`docs/BOM_AND_TIME_LOG.md`](./docs/BOM_AND_TIME_LOG.md).

---

## Key Engineering Observations

1. **Existing `DIN 340` drill bit cannot reach `100 mm` in one pass:** Package photo ([`docs/photos/drill_bit_din340_100mm.jpg`](./docs/photos/drill_bit_din340_100mm.jpg)) confirms **`100 mm` total / `66 mm` flute**. Minus `~22 mm` collet grip, usable projection is **`~78 mm`** (practical depth **`~65–70 mm`**). The bed provides **`~140 mm` carriage travel** so both the current `DIN 340` (`~70 mm`) and a future **`DIN 1869` (`155 mm` → `100 mm` real depth)** work without redesign.
2. **Dremel 4250 vents corrected by user:** User flagged that initial sketch zones overlapped side vents. Calibrated `lateral`/`superior`/`inferior` 105 mm photos located the **exact two solid exterior clamping zones**:
   - `C1` (*EZ Twist* collar): `X_dremel = 16–30 mm`, `Ø 26.8 mm` circular.
   - `C2` (`"4250"` solid mid-body): `X_dremel = 117–139 mm`, `50.4 × 57.6 mm` (`R = 16 mm`, `+1.4 mm` vertical offset), clear of blue ON/OFF switch (`75–107 mm`) and rear vents (`148–190 mm`).
3. **Budget-verified `Ø 10 mm` twin rails:** At `~280 mm` free span between `C1` and rear rod block, twin AISI 304 `Ø 10 mm` rods deflect only **`~0.012 mm`** under `20 N` thrust while keeping total HTA3D cost + shipping around **`~14–15 €`** (fitting the `≤ 20 €` all-in ceiling).
4. **Owned brass insert kit (no `M5`):** Adapted 100% of threaded joints to the user's real kit: `8× M4*6*6`, `2× M4*4*6`, `13× M3*6*5`, plus `4×` standard `M6` hex nuts.

---

## Hardware & Design Decisions Log

| Decision | Options Considered | Chosen | Date / Rationale |
|---|---|---|---|
| Machine scope | Boring-only vs. Modular lathe-ready vs. Full mini-lathe Day 1 | **Modular horizontal boring bed (lathe-ready twin rails)** | 2026-12-25 — Solves end-grain boring now; tailstock/tool-rest can bolt onto same rails later |
| Workpiece range | Fixed centered vs. Variable rectangular/round + asymmetric | **Variable sections (`15×30 mm` current) + asymmetric offsets** | 2026-12-25 — Drives fine X–Z carriage + removable 90° V-block |
| Drill depth & guide | Compact `70 mm` vs. Long `140 mm` ± guide bridge | **Long `~140 mm` stroke + removable sliding `2× 623ZZ` guide bridge** | 2026-12-25 — Supports current `DIN 340` (`~70 mm`) and future `DIN 1869` (`100 mm`) without whirling |
| Linear rail system & budget | Steel box tube vs. `Ø 12` / `Ø 10` / `Ø 8` smooth rods (HTA3D) | **`2× Ø 10 × 450 mm` AISI 304 + `4× LM10UU` + `2× 623ZZ` (~14–15 € w/ shipping)** | 2026-12-25 — Best stiffness/cost ratio inside `≤ 20 €` **all-in** budget (verified on HTA3D.com) |
| Workshop base | Narrow vise-mounted steel vs. Flat scrap base vs. Footed rods | **Flat scrap base (`~500 × 140 mm`, plywood `≥15 mm` or steel, `0 €`) clamped to bench** | 2026-12-25 — Self-aligns twin rods before bolting down |
| Carriage X–Z positioning | Slotted clamps vs. Shim blocks vs. `M6` fine leadscrews | **Fine `60°` dovetails driven by `M6 × 1.0` threaded rod + 10-tick handwheels (`0.1 mm`/tick)** | 2026-12-25 — Repeatable asymmetric hole placement (`1 rev = 1.0 mm`) |
| Dremel 4250 clamping | Bare `3/4"-12` thread + rear vs. Dual exterior split clamps | **Dual exterior split clamps (`C1` EZ Twist + `C2` solid mid-body w/ `±2 mm` calibration cradle)** | 2026-12-25 — Fast install/remove without removing *EZ Twist* cap; zero blocked vents/controls |
| Dremel 4250 mid-body profile (`C2`) | Rounded rectangle vs. True Lamé superellipse | **Lamé superellipse (`50.4 × 57.6 mm`, `p = 2.35`, `+1.4 mm` Z-offset) + horseshoe shell** | 2026-12-25 (Rev 2) — Matches `dremel_4250_front_1..3.jpg` silhouette continuously; prints flat on `-X` face |
| Industrial design styling | Utility boxy Rev 1 vs. Dremel Workstation 220 / Multi-Vise 2500 DNA | **Anthracite Slate / Cobalt Blue / Accent Orange + A-frames, truss bridge, bow clamp, 5-lobe handwheels, 5 mm scale** | 2026-12-25 (Rev 2) — Professional workshop look with zero support/strength compromise |

---

## Work Time-Tracking Snapshot *(Full Log: [`docs/BOM_AND_TIME_LOG.md`](./docs/BOM_AND_TIME_LOG.md))*

- **Logged active engineering/design time:** **`1 h 52 min`** (`1 h 00 min` spec/grill-me/HTA3D + `~25 min` Rev 1 CAD/DFM + `~10 min` Git repo setup + `~15 min` Rev 2 superellipse & Dremel styling overhaul).
- **User prep time (photos/caliper):** *Add your actual minutes in `docs/BOM_AND_TIME_LOG.md`.*
- **Estimated remaining active labor:** **`~2 h 15 min – 3 h 00 min`** (`~5–8 h` unattended Bambu Lab A1 PETG printing + HTA3D shipping).

---

## Session Handoff Log

| Date | Machine | Summary of Work | Next Step |
|---|---|---|---|
| 2026-12-25 | Local Windows PC | Completed `/plan` + `/grill-me` interview (`12:01–13:02`, `1 h 00 min`), inspected workpiece (`15×30 mm` plywood) & `DIN 340` drill bit (`100/66 mm`), generated comparison illustration, priced HTA3D hardware inside `≤ 20 €` all-in budget, logged initial work time estimate, and generated 3-page mobile checklist PDF (`checklist_dremel_4250_movil.pdf`). | Take calibrated 105 mm photos + upload brass insert kit photo. |
| 2026-12-25 | Local Windows PC | Processed calibrated `lateral`/`superior`/`inferior` 105 mm photos (`100.0 mm` caliper) + `brass_inserts_m2_m4_kit.jpg`; relocated `C1`/`C2` strictly off all vents/controls; built full parametric Build123d CAD (`Rev 1`), fixed 2 collisions + `0.30 mm` wall + Z-table overhang, verified `35/35` valid B-Rep solids / `0/595` collisions / `0` blatant defects / `16/16` watertight STLs (`≤ 132 mm`), inspected XZ section & opened interactive 3D viewport. | Organize repo matching `mini-leko-projector` style and push to GitHub. |
| 2026-12-25 | Local Windows PC | Reorganized workspace into standard Antigravity repo (`AGENTS.md`, `CONTEXT.md`, `README.md`, `.agents/rules/`, `docs/`, `scripts/`, `cad/`, `exports/stl_bambu_a1/`), converted script STL path to portable relative path, authored complete documentation (`ENGINEERING_PLAN.md`, `MEASUREMENTS.md`, `AUDIT_REPORT.md`, `BOM_AND_TIME_LOG.md`), initialized `main`, and pushed to `danielsobrinocorral-cpu/adaptador-dremel`. | Print `16_prueba_tolerancias_10min.stl`, log fit deltas, and place HTA3D order. |
| 2026-12-25 | Local Windows PC | **Rev 2:** Extracted true curved Dremel 4250 cross-section from `dremel_4250_front_1..3.jpg` (`p = 2.35` superellipse replacing flat-sided `RectangleRounded`); redesigned assembly in authentic **Dremel Workstation 220 / Multi-Vise 2500** styling (Anthracite/Cobalt/Orange, concentric horseshoe arches, flat-printed on `-X`, 45° A-frame rail blocks, truss window guide bridge, arched bow clamp bridge, engraved 5 mm Z-table scale, 5-lobe ergonomic star-grip handwheels, teardrop depth stop); added `17_galga_perfil_dremel_c1_c2.stl`. Verified `35/35` valid, `0/595` collisions, `0` blatant defects, `17/17` watertight STLs. | Print `17_galga_perfil_dremel_c1_c2.stl` + `16_prueba_tolerancias_10min.stl`, log deltas, and order HTA3D kit. |

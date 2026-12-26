# Dremel 4250 — Modular Horizontal Boring Jig / Mini-Lathe Bed

3D-printable (**Bambu Lab A1, PETG**) modular horizontal boring fixture and future mini-lathe bed for a **Dremel 4250**, designed to drill deep, parallel, optionally asymmetric **Ø 3 mm × up to 100 mm** holes in wooden end-grain (`15 × 30 mm` multi-ply birch plywood and variable rectangular/round stock) on an all-in hardware budget of **≤ 20 €**:

- **Twin Linear Rail Bed (`≤ 20 €` HTA3D BOM):** `2×` AISI 304 h9 Ø `10 × 450 mm` smooth rods mounted on a scrap workshop base (`~500 × 140 mm` plywood `≥ 15 mm` or welded steel frame), `~140 mm` usable carriage stroke, modular for future lathe tailstock/tool-rest expansion.
- **Zero-Vent-Obstruction Horseshoe Clamps (`C1` + `C2`):** `C1` uses a concentric circular arch on the *EZ Twist* collar (`Ø 26.8 mm`); `C2` uses a **true Lamé superellipse contour (`50.4 × 57.6 mm`, `p = 2.35`, `+1.4 mm` offset)** verified from front-on photos (with a `±2.0 mm` coaxiality calibration cradle). All vents, spindle lock, ON/OFF switch, speed dial, and hanging loop remain 100% clear.
- **Dremel Industrial Design Styling (Workstation 220 / Multi-Vise 2500 DNA):** Anthracite Slate (`#2D333B`) A-frame bases & carriage, Cobalt Blue (`#0066B2`) horseshoe caps & sculpted truss guide bridge, and High-Vis Accent Orange (`#E85D04`) 5-lobe ergonomic handwheels, teardrop depth stop, and chamfered X-fence.
- **Sliding Drill Guide Bridge:** Integral PETG slip sleeves + `2×` stacked **`623ZZ`** miniature ball bearings (`3 × 10 × 4 mm`, `8 mm` rotating guide length) in a weight-relieved A-frame truss keeping `Ø 3 mm` bits straight across alternating plywood plies.
- **Open-Backed Fine X–Z Carriage (Rev 3 Support-Free):** `4× LM10UU` linear bearings in **open-end recoverable teardrop pockets** (insert/remove after printing), `45°` belly lightening tunnel (`−53.9 cm³`), twin vertical 60° dovetail Z-pillars (`72 mm` wide open front-to-back corridor for arbitrarily long bars), engraved `5 mm` metric scale on the Z-table, **`11 mm` reinforced X-dovetail fence with `Ø 6.4 mm` steel-rod bore** (scrap `M6` or `Ø 6 mm` rod), **`M6 × 1.0 mm`** leadscrews with **5-lobe 10-tick graduated handwheels (`0.1 mm`/tick)**, arched bow clamp bridge, and removable chamfered 90° V-block for round stock.

CAD solids are generated parametrically with Google's Antigravity **CAD and Simulation (`cad`)** plugin (`Build123d` on OpenCASCADE `OCP`), validated with `gemcad_check_step`, exported as a colored `.step` assembly (`cad/dremel_4250_assembly.step`), and split into **17 watertight, support-free, flat-oriented `.stl` files** (`exports/stl_bambu_a1/`, all `>46°` ≤ `1.66 %`).

![Step-by-step 3D assembly animation — Dremel 4250 horizontal boring jig (Rev 3)](./docs/references/ensamblaje_dremel_4250.gif)

> **Quick links:** [8-Page Dremel-Style Assembly Manual (PDF)](./docs/references/manual_montaje_dremel_4250.pdf) · [Full HD 1080p Assembly Video (`30 s · H.264 MP4`)](./docs/references/ensamblaje_dremel_4250.mp4) · [Purchase List w/ Direct Links & Hours (PDF)](./docs/references/lista_compra_y_horas_dremel_4250.pdf)

---

## Working Across PC & Laptop (Antigravity Context Sync)

All persistent project state, verified photogrammetry, engineering rationale, audit history, BOM, and time tracking live in this repository:

| File | Purpose |
|---|---|
| [`AGENTS.md`](./AGENTS.md) | Permanent project specification, Dremel 4250 constraints, insert inventory, and Antigravity CAD workflow (auto-loaded) |
| [`CONTEXT.md`](./CONTEXT.md) | Living progress tracker, decisions log, work time summary, and PC ↔ Laptop session handoff notes |
| [`docs/ENGINEERING_PLAN.md`](./docs/ENGINEERING_PLAN.md) | Deep-hole drilling physics (`L/D = 33:1`, whirling RPM), `DIN 340` vs `DIN 1869` reach, rail stiffness, and DFM/DFA analysis |
| [`docs/AUDIT_REPORT.md`](./docs/AUDIT_REPORT.md) | Rev 1 → Rev 3 CAD & DFM audit scorecard (`35/35` valid closed solids, `0/595` collisions, `0` blatant defects, `17/17` watertight zero-support STLs) |
| [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md) | Calibrated 105 mm photogrammetry dimensions, Dremel 4250 axial clear zones, brass insert kit specs, and Bambu A1 fit deltas |
| [`docs/BOM_AND_TIME_LOG.md`](./docs/BOM_AND_TIME_LOG.md) | Itemized `≤ 20 €` hardware BOM with direct buy links, exact brass insert usage, and work time-tracking log (`2 h 45 min` active logged) |
| [`docs/photos/`](./docs/photos/) | Calibrated 105 mm photos (`100.0 mm` caliper scale), workpiece photo, `DIN 340` drill package, and brass insert kit photo |
| [`docs/references/manual_montaje_dremel_4250.pdf`](./docs/references/manual_montaje_dremel_4250.pdf) | **8-page A4 assembly manual styled after the official Dremel Quick Start Guide (Shaded with Edges via GPv3 LineArt, coaxial exploded view w/ exact leader lines, authentic Dremel QSG tables & real CAD drill-usage render; 3.72 MB)** |
| [`docs/references/ensamblaje_dremel_4250.gif`](./docs/references/ensamblaje_dremel_4250.gif) | **Step-by-step 3D assembly animation GIF (`640×360`, 120 frames, Shaded with Edges, 4.10 MB)** |
| [`docs/references/ensamblaje_dremel_4250.mp4`](./docs/references/ensamblaje_dremel_4250.mp4) | **Full HD 3D assembly animation video (`1920×1080 · 30 s · 24 fps · H.264 MP4 · Shaded with Edges`, 5.86 MB)** |
| [`docs/references/lista_compra_y_horas_dremel_4250.pdf`](./docs/references/lista_compra_y_horas_dremel_4250.pdf) | **Clickable 2-page A4 purchase list (direct links) & working-hours log PDF** |
| [`docs/references/checklist_dremel_4250_movil.pdf`](./docs/references/checklist_dremel_4250_movil.pdf) | Mobile-formatted 3-page workshop checklist PDF |
| [`scripts/dremel_4250_torno_horizontal.py`](./scripts/dremel_4250_torno_horizontal.py) | Single-source parametric Build123d script generating `.step` + all 17 flat-oriented `.stl` files |
| [`cad/dremel_4250_assembly.step`](./cad/dremel_4250_assembly.step) | Verified 35-solid colored B-Rep assembly (`450.0 × 139.5 × 110.7 mm`) |
| [`exports/stl_bambu_a1/`](./exports/stl_bambu_a1/) | 17 watertight print-ready `.stl` files (all `≤ 132 mm`, fit Bambu Lab A1 `256 × 256 mm` bed) |
| [`.agents/rules/cad-workflow.md`](./.agents/rules/cad-workflow.md) | Auto-loaded parametric CAD validation & export rules |
| [`.agents/rules/auto-sync-docs.md`](./.agents/rules/auto-sync-docs.md) | Auto-loaded post-reply docs/Git auto-sync rule |

### Setup on PC / Laptop
1. Clone and open in Antigravity:
   ```powershell
   git clone https://github.com/danielsobrinocorral-cpu/adaptador-dremel.git
   cd adaptador-dremel
   ```
2. Install/enable Google's **CAD and Simulation (`cad`)** plugin (`Build123d` / `OCP`) if regenerating CAD.

### Quick-Start Printing (Bambu Lab A1 — PETG)
1. **Print first:** [`exports/stl_bambu_a1/17_galga_perfil_dremel_c1_c2.stl`](./exports/stl_bambu_a1/17_galga_perfil_dremel_c1_c2.stl) (~6 min) to test-fit BOTH the `C1` circular collar and `C2` `p = 2.35` superellipse directly on your Dremel 4250, plus [`exports/stl_bambu_a1/16_prueba_tolerancias_10min.stl`](./exports/stl_bambu_a1/16_prueba_tolerancias_10min.stl) (~10 min) for inserts/rods/dovetail.
2. **Recommended Bambu Studio settings:** PETG, `0.4 mm` nozzle, `0.20 mm` layer height, **4–5 walls**, **25–30 % gyroid infill**, **0 supports** (Rev 3 verified flat-on-bed).
3. **Assembly alignment trick:** Thread both `Ø 10 × 450 mm` rods through `C1`, `C2`, and the rear rod block *before* screwing them to the scrap workshop base so all rail supports self-align.

### Switching Machines (Auto-Sync Enabled)
- **Automatic after every substantive reply:** Antigravity updates `CONTEXT.md` (plus `docs/MEASUREMENTS.md` / `docs/BOM_AND_TIME_LOG.md` when applicable), commits, and pushes to `origin/main`.
- **On the other machine:** Run `git pull`, open a chat, and say *"Read `CONTEXT.md` and let's continue."*

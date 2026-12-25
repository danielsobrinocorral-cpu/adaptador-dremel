# Dremel 4250 — Modular Horizontal Boring Jig / Mini-Lathe Bed

3D-printable (**Bambu Lab A1, PETG**) modular horizontal boring fixture and future mini-lathe bed for a **Dremel 4250**, designed to drill deep, parallel, optionally asymmetric **Ø 3 mm × up to 100 mm** holes in wooden end-grain (`15 × 30 mm` multi-ply birch plywood and variable rectangular/round stock) on an all-in hardware budget of **≤ 20 €**:

- **Twin Linear Rail Bed (`≤ 20 €` HTA3D BOM):** `2×` AISI 304 h9 Ø `10 × 450 mm` smooth rods mounted on a scrap workshop base (`~500 × 140 mm` plywood `≥ 15 mm` or welded steel frame), `~140 mm` usable carriage stroke, modular for future lathe tailstock/tool-rest expansion.
- **Zero-Vent-Obstruction Split Clamps (`C1` + `C2`):** `C1` grips the circular *EZ Twist* collar (`Ø 26.8 mm`); `C2` grips the solid `"4250"` mid-body (`50.4 × 57.6 mm`, `+1.4 mm` offset, `±2.0 mm` coaxiality calibration cradle). All vents, spindle lock, ON/OFF switch, speed dial, and hanging loop remain 100% clear.
- **Sliding Drill Guide Bridge:** Integral PETG slip sleeves + `2×` stacked **`623ZZ`** miniature ball bearings (`3 × 10 × 4 mm`, `8 mm` rotating guide length) keeping `Ø 3 mm` bits straight across alternating plywood plies and preventing 5,000 RPM whirling on extra-long `DIN 1869` bits.
- **Open-Backed Fine X–Z Carriage:** `4× LM10UU` linear bearings, twin vertical 60° dovetail Z-pillars (`72 mm` wide open front-to-back corridor for arbitrarily long bars), horizontal X-dovetail fence, **`M6 × 1.0 mm`** threaded-rod leadscrews with **10-tick graduated handwheels (`0.1 mm`/tick)**, top hold-down clamp bridge, and removable 90° V-block for round stock.

CAD solids are generated parametrically with Google's Antigravity **CAD and Simulation (`cad`)** plugin (`Build123d` on OpenCASCADE `OCP`), validated with `gemcad_check_step`, exported as a colored `.step` assembly (`cad/dremel_4250_assembly.step`), and split into **16 watertight, flat-oriented `.stl` files** (`exports/stl_bambu_a1/`).

---

## Working Across PC & Laptop (Antigravity Context Sync)

All persistent project state, verified photogrammetry, engineering rationale, audit history, BOM, and time tracking live in this repository:

| File | Purpose |
|---|---|
| [`AGENTS.md`](./AGENTS.md) | Permanent project specification, Dremel 4250 constraints, insert inventory, and Antigravity CAD workflow (auto-loaded) |
| [`CONTEXT.md`](./CONTEXT.md) | Living progress tracker, decisions log, work time summary, and PC ↔ Laptop session handoff notes |
| [`docs/ENGINEERING_PLAN.md`](./docs/ENGINEERING_PLAN.md) | Deep-hole drilling physics (`L/D = 33:1`, whirling RPM), `DIN 340` vs `DIN 1869` reach, rail stiffness, and DFM/DFA analysis |
| [`docs/AUDIT_REPORT.md`](./docs/AUDIT_REPORT.md) | Rev 1 CAD & DFM audit scorecard (`35/35` valid closed solids, `0/595` collisions, `0` blatant defects, `16/16` watertight STLs) |
| [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md) | Calibrated 105 mm photogrammetry dimensions, Dremel 4250 axial clear zones, brass insert kit specs, and Bambu A1 fit deltas |
| [`docs/BOM_AND_TIME_LOG.md`](./docs/BOM_AND_TIME_LOG.md) | Itemized `≤ 20 €` hardware BOM (HTA3D + workshop), exact brass insert usage, and work time-tracking log |
| [`docs/photos/`](./docs/photos/) | Calibrated 105 mm photos (`100.0 mm` caliper scale), workpiece photo, `DIN 340` drill package, and brass insert kit photo |
| [`docs/references/checklist_dremel_4250_movil.pdf`](./docs/references/checklist_dremel_4250_movil.pdf) | Mobile-formatted 3-page workshop checklist PDF |
| [`scripts/dremel_4250_torno_horizontal.py`](./scripts/dremel_4250_torno_horizontal.py) | Single-source parametric Build123d script generating `.step` + all 16 flat-oriented `.stl` files |
| [`cad/dremel_4250_assembly.step`](./cad/dremel_4250_assembly.step) | Verified 35-solid colored B-Rep assembly (`450 × 137 × 109.5 mm`) |
| [`exports/stl_bambu_a1/`](./exports/stl_bambu_a1/) | 16 watertight print-ready `.stl` files (all `≤ 132 mm`, fit Bambu Lab A1 `256 × 256 mm` bed) |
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
1. **Print first:** [`exports/stl_bambu_a1/16_prueba_tolerancias_10min.stl`](./exports/stl_bambu_a1/16_prueba_tolerancias_10min.stl) (~10 min) to verify `M4*6*6`, `M3*6*5`, `Ø 10 mm` slip bore, `M6` hex nut pocket, and `60°` dovetail clearance before printing the rest.
2. **Recommended Bambu Studio settings:** PETG, `0.4 mm` nozzle, `0.20 mm` layer height, **4–5 walls**, **25–30 % gyroid infill**.
3. **Assembly alignment trick:** Thread both `Ø 10 × 450 mm` rods through `C1`, `C2`, and the rear rod block *before* screwing them to the scrap workshop base so all rail supports self-align.

### Switching Machines (Auto-Sync Enabled)
- **Automatic after every substantive reply:** Antigravity updates `CONTEXT.md` (plus `docs/MEASUREMENTS.md` / `docs/BOM_AND_TIME_LOG.md` when applicable), commits, and pushes to `origin/main`.
- **On the other machine:** Run `git pull`, open a chat, and say *"Read `CONTEXT.md` and let's continue."*

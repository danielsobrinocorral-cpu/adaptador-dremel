# AGENTS.md — Dremel 4250 Horizontal Boring Jig / Mini-Lathe Bed

> **Auto-loaded project context for Antigravity (PC & Laptop).**
> Always read [`CONTEXT.md`](./CONTEXT.md), [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md), and [`docs/BOM_AND_TIME_LOG.md`](./docs/BOM_AND_TIME_LOG.md) at the start of every session to pick up exact project state and time-tracking across devices.

---

## 1. Agent Operating Directive (`/plan` & "Grill Me" Mode)

You are the **Lead Mechanical CAD Designer**. The user owns a **Bambu Lab A1**, digital calipers, a **105 mm** camera lens (low distortion photogrammetry), and woodworking + steel welding capabilities. Generate all 3D parametric B-Rep solids using Google's official Antigravity **CAD and Simulation (`cad`)** plugin (`Build123d` on OpenCASCADE `OCP`), exporting clean **`.step`** assemblies (`cad/`) and watertight flat-oriented **`.stl`** meshes (`exports/stl_bambu_a1/`).

### Core Working Rules
1. **Verify engineering physics before changing geometry:** Respect deep-hole drilling physics (`Ø 3 mm × 100 mm` = `L/D 33.3:1`), rail stiffness, PETG heat/creep margins, and Dremel 4250 cooling clearance.
2. **Respect the hard budget:** Total out-of-pocket hardware spend (including shipping & common fasteners) must stay **≤ 20 €**.
3. **Track work hours honestly:** This is a **work project** — update [`docs/BOM_AND_TIME_LOG.md`](./docs/BOM_AND_TIME_LOG.md) whenever new design, measurement, print, assembly, or calibration milestones finish.
4. **Never assume unverified dimensions:** Keep unmeasured/future items explicitly `TBD` / parametric in [`docs/MEASUREMENTS.md`](./docs/MEASUREMENTS.md).

---

## 2. Project Goal & Architecture

Build a low-cost (**≤ 20 €**), modular horizontal boring fixture for a **Dremel 4250** (with *EZ Twist* cap installed) that operates primarily as a precision end-grain drill press for wooden bars (`15 × 30 mm` birch plywood with dual asymmetric **Ø 3 mm × up to 100 mm** holes, plus variable rectangular and round stock), while keeping standard twin linear rails ready for a future **mini-lathe** tailstock/tool-rest expansion.

### Subsystems (Rev 1 — Built & Verified)
1. **Twin Linear Rail Bed (`≤ 20 €` HTA3D BOM):**
   - `2×` AISI 304 h9 calibrated smooth stainless rods (`Ø 10.0 × 450.0 mm`, `Y = ±40.0 mm`, `Z = 18.0 mm`).
   - Screw-mounted onto a user-supplied flat scrap base (`~500 × 140 mm` plywood `≥ 15 mm` or welded steel frame, `0 €`), self-aligned by assembling rods before tightening base screws.
   - `~140 mm` usable carriage stroke — supports both current **`DIN 340` (`100 mm` total / `66 mm` flute → `~65–70 mm` depth)** and future **`DIN 1869` (`155 mm` → `100 mm` real depth)**.
2. **Fixed Headstock — Zero-Vent-Obstruction Split Clamps (`C1` + `C2`):**
   - **`C1` (Front, `X_dremel = 16–30 mm`):** Circular split clamp on *EZ Twist* nose collar (`Ø 26.8 mm`, `14 mm` wide, concentric with spindle `Z = 72.0 mm`, `2× M4*6*6` inserts).
   - **`C2` (Rear, `X_dremel = 117–139 mm`):** 3-piece horseshoe superellipse clamp on solid `"4250"` mid-body (`50.4 × 57.6 mm`, Lamé `p = 2.35`, shifted `+1.4 mm` upward vs spindle axis), with a **lower calibration cradle (`±2.0 mm` slotted adjustment)** locked by `2× M4*6*6` bolts for dead-zero coaxiality.
   - **Clamp spacing:** `105.0 mm` center-to-center (`C2` at `X = 24.0 mm`, `C1` at `X = 129.0 mm`, collet nut tip at `X = 152.0 mm`).
3. **Sliding Removable Drill Guide Bridge (`2× 623ZZ`):**
   - Rides on `Ø 10.30 mm` integral PETG slip sleeves (0 € extra linear bearings), resting cleanly by gravity on the rods.
   - Holds `2×` stacked **`623ZZ`** miniature ball bearings (`3 × 10 × 4 mm` = `8.0 mm` rotating guide length) behind a `2× M3*6*5` retainer cap (`Ø 6.5 mm` center clearance bore clamps only outer race). Retracts automatically as the wooden bar advances.
4. **Open-Backed Fine X–Z Carriage (`4× LM10UU` + `M6 × 1.0` Leadscrews):**
   - Twin `LM10UU` bearings per rail (`4×` total, individually clamped via `M3*6*5` slits).
   - Twin vertical `60°` dovetail Z-pillars placed **outside** the wood path (`Y = ±36..±50 mm`), leaving a **`72 mm` wide 100% open front-to-back corridor** for arbitrarily long wooden bars.
   - Vertical **Z-elevator table** (`~27.5 mm` stroke, centers stock from `~4 mm` to `50 mm` tall) + horizontal **X-axis `60°` dovetail fence** (`100 mm` long parallel guide, offset to `X = 382 mm` clear of Z-pillars), driven by **`M6 × 1.0 mm`** threaded-rod leadscrews with **10-tick graduated handwheels (`0.1 mm`/tick)**.
   - Top hold-down clamp bridge (`2× M4*6*6` posts at `X = 312 mm, Y = ±29 mm`) + standalone removable `90°` V-block (`14_suplemento_bloque_v90.stl`) for round rods.
5. **Rear Rod Block & Depth Stop Collar:**
   - `06_bloque_trasero_varillas` (`X = 432–450 mm`, top height `34 mm` so long bars pass cleanly overhead at `Z ≥ 64.5 mm`).
   - `07_tope_profundidad` (split collar on `Y = +40 mm` rod, `M3*6*5` lock, enables repeatable peck drilling depth).

---

## 3. Non-Negotiable Mechanical & Fastener Constraints

1. **Zero blocked Dremel vents or controls:** Never overlap front angled vents (`62–84 mm`), spindle lock button (`45–60 mm`), blue ON/OFF switch (`75–107 mm`), rear vents (`148–190 mm`), speed dial (`192–210 mm`), or rear wire hanging loop.
2. **Real owned brass heat-set insert kit ONLY (`M5` NOT owned!):** Use strictly the sizes verified in [`docs/photos/brass_inserts_m2_m4_kit.jpg`](./docs/photos/brass_inserts_m2_m4_kit.jpg):
   - **`M4*6*6`** (`Ø 5.4 × 7.5 mm` pilot): **8 / 10 owned** (`C1` cap ×2, `C2` cap ×2, `C2` calibration ×2, clamp bridge ×2).
   - **`M4*4*6`** (`Ø 5.4 × 5.5 mm` pilot): **2 / 10 owned** (Z-dovetail lock ×1, X-dovetail lock ×1).
   - **`M3*6*5`** (`Ø 4.4 × 7.5 mm` pilot): **13 / 20 owned** (rod pinches ×6, depth stop ×1, `623ZZ` cap ×2, `LM10UU` clamps ×4).
   - **Standard `M6` hex nuts** (`10.3 mm AF × 5.4 mm` pocket): **4×** (Z-nut arm, X-fence boss, 2× handwheels).
3. **Coaxiality & deep-hole safety:** Always use the `623ZZ` guide bridge when attacking multi-ply end-grain or running `DIN 1869` extra-long bits; peck-drill (`8–10 mm` bites) at the Dremel 4250's minimum **5,000 RPM** to evacuate chips and prevent burning plywood glue.
4. **DFA = DFM:** Every bolt, split clamp, dovetail lock, and nut pocket must stay accessible with standard Allen keys/wrenches and print flat without excessive supports on the **Bambu Lab A1** (`≤ 250 × 250 × 250 mm`, **PETG**, `0.4 mm` nozzle, `0.20 mm` layers, `4–5` walls, `25–30 %` gyroid).

---

## 4. Antigravity CAD Plugin & Cross-Device Continuity Protocol

- **Single parametric source of truth:** [`scripts/dremel_4250_torno_horizontal.py`](./scripts/dremel_4250_torno_horizontal.py) drives both `cad/dremel_4250_assembly.step` and all 17 flat-oriented STLs in `exports/stl_bambu_a1/`.
- **Real-kernel validation:** After any geometry edit, re-run `gemcad_check_step` (`checks=["dfm"]`, `process="fdm"`, `nozzle_width_mm=0.4`) and verify watertightness of all 17 exported STLs via `trimesh`.
- **Auto-Sync (`PC ↔ Laptop`):** Follow [`.agents/rules/auto-sync-docs.md`](./.agents/rules/auto-sync-docs.md) — update `CONTEXT.md` (plus `docs/MEASUREMENTS.md` / `docs/BOM_AND_TIME_LOG.md`), commit, and push to `origin/main` after every substantive turn.

---

## 5. Repository Map

- `AGENTS.md` — Permanent project brief & rules (this file)
- `CONTEXT.md` — Living state, decisions log, time-tracking snapshot & handoff log
- `README.md` — Quick-start overview, clone instructions, and printing guide
- `.agents/rules/cad-workflow.md` — Auto-loaded Antigravity CAD validation & export rules
- `.agents/rules/auto-sync-docs.md` — Auto-loaded post-reply docs/Git auto-sync rule
- `docs/ENGINEERING_PLAN.md` — Deep-hole physics, rail stiffness & DFM/DFA analysis
- `docs/AUDIT_REPORT.md` — Rev 1 CAD & DFM remediation report and final scorecard
- `docs/MEASUREMENTS.md` — Calibrated 105 mm photogrammetry tables & Phase 4 fit deltas
- `docs/BOM_AND_TIME_LOG.md` — `≤ 20 €` BOM & labor/print time-tracking sheet
- `docs/photos/` — Calibrated Dremel 4250 photos, workpiece, `DIN 340` bit & insert kit
- `docs/references/checklist_dremel_4250_movil.pdf` — Mobile 3-page workshop checklist
- `scripts/dremel_4250_torno_horizontal.py` — Parametric Build123d source script
- `cad/dremel_4250_assembly.step` — Verified 35-solid colored assembly + preview PNGs
- `exports/stl_bambu_a1/` — 17 watertight print-ready `.stl` files for Bambu Lab A1 (incl. `17_galga_perfil_dremel_c1_c2.stl`)

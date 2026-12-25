---
description: Mandatory CAD generation, B-Rep/DFM/DFA validation, and Bambu Lab A1 PETG export rules using Google's Antigravity CAD plugin.
---

# Antigravity CAD Plugin & Export Rules

1. **Primary CAD engine:** Generate all 3D parametric B-Rep solids using Google's official Antigravity **CAD and Simulation (`cad`)** plugin (`gemcad-opensource` adapter — `Build123d` on OpenCASCADE `OCP`). Do **not** substitute primitive meshes or fabricated dimensions.
2. **Real-kernel verification & Mandatory DFA (Buildability = Printability):** Validate every assembly export with `gemcad_check_step` (`checks=["dfm"]`, `process="fdm"`, `nozzle_width_mm=0.4`) confirming valid closed B-Rep solids, zero colliding pairs, additive wall thickness `≥ 1.20 mm` for PETG, print-orientation flatness (no unprintable floating overhangs), and **Design for Assembly (DFA)** access (clear Allen-key/screwdriver access to clamp bolts, split collars, `623ZZ` retainer cap, `LM10UU` clamps, and heat-set insert bosses).
3. **Single parametric source of truth & portable paths:** Keep all dimensions and FDM PETG clearances in **millimeters** as named constants at the top of `scripts/dremel_4250_torno_horizontal.py`, synced with `docs/MEASUREMENTS.md`. Use portable `Path(__file__).resolve().parent.parent` paths so regeneration works identically on PC and Laptop.
4. **Clean `.step` handoff & STL print exports:** Construct additive geometry first, cuts/bores next, and export the full multi-solid colored `.step` assembly (`cad/dremel_4250_assembly.step`) plus individually oriented flat-on-bed watertight `.stl` meshes (`exports/stl_bambu_a1/`). Verify every exported `.stl` is watertight and `≤ 250 × 250 × 250 mm` for the Bambu Lab A1.
5. **Test-Coupon-First:** Print `exports/stl_bambu_a1/16_prueba_tolerancias_10min.stl` in PETG first before committing filament to the full bed; record `±0.1 mm` fit deltas in `docs/MEASUREMENTS.md` and regenerate if adjustments are needed.

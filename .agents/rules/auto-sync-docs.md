---
description: Automatically update project state files, commit, and push after every reply that changes decisions, progress, measurements, time logs, or specs.
---

# Automatic Post-Reply Documentation & Git Sync Rule

To guarantee seamless cross-device continuity (PC ↔ Laptop) and accurate work time tracking even if the user forgets to ask:

1. **Auto-update on every substantive turn:** Before finishing any reply that records new progress, design decisions, risks, measurements, fit deltas, work hours, or spec/workflow changes, automatically update the corresponding repository files:
   - `CONTEXT.md` — Update `Last updated`, `Current phase`, Progress Checklist, Key Engineering Observations, Hardware & Design Decisions Log, and Session Handoff Log.
   - `docs/MEASUREMENTS.md` — Record any new caliper readings, photo metrology updates, or Bambu Lab A1 test-coupon `±0.1 mm` fit deltas.
   - `docs/BOM_AND_TIME_LOG.md` — Record actual purchase prices, shipping costs, hardware substitutions, and real logged labor / print times.
   - `AGENTS.md`, `README.md`, or `.agents/rules/*.md` — Update whenever permanent requirements, constraints, or tooling workflows change.
2. **Auto-commit & push:** Whenever any repository file is updated during a turn, stage, commit with a clear message, and push to `origin` before concluding the reply (if remote push fails or is unavailable, commit locally and explicitly tell the user what needs to be pushed).
3. **No-op turns:** If a turn is a purely informational question/clarification with zero new decisions, measurements, or state changes, do not create an empty/noise commit.

# EXP-0007 — K40 audit rehearsal: plan and resource budget (written before the run)

Written 2026-11-29, before the audit run, as required by CLAUDE.md rule 11 / `experiments/README.md`.

**Authorisation.** The project lead's EXP-0007 mission brief (2026-11-29) explicitly requests a complete K40 audit
rehearsal (clean build, axiom reports, `leanchecker`, export, at least one independent checker, negative controls)
and says to stop and report if the independent replay exceeds the documented budget. That is the go-ahead for the scope
below and nothing larger. **Never:** any k = 61 kernel run; generating or loading the full k = 61 Lean tables.

**Procedure.** `lean-cert/scripts/audit_pilot.sh K40 ICLCert.Audit.Pilot 2 LOGDIR` (steps 0–8 in the script header).

**Caps (enforced per step by `tools/runlimited.py`, which kills the process tree):**

| Step | Wall cap | Memory cap (summed PSS) | Expected (from the EXP-0007 baseline) |
|---|---|---|---|
| clean core build | 60 min | 9 GB | ≈ 2–4 CPU-min |
| K40 build, 2 chunk modules in parallel | 60 min per module | 9.5 GB | ≈ 20 CPU-min |
| `ICLCert.Audit.Pilot` (adds K30) | 60 min | 9 GB | ≈ 3 CPU-min |
| `leanchecker` on the project closure | 120 min | 9.5 GB | ≈ build cost, ≈ 20–25 CPU-min (CONJECTURE) |
| export, nanoda, con-leche | 60 / 120 / 120 min | 9 GB | unknown at K40 (k = 20: 15 s / 32 s) |
| negative controls | 10–15 min each | 7 GB | minutes |

**Total budget:** ≤ 2.5 CPU-hours and ≤ 9.5 GB at any time; one heavy job at a time (shared lock with the review
agents). If a replay step is killed by its cap, it is reported as **not completed**, its cause is diagnosed before any
retry, and it is not retried more than once.

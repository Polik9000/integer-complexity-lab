# EXP-0007 — round 2 brief (all specialists)

Round 1 is done. All five round-1 reports are in `research/EXP-0007-kpilot-hardening/agent-reports/`
(`math-auditor.md`, `lean-specialist.md`, `generator-specialist.md`, `adversarial.md`, `perf-specialist.md`).
Since round 1 the primary agent committed (branch `research/exp-0007-hardening-k40`, commits `c7c857e`, `43d5c6f`):

- `lean-cert/scripts/gen_kpilot.py` 2.0.0 (strict validation, manifest; round-1 generator findings F-5..F-9 fixed),
  `lean-cert/scripts/lint_kpilot.py` (grammar + structure + `--regen`; F-15 fixed), tests `tests/test_kpilot_generator.py`;
- `lean-cert/ICLCert/KPilot/Load.lean` hardened (mandatory guard, path whitelist, canonical decimals, sorted keys);
- `lean-cert/ICLCert/KPilot/Fast.lean`, `FastSound.lean`: `Checked` pieces, `lbF` (no Selfridge search on hits),
  `kcertF_sound`; cost layout with `set_option maxHeartbeats 400` on joins;
- `lean-cert/scripts/AxiomCheck.lean` (out-of-process exact whitelist, pinned types `C:=T`, pinned target definitions
  `T=N/B`), `ICLCert/Test/NegAxiom.lean`, `scripts/closure.py`, `TRUSTED.sha256`, `scripts/audit_pilot.sh`;
- `.github/workflows/ci.yml` (aggregate `lean` gate, K30, axiom check, leanchecker on the CI closure),
  `.github/workflows/k40-audit.yml` (manual dispatch);
- assembly-guard experiment `research/EXP-0007-kpilot-hardening/tools/neg/Asm*.lean` (results: old `allB` form with a
  duplicated piece: default options → elaborator `maxRecDepth` error at 13 s; `maxRecDepth 100000` → heartbeat timeout at
  26 s; limits off → killed at 7 GB; `Checked` form → immediate type mismatch).

**Your round-2 task:** (1) read the other four reports and attack their findings: which are wrong, overstated,
unmeasured, or miss something? (2) attack the primary's new code above for your area: find bypasses of the linter,
AxiomCheck, the loader hardening, the CI gate and the audit script; check the soundness proofs in `FastSound.lean`;
check the cost-layout/heartbeat design. (3) state explicitly where you disagree with another agent or with the primary,
and whether the disagreement is resolved.

**Resources:** the primary's K40 audit holds `/tmp/claude-0/agents/heavy.lock` for about an hour. Do not wait for it:
use `flock -w 30 …` so a Lean run fails fast if the lock is busy, and prefer analysis and Python. Budget ≤ 3 CPU-min of
Lean. Same rules as `COMMON_BRIEF.md` (read-only repo except your report). Append a section `## Round 2` to your own
report file, then reply with a ≤ 12-line summary including your disagreements.

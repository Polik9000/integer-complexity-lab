# EXP-0012 — Altman Algorithm 8 on n = 3019 (decides w((0,1)))

- **Question.** Is K(3019) = 2 (only drop d_2 = 1)? If so, w((0,1)) = 3019 (lower bound 3019 from T0004, table).
- **Hypothesis / prediction (registered before the run).** Output `(27,[(2,1)])`, i.e. C(3019) = 27 and a single drop of
  size 1 at step 2 (the table shows L_j = 27, 27, 26, 26, … for j ≤ 12).
- **Method.** Third-party program `stabinfo` from Altman's `lowdefect` (tarball SHA-256
  `485b3cb220bac66f6303ee006461e55de8865899be02e36158153e14eb62ef36`, read before running, see
  `research/atlas2/T0009-altman-alg8/README.md`), built with GHC 9.4.7 `-O2` outside the repository.
- **Command.** `ulimit -v 8000000; timeout 4h ./stabinfo -s -a 3019`
- **Cost class.** One process, single-threaded, at most 4 CPU-h and 8 GB virtual memory (reviewer's operating cap;
  Tobiáš approved runs over 30 min, STATE.md "Rozpočet"). Pilot: 3019 did not finish in 900 s; numbers with
  δ_st ≈ 3.6 took 4–5 min.
- **Environment.** 4 vCPU Intel Xeon 2.3 GHz, 15 GB RAM, Linux; nothing else heavy runs in parallel.
- **Outputs.** One line of text; recorded below with wall time and peak memory.
- **What it would not show.** Exactness rests on Altman's Algorithm 8 (LITERATURE) and on one implementation; per B-6
  the exact value would be `CONJECTURE` with a `COMPUTATIONALLY VERIFIED` lower bound.

## Results

Started 2026-12-23 ~23:40 UTC. The background-job limit of the session cut the effective timeout to **2 h** (the
`timeout 4h` inside stays, the harness stops the job earlier). Result: **did not finish.** The job was stopped by the session's background limit after 2 h wall time (≈ 2 CPU-h, one
core). It produced no output line, so the measurement wrapper printed nothing. The last observed resident memory was
1.65 GB at 39 min. Conclusion: deciding K(3019) with Algorithm 8 needs more than 2 CPU-h on this machine; w((0,1))
stays in [3019, 3641] (T0004). No claim changes. A longer run would need a new plan (cap 4 CPU-h) or a different method
(T0015: checkable certificates).

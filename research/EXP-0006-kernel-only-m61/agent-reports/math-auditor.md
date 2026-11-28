# EXP-0006 — Mathematical audit (role: math-auditor)

Date: 2026-11-28. Scope: the mathematics behind the lower-bound certificate for N = 2^61 − 1, independent of Lean,
plus the mathematics of re-architected (chunked / per-claim / global-table) checkers, plus statistics on the real data.
Nothing in the repository was edited. Scripts: `SCRATCH/agentwork/math-auditor/stats.py`, `stats2.py`
(own code, standard library, run with `python3 -I`; no repo checker used). Raw outputs: `SCRATCH/agentwork/math-auditor/k61.out`, `k61b.out`.

Status labels follow CLAUDE.md §4 plus MEASURED (brief). "PROVEN" below means: proof written out here by me, self-checked,
not yet independently reviewed.

---------------------------------------------------------------------------------------------------------------------

## 1. Re-derivation of the mathematics

Setting. Expressions: `1 | E+E | E*E`. Every expression has value ≥ 1 and ≥ 1 one. `LowerBound n k` (Lean,
`IntegerComplexity/Basic.lean:71`) = every expression of value n has ≥ k ones. This avoids a function ‖·‖; note
`LowerBound 0 k` is vacuously true for all k (no expression has value 0). Every n ≥ 1 has an expression (1+…+1), so ‖n‖
is well defined for n ≥ 1.

### 1.1 Selfridge: every expression E of value n with c ones satisfies n^3 ≤ 3^c. (PROVEN)
Structural induction on E.
- `1`: 1 ≤ 3.
- `A*B`, values a,b, ones p,q: (ab)^3 = a^3 b^3 ≤ 3^p 3^q.
- `A+B`, WLOG a ≤ b.
  - a ≥ 2: a + b ≤ ab (since (a−1)(b−1) ≥ 1), so (a+b)^3 ≤ (ab)^3 ≤ 3^(p+q).
  - a = 1, b ≥ 3: (1+b)^3 ≤ 3 b^3 because (1 + 1/b)^3 ≤ (4/3)^3 = 64/27 < 3; and 3 b^3 ≤ 3^(1+q) ≤ 3^(p+q) (p ≥ 1).
  - a = 1, b = 1: 8 ≤ 9 ≤ 3^(p+q) (p+q ≥ 2).
  - a = 1, b = 2: IH gives 8 ≤ 3^q, so q ≥ 2 and p+q ≥ 3: 27 ≤ 3^(p+q).
Hence ‖n‖ ≥ λ(n) := min{ j : n^3 ≤ 3^j }, and j < λ(n) ⇔ 3^j < n^3 (λ is the least j with n^3 ≤ 3^j, and
3^j is increasing). The checker's shortcut `3^j < m^3` is exactly "j < λ(m)". Edge: the naive sum step
"a+b ≤ ab" is false for a = 1; the case split above is necessary (a recall-from-memory proof that skips it is wrong).

### 1.2 Decomposition (PROVEN)
For m ≥ 2, an expression for m with the fewest ones is not `1`; if it is A+B the parts have values x, m−x with
1 ≤ x ≤ m−1 (WLOG x ≤ m/2 by commutativity); if it is A*B with values d,e, de = m, then d,e ≥ 2 — if d = 1 then B
alone is an expression for m with strictly fewer ones (A has ≥ 1 one), contradicting minimality; WLOG d ≤ e, so
2 ≤ d ≤ √m. So ‖m‖ = min over these splits of ‖·‖ + ‖·‖. The 2026-11-25 corrected wording in the spec is right; the
original wording ("every expression is …") was false, as noted.
Hidden assumptions: (i) values are positive (no subtraction/zero), (ii) m ≥ 2 — for m = 1 the only optimal expression
is `1` and there are no splits, so the rules (a),(b) are vacuous. **This is the single most important side condition
for every variant below** (a claim (1, j) would pass vacuously and poison LB(1)).
Remark: the Lean `theoremC` (`IntegerComplexity/PoC/Checker.lean:35`) avoids the "optimal expression" argument by
structural induction on an arbitrary expression e with motive "eval e = m → j+1 ≤ ones e": a factor of value 1 is
handled by the induction hypothesis on the other factor. Same content, cleaner. (PROVEN by reading the statement;
proof body not re-audited line by line.)

### 1.3 Fact S and the monotonicity (PROVEN)
If ‖x‖ + ‖y‖ ≤ j then (xy)^3 = x^3 y^3 ≤ 3^‖x‖ 3^‖y‖ ≤ 3^j (Lemma 1). Contrapositive: (x(m−x))^3 > 3^j ⇒
‖x‖ + ‖m−x‖ > j, so such sum splits need no check.
Monotonicity: g(x) = x(m−x). g(x+1) − g(x) = m − 2x − 1. For consecutive points x, x+1 both in [1, m/2] we have
2(x+1) ≤ m, so the difference is ≥ 1: g is strictly increasing on the integers of [1, ⌊m/2⌋]. Hence
{x ∈ [1, m/2] : g(x)^3 ≤ 3^j} is an initial segment, and the checker's "while 2x ≤ m and g(x)^3 ≤ 3^j" loop
enumerates exactly it. Edge x = m/2 (m even): included (2x ≤ m), g = m²/4; correct since the split x = y must be checked.
Edge m = 2: only x = 1, g = 1 ≤ 3^j always; check is LB(1)+LB(1) = 2 > j, i.e. accepts only j ≤ 1 = ‖2‖ − 1. m = 3:
x = 1, g = 2, 8 ≤ 3^j iff j ≥ 2; λ(3) = 3, so every j ≤ 2 is accepted by Selfridge before any split. Both correct.
Also: if j ≥ λ(m) then (m−1)^3 < m^3 ≤ 3^j so the loop is non-empty; no hidden dependency on that.

### 1.4 Theorem C (PROVEN, with one sharpening)
Statement as in the spec, but the hypothesis "LB(v) ≤ ‖v‖ for all v" is only needed **for v < m**: every part of
every split in 1.2 is < m (x ≤ m/2 < m; m−x ≤ m−1; 2 ≤ d ≤ √m < m; m/d ≤ m/2). The Lean `theoremC` already has
exactly this weaker hypothesis (`hlb : ∀ v, v < m → LowerBound v (lb v)`). This is what makes the order-free variants of §2
possible.
Edge cases checked: d = √m included (`d*d ≤ m`); divisors are generated from the factorisation, which is complete iff
every listed P_i is prime and ∏ P_i^E_i = m. Distinctness/sortedness of the P_i is *not* needed for soundness (with
repeated primes the enumerated multiset still contains every divisor); it is an efficiency/canonicity rule. If a
composite were accepted as "prime", divisors could be missed — this is why primality certification is in the trust
chain. Repeated claims for one m: harmless; the checker keeps max j, and any accepted j is true.
Fuel/limits in `ICLCertCore`: `selfFrom` with 256 fuel can only under-estimate λ (sound); `sumsLoop` with fuel m is
enough (≤ m/2 iterations) and exhaustion returns `false` (sound). (PROVEN by reading the code.)

One inaccuracy in the spec text (§2, last paragraph): it says soundness is "by strong induction on m" and that
"only the order of the records matters". The Lean proof (`Sound.lean`, `step_valid`/`run_valid`) actually uses a
*different, order-based* induction (on the record list, invariant "every stored entry is true"); it never needs that
children are smaller *for the invariant* — only Theorem C needs it internally. Both arguments are valid; they justify
different architectures (§2).

---------------------------------------------------------------------------------------------------------------------

## 2. Incremental state and re-architecture variants

### 2.1 The incremental transition (PROVEN; matches `Sound.lean`)
State = (C, P): C a finite map m ↦ j (max accepted), P a finite set. Invariant I(C,P): ∀ (m,j) ∈ C, ‖m‖ > j and
∀ p ∈ P, p prime. A prime record adds one prime whose primality follows from I(P) + Lucas. A claim record adds/raises
one entry (m, j); its truth follows from I(C,P) + Theorem C with LB_C(v) = max(1, λ(v), C(v)+1). I is preserved,
I(∅,∅) holds, so I holds after any accepted prefix. Key properties of I used below:
- (D) **Downward closed:** if I(C,P) and C' ⊆ C pointwise (C'(v) ≤ C(v) or absent), P' ⊆ P, then I(C',P').
- (M) **Check monotone in the state:** if a record passes against (C,P) it passes against any (C⁺,P⁺) ⊇ it (LB only grows,
  primeK only grows). So adding true facts never makes a check fail.
Neither property depends on record order, data structure shape (the trie stores its own keys), or uniqueness of keys.

### 2.2 Variant A — chunked checkpoints
Chunks R_1..R_K; declare concrete states S_0 = ∅, S_1, …; per chunk prove `run S_{i-1} R_i = some S_i'` with S_i ⊑ S_i'.
Justification: induction on i using run_valid and (D). Since (D) holds, **S_i may be pruned** to the claims still used
later (garbage collection) — and by (M) a pruned state that contains every claim later needed still lets later chunks pass.
Soundness counterexample search: unsound only if S_i is *asserted* rather than derived (i.e. if the link
"S_i ⊑ output of chunk i" is not itself kernel-checked). No other counterexample: (D) makes any sub-state valid.
Cost driver: the checkpoint term must contain the live set (MEASURED below: ~0.27–0.39 M claims at k=61 at every
boundary, independent of the number of chunks ⇒ every chunk declaration must carry/reduce a term with ~0.4 M entries;
this is a structural floor of variant A unless each chunk only receives its own import set, which is variant B).

### 2.3 Variant B — per-claim / per-batch theorems over a dependency DAG
Batch i: theorem `(∀ (v,j') ∈ Need_i, ‖v‖ > j') ∧ (∀ p ∈ NeedP_i, prime p) → ∀ (m,j) ∈ Out_i, ‖m‖ > j`, proved by running
the checker from the state built from Need_i (by the incremental argument, which only needs I(Need_i)).
Composition: each needed fact is an `Out` (or a weaker version, by (D)) of a batch declared earlier. Justification:
induction on declaration order (= any topological order of the DAG); Lean's environment forbids cycles, so no extra
argument. No induction on m is needed at all; hints may even cite keys ≥ m without harm, because they are *established*
facts, not assumptions.
Counterexample search: unsound only if a hypothesis of a batch is discharged by something that is not a proven fact
(coverage gap). Self-dependence (a batch needing its own output) is impossible in Lean's declaration order.

### 2.4 Variant G — single global table, all claims checked against it (order-free)
Let T be a finite set of claims, LB_T(v) = max(1, λ(v), 1 + max{ j : (v,j) ∈ T }).
**Theorem G (PROVEN).** If every (m,j) ∈ T has m ≥ 2 and passes the local check (shortcut, or (a) and (b)) against LB_T,
then every claim in T is true.
Proof: suppose not; take a false claim (m*, j*) with m* minimal. All claims with key < m* are true, so LB_T(v) ≤ ‖v‖
for v < m* (λ part by Lemma 1, claim part by minimality). Theorem C, in the sharpened form of §1.4, gives ‖m*‖ > j*.
Contradiction. ∎ (Well-founded induction on the value m.)
What it requires of the checker:
1. m ≥ 2 for every claim (else (1, j) passes vacuously, LB(1) becomes j+1 and e.g. (2, 2j) passes: a genuine counterexample
   to Theorem G without this side condition).
2. Every entry that a lookup can return is an entry of T that is itself checked (coverage: chunks of T checked
   separately must together cover T; the lookup structure must not return keys/values not in T — the self-keyed trie
   already guarantees "returned ⇒ stored").
3. The genuine splits of 1.2 must all be among the checked pairs (they are automatically < m).
It does **not** require: an order, uniqueness of keys, or that the checker avoid looking up keys ≥ m. I tried to
build a cyclic counterexample by letting the checker also test the trivial splits x = 0 (pair (0, m)) and d = 1
(pair (1, m)), which do look up LB_T(m) itself: e.g. T = {(2,5)}, pair (1,2) gives 1 + 6 > 5. It fails, because
the extra pairs are extra *conjuncts*; the genuine pair (1,1) still has to pass and gives 2 ≤ 5. In general the
minimal-counterexample argument only uses the genuine splits, so extra self-referential conjuncts can never make a false
claim pass. (PROVEN by the argument above.) So cycles are harmless in variant G, and the only real hazards are 1 and 2.
Consequences (PROVEN via (M) / Theorem G):
- **Dedupe:** in variant G only the max-j claim per key is needed; lower claims for the same m are redundant (the max
  claim passes against T because it passed against a smaller incremental state, by (M)). MEASURED below: removes
  1,242,211 of 2,906,430 claims (43%) at k = 61.
- **Pruning:** claims whose key is never needed may be dropped, except the target (sound by (D); completeness by (M)
  only if the dependency analysis is right — the pruned table must be re-checked).
- Chunks of T can be checked in any order and in parallel, each chunk carrying either the whole T (expensive) or only
  its import set (then it is variant B with one global coverage argument).

### 2.5 Pratt records (PROVEN; data MEASURED)
Global/order-free primality is also sound by strong induction on p: a record (p, a, qs) with p ≥ 2^16 that passes
uses only q < p. Reason: if some listed q ≥ p, then (p−1)/q = 0 and the check a^0 mod p = 1 ≠ 1 fails (for p ≥ 2;
`powMod a 0 p = 1 % p = 1` in `ICLCertCore`). So the record's facts are about smaller primes, and Lucas gives p prime.
q composite matters (stripAll could reach 1 with q = r·s when p−1 = q^k; then the order argument breaks), so the q's
must come from the prime set — fine under the induction. Primes do not depend on claims, so the two inductions
are stratified: primes first (induction on p), then claims (induction on m). In the data every Pratt q satisfies
q < p (asserted for all 161,681 records).

---------------------------------------------------------------------------------------------------------------------

## 3. Statistics on the real data (MEASURED, own checker)

My checker independently re-verified every record (all Pratt checks, factorisations, sum/product pairs) for k30, k40
and the table-free k61 file (`WORK/tablefree_k61.jsonl.gz`, read only). Totals agree with the brief:
3,068,111 records, 2,906,430 claims, 161,681 primes, 4,079,045 sum pairs, 27,764,482 product pairs, 204 λ-shortcuts.
MEASURE status=ok rc=0 wall=145.4s cpu=145.0s peak_tree_rss=2099MB (k61 run 1).

"Need a claim" = the pair fails with Selfridge alone (max(1,λ(p)) + max(1,λ(q)) ≤ j). Dependency of a claim = a key whose
proven entry is used in such a pair (if one side's claim suffices, only that side counted).

| quantity | k30 | k40 | k61 |
|---|---|---|---|
| claims / distinct m | 6,384 / 4,774 | 24,810 / 16,687 | 2,906,430 / 1,664,219 |
| repeated-m claims (redundant in variant G) | 1,610 | 8,123 | 1,242,211 |
| pairs (sum + product) | 50,372 | 381,799 | 31,843,527 |
| pairs passing by Selfridge alone | 14,890 (30%) | 91,374 (24%) | 8,045,021 (25%) |
| pairs needing a claim: one side / both sides | 31,571 / 3,911 | 246,966 / 43,459 | 21,469,891 / 2,328,615 |
| claims needing no proven claim (leaves) | 859 | 3,703 | 307,402 |
| dependency edges (distinct keys per claim) total | 39,391 | 333,880 | 26,126,601 |
| deps per claim: median / p90 / p99 / max | 3/14/61/164 | 3/26/208/1308 | 4/18/79/9,214 |
| edges where a level below the max available suffices | 8,508 | 78,768 | 11,098,381 |
| dependency distance back (records): median / p90 / p99 / max | 1041/4907/6183/6532 | 4831/17325/24166/25923 | 457k/2.24M/2.95M/3.07M |
| distinct lookup keys / distinct keys needing a claim | 8,051 / 4,589 | 31,158 / 16,398 | 3,177,385 / 1,654,170 |
| claimed keys never needed | 185 | 289 | 10,049 |
| uses per needed key: median / p90 / p99 / max | 3/17/112/558 | 3/31/368/2446 | 3/17/173/147,886 |
| max key bits / max j | 30 / 62 | 40 / 81 | 61 / 126 |
| forward dependencies (claim needs a later record) | 0 | 0 | 0 |
| live claims at a chunk boundary (max, any K in 4..1024) | ~950 | ~5,470 | 393,343 (mean ~265k–307k) |

Per-chunk import sets (distinct keys a chunk needs from earlier chunks), K equal record-count chunks:
- k30: K=16 max 617 / sum 6,546; K=64 max 326 / sum 11,585; K=256 max 216 / sum 17,594.
- k40: K=16 max 2,772 / sum 26,360; K=64 max 1,766 / sum 53,179; K=256 max 1,470 / sum 102,150.
- k61: K=64 max 71,930 / mean 43,260 / sum 2,768,688; K=256 max 29,791 / mean 14,751 / sum 3,776,336.
  (MEASURE status=ok rc=0 wall=176.1s cpu=175.4s peak_tree_rss=2524MB, run 2.) Per-chunk imports shrink roughly like
  K^-0.6 while their total grows slowly, compared with variant A's live set, which stays around 0.39 M whatever K is.
  Total CPU used by this audit: about 325 s.

Readings (OBSERVATION unless marked):
- Dependencies are **long-range**: median distance ≈ 15% of the file, p99 ≈ whole file (small m are proven early and used
  by everything). Any variant that streams a state forward (A) carries a live set of ~0.4 M claims (13% of claims) across
  every boundary, essentially independent of K. That is a floor on the per-chunk term size for A.
- 25% of pairs need no claim at all; ~10% of claims are leaves. 43% of claims are same-key repeats, redundant in an
  order-free (G) or DAG (B) design.
- Fan-out is very skewed (one key used 147,886 times, by my one-side heuristic): per-claim theorems (B with batch size 1) would
  re-reference hot facts millions of times; batches with shared imports amortise this.
- No claim depends on a later record (MEASURED; also implied by acceptance of the incremental checker).
- Pratt: all q < p; prime→claim distances are also long-range (median 318k records).

---------------------------------------------------------------------------------------------------------------------

## 4. Findings / recommendations (for the coordinator; mathematical side only)

F1 (PROVEN). Selfridge, decomposition, Fact S (incl. strict monotonicity of x(m−x) on [1, m/2]) and Theorem C are
correct; edge cases m = 2, 3, x = m/2, d = √m, j < λ(m), repeated claims all behave correctly. The only hidden but
essential side condition is m ≥ 2 (present in spec v2 and in `claimOK`).
F2 (PROVEN). Theorem C needs LB ≤ ‖·‖ only below m, which the Lean `theoremC` already states. Hence a global, order-free
table (Theorem G, well-founded induction on m) is sound; requirements: m ≥ 2 and coverage. Cyclic lookups do not break it.
F3 (PROVEN). The incremental invariant is downward closed and the checks are monotone, so checkpoint states may be pruned,
and per-batch theorems may import only what they need (subset of earlier outputs, possibly at lower j).
F4 (PROVEN). Pratt records are order-free too (strong induction on p; q ≥ p is rejected by the a^0 check).
F5 (MEASURED). At k=61 an order-free design can drop 1.24 M redundant claims (43%); 1.65 M distinct keys are needed.
F6 (MEASURED). Variant A's per-boundary live state is ~0.39 M claims regardless of chunk count; variant B's per-chunk import
sets are given above and are the better measure of per-declaration term size.
Spec wording fix suggested: §2 last paragraph should state the actual invariant (2.1) and that order is needed by the
streaming checker, not by soundness. (Not edited — report only.)
Weakness of my own analysis: dependency counts use a greedy "one side suffices" rule, so they are an upper bound on a
minimal dependency set, not the minimum; distances use the claim supplying the max at check time, while a weaker,
earlier claim might suffice (11.1 M edges could use a lower level).

---------------------------------------------------------------------------------------------------------------------

## Round 2 — audit of the primary pilot (`lean-cert/ICLCert/KPilot/{Core,Sound}.lean`) against variant G

Script: `SCRATCH/agentwork/math-auditor/r2.py`, output `r2.out`.
MEASURE status=ok rc=0 wall=40.4s cpu=40.1s peak_tree_pss=1187MB (round-2 CPU about 40 s).

### R2.1 The Core checker matches variant G (PROVEN by reading Core.lean and Sound.lean side by side)
- **m ≥ 2:** `claimChk` (Core.lean:120) has `decide (2 ≤ m)`, and it is used as `hm2` for `theoremC` (Sound.lean:181).
- **Lookups only below m:** `lbK G m` → `baseK G bound v` returns a table value only when `v < bound` (Core.lean:86–89). Otherwise it returns 1. The proof `claims_valid` is strong induction on m (Sound.lean:162ff.), with `hlb : ∀ v < m`. This is exactly Theorem G and the sharpened Theorem C.
- **Lookups return only checked entries:** `find?_mem` gives membership. `allB` runs over `toL`, which lists every `node`, including those under `split` nodes and duplicates. So every value a lookup can return has been checked (the coverage requirement). A malformed tree or a wrongly routed `split` can only lose lookups, which is sound. Duplicate keys are harmless: whichever duplicate `find?` returns, it is a checked entry.
- **Selfridge jump:** `startK` uses the guess r0 only after testing `3^r0 < v^3` (Core.lean:105). That test means r0 < λ(v) ≤ ‖v‖, so r0+1 is a valid lower bound (via `lowerBound_of_cube`). `selfFrom` with fuel 16 can only raise the bound up to λ. A wrong guess costs strength, never soundness.
  - The binary search over [0, 512) needs ⌈log2 512⌉ = 9 halvings, and 9 is supplied. So the guess is exact for every v^3 < 3^511, which covers all v < 2^64.
  - The final value is max(base, λ(v)), as in variant G.
- **Shortcut:** `3^j < m^3` is exactly j < λ(m) (Lemma 1).
- **Sum and product rules:** these are the PoC `sumsFrom` (fuel m is enough) and the full divisor list from a factorisation.
  - Every factor prime must be in P (`inP`) and `fprod f == m` must hold.
  - `pairs` drops an odd last digit, and a factor ≥ 2^64 would pack wrongly. Both only make the `fprod` test fail.
- **q < p:** `primeChk` has `Nat.blt q p && inP P q` (Core.lean:129) and inducts on p (Sound.lean:93ff.).
  - Mathematically the guard is redundant: q ≥ p already fails the a^0 test, as shown in §2.5. In this proof it is what makes `ih` applicable.
  - Small primes (< 2^16) are proved by `tdPrime`, and every factor prime, small or large, must be an entry of P.
- **finalOK:** `lbK G (N+1) N` lets the lookup see the target's own entry. That entry's truth comes from `GValid`, not from the induction, which is correct.
- **No hidden order dependence and no missing side condition.** I found no counterexample.
- **One remaining dependency:** the trust lies in the hand-written statements (`K40.lean`: `LowerBound (2^40 - 1) 82`) plus `#print axioms`. The data loader (`kdata_tree`, meta `addDecl`) is outside the soundness argument, because `kcert_sound` holds for all trees. It still has to produce terms the kernel accepts, but the kernel re-checks them.

### R2.2 Workload counts (MEASURED, my own code)
One entry per m, largest j: **1,664,219 claims, 2,545,842 sum splits, 15,916,550 product splits, 161,681 Pratt records, 204 λ-shortcut claims.** These are identical to the primary's numbers.
- Plugging my counts into the primary's model (6.6 ms per claim + 3.4 ms per product split, plus 0.53 s per module and 9.3 ms per Pratt record) gives 18.1 CPU-h for claims alone, consistent with "about 18 CPU-h".
- Compared with the streamed certificate: 43% fewer claims, 38% fewer sum splits, 43% fewer product splits. Product splits per claim are not reduced, because distinct-m entries have the same divisors as the repeats they replace.

### R2.3 Is 8 claims per 4-bit band representative? Not for estimating totals; it is adequate for fitting coefficients only with caveats
Product splits per claim (MEASURED): p50 = 5, p90 = 23, p99 = 79, p99.9 = 287, max = 4,607 (m = 2^61 − 2). The top 1% of claims carry 17.5% of all product splits. The coefficient of variation per band rises from 1.2 (bits 17–20) to 3.8–4.6 (bits 57–64). In the top band, the top 1% (one claim out of 36) carries 78% of the product splits.
- **Sampling error:**
  - The relative standard error of a band mean from 8 claims is 0.42–1.64.
  - For the total model cost, a stratified 8-per-band estimate has a relative SE of about 0.17.
  - Monte Carlo (300 draws) of estimating total product splits from 8 per band: estimate/true p5 = 0.68, median = 0.98, p95 = 1.41.
- **The ≈18 CPU-h figure does not carry this error.** It applies fitted coefficients to the exact total counts above. The sample matters only through the coefficients. The risks there are (CONJECTURE, not measured):
  1. **Depth:** the sample sub-table has depth ~11 against ~21 for the full table. Lookup cost per split could be up to about 2x higher in the full run, if lookup walking dominates over the 9-step `guessK` power evaluations.
  2. **Heavy claims:** only 128 claims were sampled, so the rare heavy claims (≥ 300 product splits; about 1,700 of them) are almost never in the fit. If per-split cost or memory grows superlinearly with a claim's divisor count, the fit misses it.
  3. **Memory:** the heavy tail decides per-declaration memory rather than CPU. A declaration's size should be bounded by summed splits, not by claim count. The k=40 kill at 260 claims near 2^40 is consistent with this.
- **Recommendations:**
  - Time a sample containing the top ~50 claims by product splits, plus random claims, against the full-depth tree (or a sub-table padded to depth 21).
  - Batch claims by cumulative (claims + product splits), not by a fixed claim count.

# D2 · Reproduction and limits of the tests

All checks were designed after the blind note. They address possible failure mechanisms. They do not generate or certify the enormous general witnesses of E. No C code or C data tables are executed or imported. A supplies the two rebuilt data sets and B supplies its frozen validation and sparse scope. Independently written tests are in this directory.

## Replay

From the repository root on the D2 branch with Bash, Git, GNU tar, GCC/G++, Python, SQLite and NumPy, use an external work directory with about 2 GB free. The run here used Linux, Python 3.12.16, SQLite 3.55.0, NumPy 2.3.5, GCC/G++ 14.2.0. SQLite serialization and A's display formatting can be platform dependent. A mismatched digest stops the run.

```bash
set -euo pipefail
A=70d0c6226ec4da40e581334ff473f6e300f90d73
B=c847aec7416d14e6d1ba49b5699003cedb3f62a4
C=48f5a47259b9461bbab543cc8df6df4474949af7
git fetch --no-tags origin "$A" "$B" "$C"
work=$(mktemp -d)
bash research/structure-atlas/D2-adversarial/replay.sh "$PWD" "$work/run"
```

[replay.sh](replay.sh) exports only the needed inputs from the two fixed Git objects, checks the C document identities, verifies A's 24-file release and regenerates the pure 1m and 400m runs. Both snapshots are closed and made read-only. B's preflight verifies the fixed manifest digest, run names, endpoints, metadata, fingerprints and absence of SQLite sidecars before use and again at the end. Five deterministic text outputs are compared byte for byte. No generated database is committed. For just the arithmetic of the construction run `python3 research/structure-atlas/D2-adversarial/plans.py` without any data files.

| Input | SHA-256 |
|---|---|
| A MANIFEST.json | `73dba8f1e84ccd843c425e55f65933cd68d667c31302ff3f34d33c5fb9e75bbb` |
| 1m atlas.sqlite | `ef94b0d92bb12d2f9a7462a3dbd12327f86c44b018fb8f01f6036d9671be8950` |
| 400m cost.bin | `939a78d3ddf819c042cbbb386b7f46f1dd4177639947d5708e9f41e42ef7bc6f` |
| 400m flags.bin | `23bdb7fc4629f11e4819d9a1fa60b17201bf6135fd0b581c87454177505d01f7` |

The admissibility rules are [AUDITED-RANGES.md](https://github.com/Polik9000/integer-complexity-lab/blob/c847aec7416d14e6d1ba49b5699003cedb3f62a4/research/structure-atlas/B-audit/AUDITED-RANGES.md) and [CORRECTIONS.md](https://github.com/Polik9000/integer-complexity-lab/blob/c847aec7416d14e6d1ba49b5699003cedb3f62a4/research/structure-atlas/B-audit/CORRECTIONS.md). Only prices and flags are taken from the large contiguous layer. All individual lists used from A are from the complete pure million. No sparse list is presumed complete. No comparison depends on a stored decimal defect.

## Finite falsification results

### 1. Root constraints and independent optima

[trees.py](trees.py) · [output](trees.txt). Combine layers by total leaf count, using all pairs of optimal children. Every optimal child is already in a previous layer and has value at most the parent. Products by 1 cannot improve or tie, so retaining only first-discovery layers plus their ties is exhaustive. For both grammars through 4,096 the prices coincide. All ordinary costs and 12,942 unordered root pairs match A. The comparison uses separately computed small optima. No analogous global equality of the grammars is inferred.

In the 1m snapshot all 4,275,220 root pairs have the stated cost. There are 423 equal-operand pairs. The product tests of [BLIND.md](BLIND.md) passed for 5,158,936 nontrivial backward allocations and 4,415,543 forward allocations. After cancellation the tested inequality is precisely subadditivity at the corresponding quotient or multiple. These checks test the consistency of the supplied prices. They cannot establish lower bounds independently. There are 38,268 mixed-residue sum roots of multiples of three and **zero** with both operands divisible by three. Thus the latter sum inequality got no nontrivial empirical coverage.

Only the 606 nonempty independent prices of B among 739 canonical decimal keys are admitted after joining and checking equality with A. All wide overlaps agree. All 154 pairs with both endpoints admitted tie on tripling. This selected sample is unsuitable for estimating the frequency of drops.

### 2. Can a carry conceal a split?

[separation.cpp](separation.cpp) · [output](separation.txt). For every unordered proper product $n=df\le10^6$ with $d\le f$, take every $k\ge1$ with $3^k<n$ and $b=n\bmod 3^k>0$. Put $L=\lfloor\log_3 b\rfloor$, $R=(s(d)s(f)-s(n))/2$ and $w=\lfloor\log_3 d\rfloor-\nu_3(d)$. These are exact integers. The number of carries is exactly R. No constituent moves more than R places, and a block $d3^r$ spans w positions. The argument in [RIGIDITY-CHECK.md](RIGIDITY-CHECK.md) therefore predicts $d\mid b$ when $k-L-R>w$.

There were 5,985,517 pairs and 61,863,682 projections. All 4,887,970 satisfying the separation test passed. Of these 282,016 had a tight root and $s(d)>1$, including 164,519 with actual carries. Weakening the strict test to equality included 239,778 tight violations. Ignoring carries included 6,397,182. The two sets overlap. At $84=4\cdot21=3^4+3$ we have $L=1,R=2,w=1$, hence equality and $4\nmid3$.

### 3. Whole observable chains

[chains.cpp](chains.cpp) · [prefixes](chains.txt). Start at each positive 3-free seed through $\lfloor400000000/3\rfloor$, **including 1**. This partitions the 133,333,333 observed edges among 88,888,889 seeds. The program checks monotonicity and the exposed product at zero savings for inputs above 1. It records every prefix ending in a positive saving, so a seed can contribute to several rows. The prefix text concatenates single digits in chronological order. Each row gives the least observed seed and the ordinary prices through that prefix.

There were 5,489,673 strict drops, 7,019 adjacent positive pairs and 27 seeds witnessing both $K\ge3$ and $\Delta\ge3$. At 38,249 the first saving occurs at 6. At 236,519 the prefix is 100001. At 1,081,079 it is 12, and at 203,999 it is 21. No finite endpoint certifies an infinite tail. The example 4,721,323 with $C(3t)<C(t)$ also occurs in [Altman, Table 1](https://arxiv.org/pdf/1606.03635#page=9). We use the two verified prices, independent of any claim about subsequent drops.

### 4. Eventual offsets versus finite roots

[offsets.py](offsets.py) · [output](offsets.txt). Reverse all paths starting at $(a,0)$ with price $C_*(a)$. Push additions forward in increasing offset. A non-pure multiplier goes from a smaller coefficient to a larger one, multiplying the offset by $d=3^r u$ and increasing the price by $C(d)-3r$. Repeated multiplication by 3 suffices for pure-power prices. All first labels, including pure powers and ties, are recovered independently at the queried offsets. The order by coefficient then offset is topological. A path never needs to decrease an offset in this orientation. The finite cap therefore causes no missing path below it.

The base coefficients are 1 through 107 and 683. In addition to $C_*(1)=0$, use [H. Altman, Theorem 8.2 and proof, pp. 30–31](https://arxiv.org/pdf/1606.03635#page=30) for stability of 2 through 106 and of 321 and 2049. This published computation is an external input to the offset examples. I did not repeat its low-defect covering search. The analytic review of E is independent of it. All nonterminal ordinary prices for the offset table come from the separate leaf computation through 4,096.

* Checked 442,476 states including offset zero for the two-sided bounds and available tripling inequalities. For $1\le b\le32$, $k\ge1$, $2b<a3^k+b\le10^6$, there were 29,672 finite comparisons to eventual predictions. There were 18,132 price matches and 13,401 joint price and root matches. A joint match disappeared at the next exponent 1,678 times. These counts are **not** tests past a known onset.
* For each allowed $3\nmid a$, every $2\le t\le106$ with $t<a$, every $h\ge1$ with $3^h\mid a+t$, and every $j\ge0$ with $3^j b\le4096$, compare (4) to the reversed paths. Of 10,162 comparisons, 3,513 passed both the strict margin test and the finite quotient test of [ATTACKS.md](ATTACKS.md). All 3,513 agreed. Only 12 had a predicted score strictly below the pure score. **None** of the certified cases had a common divisor of a and t above one. The common-divisor question is addressed analytically and in the digit tests below.
* There were 3,645 disagreements without the strict margin and three disagreements with the margin but without the quotient certificate. Failure of a sufficient test is inconclusive. Both the known 79 case and the wrong normalized-minimum variant at 683 are detected. See [COUNTEREXAMPLES.md](COUNTEREXAMPLES.md).

### 5. Synthetic patterns and actual carries

[plans.py](plans.py) · [output](plans.txt). The record test streams ordinary prices starting from an arbitrary translated stable baseline. It compares all intermediate and final drop vectors including eleven trailing zeros against the planned profiles. Tested all $4^7=16,384$ words on $0,1,2,7$, including the empty support via padding. Separate controls show erasure for a tie and a subcritical old drop.

The digit test uses run-length encoded ternary integers. It advances across a constant interval only when the carry is unchanged. The addition routine matches ordinary arithmetic and carry counts for all 15,625 pairs below 125. For each of three consecutive m choices it tries all three low corrections and infers z from the requested surplus using the **measured** weight after low carries. It then checks (7), the position bounds, the explicit sufficient size of a, every digit recurrence and the entire model profile. The 1,024 length-five words over $0,1,3,19$ plus ten directed lists include waits of 1,500 and 2,000, adjacent sizes 1 and $10^9$ in both orders, twelve identical drops, a sixteen-entry alternating list and symmetric cases.

Across 3,102 trials and 11,667 steps, all three correction choices occurred. At 2,990 steps both a and t were even, witnessed by digit-sum parity. These are genuine common divisors of **model inputs**. The assigned cost $3z+s(r)$ and the transition are the assumed analytic model in this test. The exponents enforce digit conditions and the size test on a. No onset for stability of t, initial separation margin or exactness in k is certified by this program.

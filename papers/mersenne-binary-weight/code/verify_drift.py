#!/usr/bin/env python3
"""Finite certificate for the manuscript (Lemma 4.1, "drift certificate").

Python >= 3.10, standard library only. No floating point is used anywhere.

What is checked (notation of the manuscript, Section 4):

    m = 20160 = 2^6 * 3^2 * 5 * 7,   P = {2, 3, 5, 7},   a = {2:1, 3:2, 5:3, 7:4},
    c = 166/125,   S = 10^6 (scale),   margin delta = 1/2000.

For an integer vector v on {0, ..., m-1} put V = v / S. The certificate is valid if

  (C1) max v - min v < 8 S                       (oscillation of V below 8), and
  (C2) for every state s there is a prime p in P with
           a_p + (s mod p) - c log2 p + (1/p) sum_{j<p} V(y_j) - V(s) <= -delta,
       where y_j = floor((s + j m) / p).

(C2) is tested exactly: multiplied by p*S it reads N(s,p) <= p*S*c*log2(p), where
N(s,p) = p*(S*(a_p + s mod p) - v(s) + S*delta) + sum_j v(y_j) is an integer. For an
integer N, N <= log2(X) holds iff N <= X.bit_length() - 1, with X = p**(p*S*c).

The vector v itself is produced by an untrusted heuristic (30 rounds of a rounded
value iteration, as in D1 of PR #16). Only check() matters for the proof; the
generator is here so that nothing has to be downloaded. The SHA-256 of the
generated vector must equal the digest published in F (PR #18), which ties this
independent implementation to the audited one.

Usage:  python3 -I verify_drift.py            (prints a JSON report, exit 0 on PASS)
"""

from __future__ import annotations

import hashlib
import json
import sys
from fractions import Fraction
from functools import lru_cache
from math import ceil, prod

M = 20160
PRIMES = (2, 3, 5, 7)
A = {2: 1, 3: 2, 5: 3, 7: 4}
C = Fraction(166, 125)
S = 10**6
DELTA = Fraction(1, 2000)
SC = 1_328_000          # S * C, an integer
SD = 500                # S * DELTA, an integer
F_DIGEST = "dd1a01d78493f6a5f631cb5eb42087c87ef26d096b45fc96aa408aa257209be4"


class CertificateError(ValueError):
    pass


def need(ok: bool, what: str) -> None:
    if not ok:
        raise CertificateError(what)


def successors(s: int, p: int) -> list[int]:
    return [(s + j * M) // p for j in range(p)]


# ---------------------------------------------------------------- generator
def generate(rounds: int = 30) -> list[int]:
    """Heuristic search for v (untrusted). Written from the specification:
    v_{i+1}(s) = min_p [ S(a_p + s mod p) - 1328*L_p + ceil(mean_j v_i(y_j)) ],
    L_p = floor(1000 log2 p), starting from v_0 = 0."""
    L = {p: (p**1000).bit_length() - 1 for p in PRIMES}
    succ = {p: [successors(s, p) for s in range(M)] for p in PRIMES}
    v = [0] * M
    for _ in range(rounds):
        new = []
        for s in range(M):
            best = None
            for p in PRIMES:
                total = sum(v[y] for y in succ[p][s])
                cand = S * (A[p] + s % p) - 1328 * L[p] + (-(-total // p))
                if best is None or cand < best:
                    best = cand
            new.append(best)
        v = new
    return v


# ---------------------------------------------------------------- checker
@lru_cache(maxsize=None)
def log_floor(p: int) -> int:
    """floor(p * S * c * log2 p) = floor(log2(p ** (p * S * c))), exactly."""
    return (p ** (p * SC)).bit_length() - 1


def check(v: list[int]) -> dict:
    need(M == prod((2,) * 6 + (3, 3, 5, 7)), "modulus")
    need(S * C == SC and S * DELTA == SD, "scale")
    need(isinstance(v, list) and len(v) == M, "length")
    need(all(type(x) is int for x in v), "integers")
    lo, hi = min(v), max(v)
    need(hi - lo < 8 * S, "oscillation")                         # (C1)
    choice = []
    n_admissible = []
    worst = None
    for s in range(M):
        ok = None
        count = 0
        for p in PRIMES:
            ys = successors(s, p)
            need(all(0 <= y < M for y in ys), "successor range")
            need(all((s + j * M) % p == s % p for j in range(p)), "remainder")
            n = p * (S * (A[p] + s % p) - v[s] + SD) + sum(v[y] for y in ys)
            if n <= log_floor(p):              # (C2), exact
                count += 1
                if ok is None:                 # report the smallest admissible prime
                    ok = p
                    slack = Fraction(log_floor(p) - n, p)   # >= 0, in units 1/S
        need(ok is not None, f"drift fails at state {s}")
        choice.append(ok)
        n_admissible.append(count)
        if worst is None or slack < worst[0]:
            worst = (slack, s, ok)
    counts = {p: choice.count(p) for p in PRIMES}
    return {
        "states": M,
        "oscillation": f"{hi - lo}/{S}",
        "min_max": [lo, hi],
        "right_hand_sides": {p: log_floor(p) for p in PRIMES},
        "smallest_admissible_prime_counts": counts,
        "states_with_exactly_1_2_3_4_admissible_primes":
            [n_admissible.count(k) for k in (1, 2, 3, 4)],
        "smallest_slack_below_margin": [str(worst[0]), worst[1], worst[2]],
    }


def example(v: list[int], s: int = 1590) -> dict:
    """The worked example of the proof of Lemma 4.1 (state s, prime 2), exact."""
    p = 2
    ys = successors(s, p)
    lhs = A[p] + s % p - C * Fraction(log_floor(p), p * SC) \
        + Fraction(sum(v[y] for y in ys), p * S) - Fraction(v[s], S)
    # log_floor(2)/(2*SC) <= log2 2 = 1, so lhs is an upper bound of the true
    # drift up to the rounding of c*log2 p, which is exact for p = 2.
    need(log_floor(2) == 2 * SC, "c log2 2 is exact")
    return {"state": s, "prime": p, "v(s)": v[s],
            "successors": ys, "v(successors)": [v[y] for y in ys],
            "drift_times_S": str(lhs * S)}


def digest(v: list[int]) -> str:
    return hashlib.sha256("".join(f"{x}\n" for x in v).encode("ascii")).hexdigest()


# ---------------------------------------------------------------- constants
def budget() -> dict:
    """Exact arithmetic for the constants used in Sections 5 and 6."""
    flush = (2,) * 6 + (3, 3, 5, 7)
    need(prod(flush) == M, "flush product")
    T0, K = 100_000, 10**24
    b = T0 + len(flush)
    # Lemma 5.2: per-cycle mean excess.  -T0*delta + osc(V) + flush cost < -5.
    flush_cost = sum(A[p] + p - 1 for p in flush)
    need(flush_cost == 37, "flush cost")
    need(-T0 * DELTA + 8 + flush_cost == -5, "cycle mean")
    # |excess of one step| <= 10 because 0 < c log2 p < 4 and a_p + r <= 10.
    need(max(A[p] + p - 1 for p in PRIMES) == 10 and 0 < 3 * C < 4, "step bound")
    # Chebyshev: Var(Y) <= (10 b)^2, Var(X_p) <= b^2.
    bad = Fraction(100 * b * b, K) + 4 * Fraction(b * b * 100**2, K)
    need(bad == Fraction(40100 * b * b, K) and bad < Fraction(5, 10**10), "Chebyshev")
    need(40 * (Fraction(2 * K, 100) + 1) <= K, "padding")
    mean = -3 + (3 + 40 * (b + 1)) * bad
    need(mean < -2, "mean of w_D minus c log2 D, divided by K")
    # Supply: P = 210^(2K(b+1)+10) is divisible by everything the K cycles,
    # the completion and the final digit base D need.
    E = 2 * K * (b + 1) + 10
    need(K * (T0 + 6) + 6 <= E and ceil(K * (b + Fraction(1, 100))) <= K * (b + 1), "supply")
    # Section 5 end: tau = c - 10^-6 > 0 and the extra 1/(6(b+1)) term.
    need(6 * (b + 1) < 10**6 and Fraction(1, 6 * (b + 1)) == Fraction(1, 600066),
         "6(b+1) < 10^6, i.e. 1/(6(b+1)) = 1/600066 > 10^-6")
    need(C > Fraction(1, 10**6), "tau = c - 10^-6 > 0")
    # Thresholds of the corollaries.
    need(C - 1 == Fraction(41, 125) and 4 - 3 * C == Fraction(2, 125), "corollaries")
    return {"p_bad_bound": str(bad), "mean_gap_over_K_bound": str(mean)}


def controls(v: list[int]) -> list[str]:
    """Tampered copies that must be rejected."""
    out = []
    lo = min(v)
    for name, w in [
        ("zero vector", [0] * M),
        ("state 23 raised to span 8S", v[:23] + [lo + 8 * S] + v[24:]),
        ("state 20000 lowered by S", v[:20000] + [v[20000] - S] + v[20001:]),
        ("non-integer entry", v[:5] + [Fraction(v[5])] + v[6:]),
    ]:
        try:
            check(w)
        except CertificateError as exc:
            out.append(f"{name}: rejected ({exc})")
        else:
            raise SystemExit(f"FAIL: tampered copy accepted: {name}")
    return out


def main() -> int:
    v = generate()
    report = check(v)
    report["vector_sha256"] = digest(v)
    report["matches_F_digest"] = report["vector_sha256"] == F_DIGEST
    report["controls"] = controls(v)
    report["budget"] = budget()
    report["example"] = example(v)
    print(json.dumps(report, indent=2))
    if not report["matches_F_digest"]:
        print("FAIL: vector differs from the audited one", file=sys.stderr)
        return 1
    print("PASS", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())

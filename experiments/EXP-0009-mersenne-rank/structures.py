"""Finite tests of constructions and bounds. All arithmetic decisions use integers."""
from collections import Counter
import json
from math import isqrt, log2
from pathlib import Path
import resource
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
from algorithms.exact_single import ExactSearch, min_ones_lower
from algorithms.exact_table import complexity_table, optimal_expression
from algorithms.expression import add, evaluate, mul
from upper import P, Q, reconstruct

M = 2**67 - 1


def checked(s, n):
    t = evaluate(s)
    if t.value != n:
        raise ValueError((n, t))
    return t.ones


def elementary():
    # A separate trial-division test for this pair only, not the ICL factorizer.
    if P * Q != M or any(x % d == 0 for x in (P, Q) for d in range(2, isqrt(x)+1)):
        raise ValueError("Cole pair")
    z = 4
    for _ in range(65):
        z = (z*z-2) % M
    # From q=134h+1 and q=+/-1 mod 8 get h=0,1 mod 4.
    h = (isqrt(M)-1)//134
    if z == 0 or any(x % 134 != 1 or x % 8 not in (1, 7) for x in (P, Q)):
        raise ValueError("congruences")
    return {"limit": isqrt(M), "factors": [P, Q], "trial_to": [isqrt(x) for x in (P,Q)],
            "ll_residue": z, "h_max": h, "sieve_count": h//4+(h+3)//4,
            "classes_mod536": sorted(x for x in range(536) if x % 134 == 1 and x % 8 in (1,7))}


def residue_rows(mod, budget):
    """Maximum value per nonempty class at each exact cost (padding is legal)."""
    if mod < 1 or budget < 1:
        raise ValueError("positive parameters")
    rows = [{}, {1 % mod: 1}]
    for k in range(2, budget+1):
        pool = {}
        for i in range(1, k//2+1):
            for a in rows[i].values():
                for b in rows[k-i].values():
                    x, y = a+b, a*b
                    r, s = x % mod, y % mod
                    if x > pool.get(r, 0):
                        pool[r] = x
                    if y > pool.get(s, 0):
                        pool[s] = y
        rows.append(pool)
    return rows


def modular(mod):
    t = time.process_time()
    rows = residue_rows(mod, 144)
    def lb(x):
        return next((i for i, r in enumerate(rows) if r.get(x % mod, 0) >= x), 145)
    return {"modulus": mod, "cells": sum(map(len, rows)), "cpu_s": round(time.process_time()-t,4),
            "lb": {str(n): lb(n) for n in (P,Q, M, M-1, 2**61-1, 2**68-1, 2**69-1)}}


def sequences(limit):
    f, l = [0, 1], [2, 1]
    while f[-1] <= limit:
        f.append(f[-1]+f[-2])
        l.append(l[-1]+l[-2])
    return f, l


def greedy(n, seq, first):
    answer = []
    for i in sorted(range(first, len(seq)), key=seq.__getitem__, reverse=True):
        if seq[i] <= n:
            n -= seq[i]
            answer.append(i)
    if n:
        raise ValueError("incomplete expansion")
    return answer


def horner(n, table):
    if n < len(table):
        return optimal_expression(n, table)
    s = mul("1+1", horner(n//2, table))
    return add(s, "1") if n % 2 else s


def terms(f, l, table):
    """Construct legal F_i and L_i expressions. Signed identities are rearranged first."""
    fe = [None, "1"]
    le = ["1+1", "1"]
    candidates = 0
    for i in range(2, len(f)):
        a, b = [horner(f[i], table)], [horner(l[i], table), add(le[-1], le[-2])]
        if i >= 3:
            a.append(add(fe[-1], fe[-2]))
        m = i//2
        if i % 2:
            a.append(add(mul(fe[m], fe[m]), mul(fe[m+1], fe[m+1])))
        else:
            a.append(mul(fe[m], le[m]))
            if m % 2:
                b.append(add(mul(le[m], le[m]), "1+1"))
        for d in range(1, (i+1)//2, 2):
            a.append(add(mul(fe[i-d], le[d]), fe[i-2*d]))
            b.append(add(mul(le[i-d], le[d]), le[i-2*d]))
        candidates += len(a)+len(b)
        fe.append(min(a, key=lambda s: checked(s, f[i])))
        le.append(min(b, key=lambda s: checked(s, l[i])))
    return fe, le, candidates


def paired(indices, fe, le):
    """For each parity separately allow singleton or consecutive pair in its sorted list."""
    out, trials = [], 0
    for parity in (0, 1):
        v = sorted(i for i in indices if i%2 == parity)
        if not v:
            continue
        best = [None, fe[v[0]]]
        for j in range(1, len(v)):
            m, d = (v[j]+v[j-1])//2, (v[j]-v[j-1])//2
            prod = mul(le[m], fe[d]) if d%2 else mul(fe[m], le[d])
            pair = prod if j == 1 else add(best[-2], prod)
            best.append(min(add(best[-1], fe[v[j]]), pair, key=lambda s: s.count("1")))
            trials += 1
        out.append(best[-1])
    return "+".join(out), trials


def fibonacci():
    f, l = sequences(2**69)
    fe, le, candidates = terms(f, l, complexity_table(10000))
    data = {}
    for k in range(2, 70):
        n = 2**k-1
        z, u = greedy(n, f, 2), greedy(n, l, 0)
        if any(a-b < 2 for a, b in zip(z, z[1:])):
            raise ValueError("adjacent indices")
        grouped, trials = paired(z, fe, le)
        row = {"indices": z, "lucas_indices": u, "trials": trials,
               "direct_lb": sum(max(1, min_ones_lower(f[i])) for i in z),
               "direct_ub": checked("+".join(fe[i] for i in z), n),
               "paired_ub": checked(grouped, n),
               "lucas_ub": checked("+".join(le[i] for i in u), n)}
        if k == 67:
            row["components_lb"] = [min_ones_lower(f[i]) for i in z]
            row["parity_lb"] = sum(min_ones_lower(sum(f[i] for i in z if i%2 == h))
                                   for h in (0,1))
            row["first_two_lb"] = sum(row["components_lb"][:2])
        data[k] = row
    return {"candidates": candidates, "cases": data}


def cost_block(a, b):
    """Increment costs on the exponent, one block of 2**a * 3**b positions."""
    rows = {}
    for j in range(b+1):
        for i in range(a+1):
            if i == j == 0:
                row = [0]
            elif i == 0:
                row = [s+2+r for s in rows[0,j-1] for r in range(3)]
            elif j == 0:
                row = [s+1+r for s in rows[i-1,0] for r in range(2)]
            else:
                x, y = rows[i-1,j], rows[i,j-1]
                row = [min(x[r//2]+1+r%2, y[r//3]+2+r%3) for r in range(2**i*3**j)]
            rows[i,j] = bytearray(row)
    v = rows[a,b]
    return v, sum(map(len, rows.values()))


def block_info(a, b):
    v, states = cost_block(a, b)
    d = len(v)
    return {"a":a,"b":b,"base":d,"sum":sum(v),"states":states,"hist":dict(Counter(v)),
            "ratio_approx":sum(v)/d/log2(d)}


def binary_excess(k):
    return k.bit_length()-1 + k.bit_count()-3


def exponent_costs(limit, seeds=None):
    """Smallest overhead in the chosen grammar. No claim of global optimality."""
    costs = [0, -1]
    how = [None, None]
    for k in range(2, limit+1):
        options = [(costs[-1]+1, 1)]
        for p in (2,3):
            if k % p == 0:
                options.append((costs[k//p]+p-1, p))
        if k == 2:
            options.append((-1, 0))
        if seeds and k in seeds:
            options.append((seeds[k].count("1")-2*k, 0))
        v, op = min(options)
        costs.append(v)
        how.append(op)
    return costs, how


def expand(k, how, seeds):
    if k in seeds and how[k] == 0:
        return seeds[k]
    if k <= 2:
        return "1" if k == 1 else "1+1+1"
    op = how[k]
    if op == 1:
        return add(mul("1+1", expand(k-1, how, seeds)), "1")
    j = k//op
    x = "*".join(["(1+1)"]*j)
    y = add(x, "1")
    if op == 3:
        y = add(mul(x,y), "1")
    return mul(expand(j, how, seeds), y)


def exponent_scan():
    archive = ROOT/"experiments/EXP-0008-mersenne-k62plus"
    seeds = {}
    for file in ("results_k40-54.jsonl","results.jsonl"):
        for line in (archive/file).read_text().splitlines():
            old = json.loads(line)
            k = old["k"]
            s = old["ub_expression"]
            if checked(s, 2**k-1) != old["v_exact"]:
                raise ValueError(k)
            seeds[k] = s
    if set(seeds) != set(range(40,70)):
        raise ValueError("unexpected EXP-0008 coverage")
    early = ROOT/"experiments/EXP-0002-exact-mersenne-pilot/results_k20-61.jsonl"
    table = complexity_table(10000)
    for line in early.read_text().splitlines():
        old = json.loads(line)
        k = old["k"]
        if 20 <= k < 40:
            n, v = 2**k-1, old["exact"]
            seeds[k] = reconstruct(n, v, ExactSearch(table))
            if checked(seeds[k], n) != v:
                raise ValueError(k)
    if set(seeds) != set(range(20,70)):
        raise ValueError("unexpected combined coverage")
    limit = 2**18
    raw, a = exponent_costs(limit)
    seeded, b = exponent_costs(limit, seeds)
    examples = {}
    for k in [*range(2,129), 200, 257, 511, 512, 997, 1024, 2026, 4095]:
        for cost, path, seed in [(raw,a,{}), (seeded,b,seeds)]:
            if checked(expand(k,path,seed), 2**k-1) != 2*k+cost[k]:
                raise ValueError(k)
        examples[k] = [binary_excess(k), raw[k], seeded[k]]
    scans = []
    for lo, hi in [(40,69),(70,127),(128,1023),(1024,limit-1)]:
        gains = [Counter(binary_excess(k)-v[k] for k in range(lo,hi+1)) for v in [raw,seeded]]
        scans.append({"lo":lo, "hi":hi, "raw_gain":dict(gains[0]),"seeded_gain":dict(gains[1])})
    return {"samples":examples,"scans":scans,"states_each":limit}


def main():
    report = {"commit":subprocess.check_output(["git","rev-parse","HEAD"], cwd=ROOT,text=True).strip()}
    for key, task in [
            ("cole",elementary), ("fibonacci",fibonacci), ("exponent",exponent_scan),
            ("blocks",lambda: [block_info(*ab) for ab in [(5,1),(6,1),(10,2),(16,3)]]),
            ("modular",lambda: [modular(m) for m in [1,8,9,27,72,134]])]:
        t,w = time.process_time(),time.monotonic()
        result = task()
        report[key] = {"data":result, "cpu_s":round(time.process_time()-t,4),
                       "wall_s":round(time.monotonic()-w,4),
                       "rss_kib":resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
        print(key, report[key]["cpu_s"], flush=True)
        Path(sys.argv[1]).write_text(json.dumps(report,indent=1)+"\n")


if __name__ == "__main__":
    main()

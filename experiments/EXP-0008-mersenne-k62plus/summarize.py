#!/usr/bin/env python3
"""Print the EXP-0008 tables (markdown) from results.jsonl. Usage: python3 summarize.py"""
import json, sys
from pathlib import Path
rows = [json.loads(l) for l in (Path(__file__).parent / "results.jsonl").read_text().splitlines()]
B = lambda k: k.bit_length() - 1 + bin(k).count("1") - 3   # Iraids Cor. 2 bound, H = Hamming weight (our reading)
print("| k | v | A(k) | status | Iraids Cor. 2 bound | He s | exact_single s | gen s | strict s | v2 s | neg strict/v2 s | total CPU-min | max RSS MB | cert MB | records | UB | body SHA-256 |")
print("|---|---|------|------|------|------|------|------|------|------|------|------|------|------|------|------|------|")
tot = 0
for r in rows:
    c = r["cpu_s"]; cert = "gen" in c
    tot += r.get("cpu_total_s", sum(c.values()))
    st = 'CV' if cert else 'CONJECTURE'
    print(f"| {r['k']} | {r['v_exact']} | {r['A']} | {st} | {B(r['k'])} | {c['he']:.0f} | {c['exact_single']:.0f} | "
          + (f"{c['gen']:.0f} | {c['check_strict']:.0f} | {c['check_v2']:.0f} | {c['neg_strict']:.0f}/{c['neg_v2']:.0f} | " if cert else "– | – | – | – | ")
          + f"{r.get('cpu_total_s', sum(c.values()))/60:.1f} | {max(r['rss_MB'].values())} | "
          + (f"{r['cert_bytes']/1e6:.1f} | {r['gen_info']['records']} | " if cert else "– | – | ")
          + f"{r['ub_status']}{'' if r['exact_info']['peel_tight'] else ' (not peel)'} | "
          + (f"`{r['body_sha256']}`" if cert else "–") + " |")
print(f"\nSum of per-k CPU: {tot/60:.1f} CPU-min")

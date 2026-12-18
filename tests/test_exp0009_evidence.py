"""Cross-check the archived EXP-0009 statements. Full replays use the README commands."""
import json
from pathlib import Path

from algorithms.expression import evaluate

ROOT = Path(__file__).resolve().parents[1]
EXP = ROOT / "experiments/EXP-0009-mersenne-rank"
PREV = ROOT / "experiments/EXP-0008-mersenne-k62plus"


def rows(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def test_archive_pins_match_witnesses_and_both_replays():
    ranked = rows(EXP / "rank.jsonl")
    fermat = rows(EXP / "fermat.jsonl")
    assert ranked[0]["rows_sha256"] == fermat[0]["rows_sha256"]
    main = {r["tag"]: r for r in ranked[1:] + fermat[1:]}
    cover = {r["tag"]: r for batch in "abf"
             for r in rows(EXP / f"cover-{batch}.jsonl")[1:]}
    assert len(cover) == 14 and main.keys() == cover.keys()
    witnesses = {path.stem.split("-")[1].lower(): json.loads(path.read_text())
                 for path in (ROOT / "certificates/exp0009").glob("*.json")}
    old = {r["k"]: r for f in ("results_k40-54.jsonl", "results.jsonl")
           for r in rows(PREV / f)}
    for tag, r in main.items():
        c = cover[tag]
        n, v = r["n"], r["v"]
        assert n == c["target"] == r["rank_ok"]["target"]
        assert v-1 == c["gt"] == r["rank_ok"]["gt"]
        assert c["records"] == r["records"] == c["claims"]+r["primes"]
        assert "not refuted" in r["rank_bad"]["reason"]
        assert f"at {n}," in c["rejection"]
        if tag.startswith("m"):
            k = int(tag[1:])
            assert n == 2**k-1 and v == old[k]["v_exact"]
            ub = evaluate(old[k]["ub_expression"])
            assert (ub.value, ub.ones) == (n, v)
        if tag in witnesses:
            ub = evaluate(witnesses[tag]["expression"])
            assert (ub.value, ub.ones) == (n, v)
            assert "OK " in r["upper"]["out"]
    for r in rows(EXP / "old.jsonl"):
        rank = main[r["tag"]]
        assert (r["n"], r["v"]) == (rank["n"], rank["v"])
        for checker in ("strict", "v2"):
            assert r[checker+"_ok"]["out"].startswith("ACCEPTED")
            assert "not refuted" in r[checker+"_bad"]["out"]


def test_root_scores_and_strict_savings():
    m = next(r for r in rows(EXP / "rank.jsonl") if r.get("tag") == "m67")
    c = next(r for r in rows(EXP / "cover-a.jsonl") if r.get("tag") == "m67")
    d = m["nonunit"]
    n = 2**67-1
    assert (124*(n-124))**3 <= 3**140 < (125*(n-125))**3
    assert d["first"] == 2 and d["last"] == 124 and len(d["scores"]) == 123
    assert d["lb_at_1"] == 139 and min(d["scores"]) == c["min_nonunit"] == 141
    s = json.loads((EXP / "structures.json").read_text())
    a = s["exponent"]["data"]["samples"]
    for k in [*range(35, 64), *range(70, 128)]:
        assert a[str(k)][2] < a[str(k)][0]
    assert 254+a["127"][2] == 259
    b = s["fibonacci"]["data"]["cases"]
    assert sum(x["paired_ub"] < x["direct_ub"] for x in b.values()) == 65
    assert sum(b["67"]["components_lb"]) == 1488

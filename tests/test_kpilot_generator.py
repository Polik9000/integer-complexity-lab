"""EXP-0007: negative tests for the Architecture D generator (lean-cert/scripts/gen_kpilot.py) and the generated-output
linter (lean-cert/scripts/lint_kpilot.py). Pure Python; no Lean needed.

Generator tests feed mutated copies of the committed k=20 certificate and require rejection (exit 2, nothing written).
Linter tests mutate generated output *and then re-hash the manifest*, so the grammar/structure layer, not SHA-256,
has to catch each mutation.
"""
import gzip, hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
LC = ROOT / "lean-cert"
CERT = "data/certs/k20.jsonl.gz"


def recs():
    return [json.loads(l) for l in gzip.decompress((LC / CERT).read_bytes()).decode().splitlines()]


def write_cert(ws, rows, raw=None, name="mut.jsonl.gz"):
    p = ws / "data/certs" / name
    if raw is None:
        raw = "".join(json.dumps(r, separators=(",", ":")) + "\n" for r in rows)
    p.write_bytes(gzip.compress(raw.encode() if isinstance(raw, str) else raw, mtime=0))
    return "data/certs/" + name


@pytest.fixture
def ws(tmp_path):
    for f in ("lean-toolchain", "lake-manifest.json"):
        shutil.copyfile(LC / f, tmp_path / f)
    (tmp_path / "data/certs").mkdir(parents=True)
    shutil.copyfile(LC / CERT, tmp_path / CERT)
    shutil.copytree(LC / "scripts", tmp_path / "scripts")
    shutil.copytree(LC / "ICLCert/KPilot", tmp_path / "ICLCert/KPilot", ignore=shutil.ignore_patterns("Gen"))
    return tmp_path


def gen(ws, *args):
    return subprocess.run([sys.executable, "-I", "scripts/gen_kpilot.py", *args], cwd=ws, capture_output=True, text=True)


def lint(ws, name, *extra):
    return subprocess.run([sys.executable, "-I", "scripts/lint_kpilot.py", name, *extra], cwd=ws,
                          capture_output=True, text=True)


# ------------------------------------------------------------------ generator: accepted input, determinism

def test_regenerates_committed_k20_byte_identical(ws):
    assert gen(ws, CERT, "K20", "4", "1", "8").returncode == 0
    m = json.loads((LC / "data/kp/K20/MANIFEST.json").read_text())
    for f in m["files"]:
        assert (ws / f["path"]).read_bytes() == (LC / f["path"]).read_bytes(), f["path"]


def test_identical_duplicate_prime_and_larger_duplicate_claim(ws):
    rows = recs()
    pr = next(r for r in rows if r["type"] == "prime")
    cl = next(r for r in rows if r["type"] == "claim" and r["m"] > 2000)
    i = rows.index(cl)
    rows.insert(i + 1, dict(cl, j=cl["j"] - 1))          # smaller duplicate: ignored
    rows.insert(i + 1, dict(pr))                         # identical duplicate prime: ignored
    rows[-1]["records"] += 2
    c = write_cert(ws, rows)
    r = gen(ws, c, "T", "4", "1", "8")
    assert r.returncode == 0, r.stderr
    st = json.loads((ws / "data/kp/T/MANIFEST.json").read_text())["input"]["records"]
    assert st["duplicate_prime_records"] == 1 and st["duplicate_claim_records"] >= 1
    lines = "".join((ws / "data/kp/T" / f).read_text() for f in sorted(os.listdir(ws / "data/kp/T")) if f.startswith("G_"))
    assert re.search(r"^%d %d " % (cl["m"], cl["j"]), lines, re.M)


# ------------------------------------------------------------------ generator: rejected input

def _hdr(rows, **kw):
    rows[0] = dict(rows[0], **kw); return rows


def _claim(rows, pred, **kw):
    i = next(k for k, r in enumerate(rows) if r["type"] == "claim" and pred(r))
    rows[i] = dict(rows[i], **kw); return rows


def _prime(rows, **kw):
    i = next(k for k, r in enumerate(rows) if r["type"] == "prime")
    rows[i] = dict(rows[i], **kw); return rows


MUTATIONS = {
    "no_header": lambda r: r[1:],
    "header_version_2": lambda r: _hdr(r, version=2),
    "header_target_int": lambda r: _hdr(r, target=int(r[0]["target"])),
    "header_target_leading_zero": lambda r: _hdr(r, target="0" + r[0]["target"]),
    "header_table_T2": lambda r: _hdr(r, table=dict(r[0]["table"], T=2)),
    "header_extra_field": lambda r: _hdr(r, extra=1),
    "second_header": lambda r: r[:2] + [r[0]] + r[2:],
    "unknown_type": lambda r: r[:3] + [{"type": "lemma", "m": 5}] + r[3:],
    "bool_j": lambda r: _claim(r, lambda c: c["m"] == 7, j=True),
    "string_m": lambda r: _claim(r, lambda c: c["m"] == 7, m="7"),
    "negative_j": lambda r: _claim(r, lambda c: c["m"] == 7, j=-1),
    "m_one": lambda r: _claim(r, lambda c: c["m"] == 2, m=1, f=[]),
    "claim_extra_field": lambda r: _claim(r, lambda c: c["m"] == 7, note="x"),
    "wrong_product": lambda r: _claim(r, lambda c: c["m"] == 12, f=[[2, 1], [3, 1]]),
    "unsorted_factors": lambda r: _claim(r, lambda c: c["m"] == 12, f=[[3, 1], [2, 2]]),
    "zero_exponent": lambda r: _claim(r, lambda c: c["m"] == 12, f=[[2, 2], [3, 1], [5, 0]]),
    "composite_small_factor": lambda r: _claim(r, lambda c: c["m"] == 16, f=[[4, 2]]),
    "unknown_large_prime": lambda r: [x for x in r if not (x["type"] == "prime")],
    "lucas_fail": lambda r: _prime(r, a=1),
    "q_not_dividing": lambda r: _prime(r, q=r[next(k for k, x in enumerate(r) if x["type"] == "prime")]["q"] + [65537]),
    "prime_below_2_16": lambda r: r[:2] + [{"type": "prime", "p": 65521, "a": 17, "q": [2, 3, 5, 7, 13]}] + r[2:],
    "conflicting_duplicate_prime": lambda r: (lambda i: r[:i + 1] + [dict(r[i], a=r[i]["a"] + 1)] + r[i + 1:])(
        next(k for k, x in enumerate(r) if x["type"] == "prime")),
    "conflicting_duplicate_claim": lambda r: (lambda i: r[:i + 1] + [dict(r[i], f=[[2, 1], [3, 1]], m=r[i]["m"])] + r[i + 1:])(
        next(k for k, x in enumerate(r) if x["type"] == "claim" and x["m"] == 12)),
    "end_count_wrong": lambda r: r[:-1] + [dict(r[-1], records=r[-1]["records"] + 1)],
    "no_end": lambda r: r[:-1],
    "record_after_end": lambda r: r + [r[5]],
    "last_claim_not_target": lambda r: r[:-2] + r[-1:],
}


@pytest.mark.parametrize("mut", sorted(MUTATIONS))
def test_generator_rejects(ws, mut):
    rows = MUTATIONS[mut](recs())
    c = write_cert(ws, rows)
    r = gen(ws, c, "T", "4", "1", "8")
    assert r.returncode == 2 and "REJECTED" in r.stderr, (mut, r.returncode, r.stderr[-300:])
    assert not (ws / "data/kp/T").exists() and not (ws / "ICLCert/KPilot/Gen/T").exists()


RAW = {
    "float_j": lambda s: s.replace('"j":3,', '"j":3.0,', 1),
    "nan": lambda s: s.replace('"j":3,', '"j":NaN,', 1),
    "duplicate_key": lambda s: s.replace('"j":3,', '"j":3,"j":3,', 1),
    "blank_line": lambda s: s.replace("\n", "\n\n", 3),
    "crlf": lambda s: s.replace("\n", "\r\n", 2),
    "no_final_newline": lambda s: s[:-1],
    "garbage_line": lambda s: s + "garbage\n",
}


@pytest.mark.parametrize("mut", sorted(RAW))
def test_generator_rejects_raw(ws, mut):
    txt = gzip.decompress((LC / CERT).read_bytes()).decode()
    c = write_cert(ws, None, raw=RAW[mut](txt))
    r = gen(ws, c, "T", "4", "1", "8")
    assert r.returncode == 2 and "REJECTED" in r.stderr, (mut, r.stderr[-300:])


def test_generator_rejects_truncated_gzip(ws):
    raw = (LC / CERT).read_bytes()
    p = ws / "data/certs/trunc.jsonl.gz"
    p.write_bytes(raw[: len(raw) // 2])
    r = gen(ws, "data/certs/trunc.jsonl.gz", "T", "4", "1", "8")
    assert r.returncode == 2 and "REJECTED" in r.stderr


def test_generator_refuses_foreign_file_in_output(ws):
    (ws / "data/kp/T").mkdir(parents=True)
    (ws / "data/kp/T/notes.md").write_text("x")
    r = gen(ws, CERT, "T", "4", "1", "8")
    assert r.returncode == 2 and "unexpected entry" in r.stderr


def test_generator_rejects_bad_args(ws):
    assert gen(ws, CERT, "../evil", "4", "1", "8").returncode != 0
    assert gen(ws, "/abs/k20.jsonl.gz", "T", "4", "1", "8").returncode != 0


# ------------------------------------------------------------------ linter

def rehash(ws, name):
    """Recompute manifest file hashes and SHA256SUMS after a mutation (simulates a consistent forgery)."""
    d = ws / "data/kp" / name
    m = json.loads((d / "MANIFEST.json").read_text())
    for f in m["files"]:
        b = (ws / f["path"]).read_bytes()
        f["sha256"], f["bytes"] = hashlib.sha256(b).hexdigest(), len(b)
    mt = (json.dumps(m, sort_keys=True, indent=1) + "\n").encode()
    (d / "MANIFEST.json").write_bytes(mt)
    files = {f["path"]: f["sha256"] for f in m["files"]}
    files["data/kp/%s/MANIFEST.json" % name] = hashlib.sha256(mt).hexdigest()
    (d / "SHA256SUMS").write_text("".join("%s  %s\n" % (h, p) for p, h in sorted(files.items())))


def edit(ws, path, old, new, count=1):
    p = ws / path
    s = p.read_text()
    assert old in s, (path, old)
    p.write_text(s.replace(old, new, count))


G = "ICLCert/KPilot/Gen/T"
NS = "ICLCert.KPilot.T"


@pytest.fixture
def gen20(ws):
    assert gen(ws, CERT, "T", "4", "1", "8").returncode == 0
    r = lint(ws, "T", "--regen")
    assert r.returncode == 0, r.stdout
    return ws


@pytest.fixture
def gen20s(ws):
    assert gen(ws, CERT, "T", "4", "1", "8", "100", "2").returncode == 0   # slices of 100 for leaves 2, 3
    r = lint(ws, "T", "--regen")
    assert r.returncode == 0, r.stdout
    return ws


LINT_MUTS = {
    # assembly completeness
    "skip_piece_dup_left": (G + "/Assembly.lean", "%s.Gc0000_all %s.Gc0001_all" % (NS, NS), "%s.Gc0000_all %s.Gc0000_all" % (NS, NS)),
    "swap_pieces": (G + "/Assembly.lean", "%s.Gc0000_all %s.Gc0001_all" % (NS, NS), "%s.Gc0001_all %s.Gc0000_all" % (NS, NS)),
    "substitute_child": (G + "/Assembly.lean", "(r := %s.Gc0001)" % NS, "(r := %s.Gc0002)" % NS),
    "wrong_pivot_in_join": (G + "/Assembly.lean", "(p := 308)", "(p := 309)"),
    "drop_piece_theorem": (G + "/M_0000.lean", "theorem %s.Gc0003_all" % NS, "theorem %s.Gc0003_allx" % NS),
    "root_points_to_subtree": (G + "/Assembly.lean", "= true := %s.GT_all" % NS, "= true := %s.GT0_all" % NS),
    "wrong_check_function": (G + "/M_0000.lean", "Gc0000.allB (claimChk", "Gc0000.allB (primeChk"),
    # data tree
    "wrong_pivot_in_data": (G + "/Data.lean", ".split 308 ", ".split 307 "),
    "leaf_used_twice": (G + "/Data.lean", ".split 920 %s.Gc0002 %s.Gc0003" % (NS, NS), ".split 920 %s.Gc0002 %s.Gc0002" % (NS, NS)),
    "path_escape": (G + "/Data.lean", '"data/kp/T/G_0000.txt"', '"data/kp/T/../T/G_0000.txt"'),
    "path_other_table": (G + "/Data.lean", '"data/kp/T/G_0000.txt"', '"data/kp/T/G_0001.txt"'),
    "guard_removed": (G + "/Data.lean", 'G_0000.txt" ', 'G_0000.txt" --'),
    # forbidden constructs
    "axiom": (G + "/M_0000.lean", "open ICLCert.K\n", "open ICLCert.K\naxiom cheat : False\n"),
    "sorry_piece": (G + "/M_0000.lean", "= true := by decide +kernel", "= true := by sorry"),
    "native_decide": (G + "/M_0000.lean", "by decide +kernel", "by native_decide"),
    "instance": (G + "/Data.lean", "open ICLCert.K\n", "open ICLCert.K\ninstance (priority := high) : OfNat Nat 42 := ⟨1⟩\n"),
    "skip_kernel_option": (G + "/M_0000.lean", "open ICLCert.K\n", "open ICLCert.K\nset_option debug.skipKernelTC true\n"),
    "extra_import": (G + "/M_0000.lean", "import ICLCert.KPilot.Gen.T.Data\n", "import ICLCert.KPilot.Gen.T.Data\nimport Lean\n"),
    "run_cmd": (G + "/Assembly.lean", "open ICLCert.K\n", "open ICLCert.K\nrun_cmd pure ()\n"),
    "comment_smuggle": (G + "/M_0000.lean", "open ICLCert.K\n", "open ICLCert.K\n/- harmless? -/ axiom x : False\n"),
    "homoglyph_name": (G + "/M_0000.lean", "theorem %s.Gc0000_all" % NS, "theorem %s.Gс0000_all" % NS),  # Cyrillic es
    "open_namespace_shadow": (G + "/M_0000.lean", "open ICLCert.K\n", "open ICLCert.K Evil\n"),
    "macro": (G + "/Data.lean", "open ICLCert.K\n", "open ICLCert.K\nmacro \"decide\" : tactic => `(tactic| sorry)\n"),
}


@pytest.mark.parametrize("mut", sorted(LINT_MUTS))
def test_linter_rejects_mutation(gen20, mut):
    path, old, new = LINT_MUTS[mut]
    edit(gen20, path, old, new)
    rehash(gen20, "T")
    r = lint(gen20, "T")
    assert r.returncode == 1, (mut, r.stdout)


def test_linter_rejects_unhashed_change(gen20):
    edit(gen20, "data/kp/T/G_0001.txt", "\n", "\n", 1)
    p = gen20 / "data/kp/T/G_0001.txt"
    b = bytearray(p.read_bytes()); b[0] = ord("9") if b[0] != ord("9") else ord("8"); p.write_bytes(bytes(b))
    r = lint(gen20, "T")
    assert r.returncode == 1 and "sha256" in r.stdout


def test_linter_rejects_rehashed_data_change(gen20):
    p = gen20 / "data/kp/T/G_0001.txt"
    s = p.read_text().split("\n")
    a, b, c = s[0].split(); s[0] = "%s %d %s" % (a, int(b) + 1, c)       # raise one claim; same length unless 9->10
    p.write_text("\n".join(s))
    rehash(gen20, "T")
    r = lint(gen20, "T")
    assert r.returncode == 1 and "stale-data guard" in r.stdout


def test_linter_rejects_extra_file(gen20):
    (gen20 / G / "Extra.lean").write_text("axiom x : False\n")
    assert lint(gen20, "T").returncode == 1


def test_linter_regen_detects_consistent_forgery(gen20):
    p = gen20 / "data/kp/T/G_0000.txt"
    s = p.read_text().split("\n")
    a, b, c = s[3].split(); s[3] = "%s %d %s" % (a, int(b) - 1, c)
    p.write_text("\n".join(s))
    t = (gen20 / G / "Data.lean").read_text()
    from importlib import util
    spec = util.spec_from_file_location("g", LC / "scripts/gen_kpilot.py"); g = util.module_from_spec(spec); spec.loader.exec_module(g)
    nb = p.read_bytes()
    t = re.sub(r'("data/kp/T/G_0000.txt") \d+ \d+', lambda m: '%s %d %d' % (m.group(1), len(nb), g.fnv1a64(nb)), t)
    (gen20 / G / "Data.lean").write_text(t)
    rehash(gen20, "T")
    assert lint(gen20, "T").returncode == 0          # structurally fine (a weaker but valid table) ...
    r = lint(gen20, "T", "--regen")
    assert r.returncode == 1 and "regenerated" in r.stdout   # ... but not what the certificate produces


SLICE_MUTS = {
    "slice_skipped": ("(all_of_take_drop _ 100 _ %s.Gc0002_s1 " % NS, "(all_of_take_drop _ 100 _ %s.Gc0002_s0 " % NS),
    "slice_size_changed": ("(all_of_take_drop _ 100 _ %s.Gc0002_s0 " % NS, "(all_of_take_drop _ 101 _ %s.Gc0002_s0 " % NS),
    "slice_take_dropped": ("theorem %s.Gc0002_s0 : ((KTree.toL %s.Gc0002 []).take 100)" % (NS, NS),
                           "theorem %s.Gc0002_s0 : ((KTree.toL %s.Gc0002 []).take 99)" % (NS, NS)),
}


@pytest.mark.parametrize("mut", sorted(SLICE_MUTS))
def test_linter_rejects_slice_mutation(gen20s, mut):
    old, new = SLICE_MUTS[mut]
    mod = next(f for f in sorted(os.listdir(gen20s / G)) if f.startswith("M_") and old in (gen20s / G / f).read_text())
    edit(gen20s, G + "/" + mod, old, new)
    rehash(gen20s, "T")
    r = lint(gen20s, "T")
    assert r.returncode == 1, (mut, r.stdout)


def test_cost_layout_lints_and_regenerates(ws):
    r = gen(ws, "--layout", "cost", "--checker", "fast", "--leaf-ms", "2000", CERT, "TF")
    assert r.returncode == 0, r.stderr
    r = lint(ws, "TF", "--regen")
    assert r.returncode == 0, r.stdout
    a = ws / "ICLCert/KPilot/Gen/TF/Assembly.lean"
    t = a.read_text()
    m = re.search(r"(\S+)_ok (\S+)_ok\n", t)                  # first join: use the left piece twice
    a.write_text(t[:m.start()] + "%s_ok %s_ok\n" % (m.group(1), m.group(1)) + t[m.end():])
    rehash(ws, "TF")
    assert lint(ws, "TF").returncode == 1


def test_statement_check(ws):
    assert gen(ws, CERT, "K20", "4", "1", "8").returncode == 0
    assert lint(ws, "K20", "--statement", "ICLCert/KPilot/K20.lean").returncode == 0
    edit(ws, "ICLCert/KPilot/K20.lean", "(2 ^ 20 - 1) 42", "(2 ^ 20 - 1) 43")
    assert lint(ws, "K20", "--statement", "ICLCert/KPilot/K20.lean").returncode == 1


# ------------------------------------------------------------------ round-1 review findings (generator specialist F-5..F-9, F-15)

@pytest.mark.parametrize("mut", ["huge_j", "huge_exponent", "m_above_target"])
def test_generator_rejects_review_findings(ws, mut):
    rows = recs()
    if mut == "huge_j":
        rows = _claim(rows, lambda c: c["m"] == 7, j=10 ** 7)
    elif mut == "huge_exponent":
        rows = _claim(rows, lambda c: c["m"] == 16, f=[[2, 10 ** 12]])
    else:
        rows = rows[:-2] + [dict(rows[-2], m=int(rows[0]["target"]) * 3, f=[[3, 2]] + rows[-2]["f"][1:])] + rows[-1:]
    r = gen(ws, write_cert(ws, rows), "T", "4", "1", "8")
    assert r.returncode == 2 and "REJECTED" in r.stderr, (mut, r.stderr[-300:])


@pytest.mark.parametrize("args", [["--layout", "cost", "--leaf-ms", "nan", CERT, "T"],
                                  ["./data/certs/k20.jsonl.gz", "T", "4", "1", "8"],
                                  ["data/certs/../certs/k20.jsonl.gz", "T", "4", "1", "8"]])
def test_generator_rejects_bad_options(ws, args):
    assert gen(ws, *args).returncode != 0


def test_lint_regen_refuses_manifest_path_escape(gen20, tmp_path):
    d = gen20 / "data/kp/T"
    m = json.loads((d / "MANIFEST.json").read_text())
    m["input"]["path"] = "../../outside.jsonl.gz"
    (d / "MANIFEST.json").write_text(json.dumps(m, sort_keys=True, indent=1) + "\n")
    rehash(gen20, "T")
    r = lint(gen20, "T", "--regen")
    assert r.returncode == 1 and "refusing to regenerate" in r.stdout
    assert not (gen20.parent / "outside.jsonl.gz").exists()


# ------------------------------------------------------------------ round-2 review findings (R2-G1, R2-L1)

def test_claim_cost_caps_sum_splits():
    from importlib import util
    spec = util.spec_from_file_location("g", LC / "scripts/gen_kpilot.py"); g = util.module_from_spec(spec); spec.loader.exec_module(g)
    m = 2 ** 61 - 1
    with pytest.raises(g.Reject):
        g.claim_cost(m, 3 * m.bit_length() - 3, g.pack([m, 1]))     # j at the generator's bound: ~2e10 sum splits
    assert g.claim_cost(1048575, 41, g.pack([3, 1, 5, 2, 11, 1, 31, 1, 41, 1])) > 0


def test_linter_rejects_all_pieces_in_one_module(ws):
    assert gen(ws, "--layout", "cost", "--checker", "fast", "--leaf-ms", "500", "--module-ms", "3000", CERT, "TF").returncode == 0
    d = ws / "ICLCert/KPilot/Gen/TF"
    mods = sorted(f for f in os.listdir(d) if f.startswith("M_"))
    assert len(mods) >= 3
    first = (d / mods[0]).read_text()
    for f in mods[1:]:
        body = (d / f).read_text().split("\n", 3)[3]          # drop import / open / blank
        first += body
        (d / f).write_text("import ICLCert.KPilot.Gen.TF.Data\nopen ICLCert.K\n\n")
    (d / mods[0]).write_text(first)
    rehash(ws, "TF")
    r = lint(ws, "TF")
    assert r.returncode == 1 and "module budget" in r.stdout, r.stdout

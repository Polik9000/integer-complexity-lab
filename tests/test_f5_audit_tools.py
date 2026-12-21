"""Regression tests for the F5 Lean-audit tools (no Lean toolchain needed).

The tools live in research/structure-atlas/F5-lean-audit/scripts/:
  f5_scan.py        independent reader of lean4export 3.x files
  lean_tokens.py    comment-aware scan for trust-relevant Lean constructs
  mutate_export.py  tampered exports for checker regression tests
The end-to-end checks with Lean and the external checkers are in run-f5.sh.
"""
import importlib.util
import json
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parents[1] / "research" / "structure-atlas" / "F5-lean-audit" / "scripts"


def load(name):
    spec = importlib.util.spec_from_file_location("f5_" + name, TOOLS / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


scan = load("f5_scan")
tokens = load("lean_tokens")
mutate = load("mutate_export")


def export(tmp_path, records, name="e.ndjson"):
    meta = {"meta": {"exporter": {"name": "lean4export", "version": "3.1.0"}}}
    p = tmp_path / name
    p.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in [meta] + records) + "\n", encoding="utf-8")
    return str(p)


def tiny(binder="x", body_bvar=0, extra_axiom=True):
    """P : Prop := ∀ x : Prop, x ;  axiom ax : P ;  theorem T : P := ax."""
    recs = [
        {"in": 1, "str": {"pre": 0, "str": "P"}},
        {"in": 2, "str": {"pre": 0, "str": "T"}},
        {"in": 3, "str": {"pre": 0, "str": binder}},
        {"in": 4, "str": {"pre": 0, "str": "ax"}},
        {"ie": 0, "sort": 0},
        {"ie": 1, "bvar": body_bvar},
        {"ie": 2, "forallE": {"binderInfo": "default", "name": 3, "type": 0, "body": 1}},
        {"def": {"all": [1], "hints": "abbrev", "levelParams": [], "name": 1, "safety": "safe", "type": 0, "value": 2}},
        {"ie": 3, "const": {"name": 1, "us": []}},
    ]
    if extra_axiom:
        recs += [{"axiom": {"isUnsafe": False, "levelParams": [], "name": 4, "type": 3}},
                 {"ie": 4, "const": {"name": 4, "us": []}},
                 {"thm": {"all": [2], "levelParams": [], "name": 2, "type": 3, "value": 4}}]
    return recs


def test_scan_reports_axioms_and_statement(tmp_path, capsys):
    p = export(tmp_path, tiny())
    assert scan.main([p, "--root", "T", "--allow-axioms", "ax", "--type-is", "T=P"]) == 0
    assert scan.main([p, "--root", "T", "--allow-axioms", "propext"]) == 1
    assert scan.main([p, "--root", "T", "--type-is", "T=Q"]) == 1
    out = capsys.readouterr().out
    assert "axioms in closure: ['ax']" in out and "FAIL axioms outside" in out


def test_scan_flags_unsafe_and_missing(tmp_path):
    recs = tiny()
    recs[7]["def"]["safety"] = "unsafe"
    assert scan.main([export(tmp_path, recs), "--root", "T", "--allow-axioms", "ax"]) == 1
    recs = [r for r in tiny() if "axiom" not in r]
    with pytest.raises(SystemExit):
        scan.main([export(tmp_path, recs, "m.ndjson"), "--root", "T"])


def test_fingerprint_is_alpha_invariant_and_sensitive(tmp_path):
    a = scan.Export(export(tmp_path, tiny("x"), "a.ndjson")).fingerprint("P")
    b = scan.Export(export(tmp_path, tiny("y"), "b.ndjson")).fingerprint("P")
    c_recs = tiny("x")
    c_recs.insert(6, {"ie": 5, "sort": 0})
    c_recs[7]["forallE"]["body"] = 5  # ∀ x : Prop, Prop — a different statement
    c = scan.Export(export(tmp_path, c_recs, "c.ndjson")).fingerprint("P")
    assert a == b
    assert a != c


def test_scan_pin(tmp_path):
    p = export(tmp_path, tiny())
    fp = scan.Export(p).fingerprint("P")
    assert scan.main([p, "--root", "P", "--pin", "P=" + fp]) == 0
    assert scan.main([p, "--root", "P", "--pin", "P=" + "0" * 64]) == 1


def test_tokens_ignore_comments_and_strings(tmp_path):
    src = ('/- outer /- nested sorry -/ still comment axiom -/\n'
           '/-- doc: uses syntax and instance -/\n'
           'theorem t : True := trivial -- sorry here is a comment\n'
           'def s : String := "native_decide sorry"\n')
    f = tmp_path / "ok.lean"
    f.write_text(src, encoding="utf-8")
    assert tokens.main([str(f)]) == 0


@pytest.mark.parametrize("code,token", [
    ("theorem t : False := sorry", "sorry"),
    ("axiom cheat : False", "axiom"),
    ("theorem t : 1 = 1 := by native_decide", "native_decide"),
    ("theorem t : 1 = 1 := by decide +native", "+native"),
    ("instance : HPow Nat Nat Nat := ⟨fun a _ => a⟩", "instance"),
    ("set_option debug.skipKernelTC true", "set_option"),
    ("import Lean", "import Lean"),
    ("#eval 1", "#eval"),
    ("@[implemented_by foo] def g := 1", "implemented_by"),
    ("theorem t : True := Lean.ofReduceBool _ _ rfl", "Lean.ofReduceBool"),
])
def test_tokens_flag(tmp_path, capsys, code, token):
    f = tmp_path / "bad.lean"
    f.write_text("/- header -/\n" + code + "\n", encoding="utf-8")
    assert tokens.main([str(f)]) == 1
    assert (":2: " + token) in capsys.readouterr().out


def test_tokens_unterminated_comment(tmp_path):
    f = tmp_path / "u.lean"
    f.write_text("/- never closed\n theorem t : True := trivial\n", encoding="utf-8")
    assert tokens.main([str(f)]) == 1


def test_renumber_merges_duplicates_and_closes_gaps():
    lines = [
        {"in": 5, "str": {"pre": 0, "str": "A"}},
        {"in": 9, "str": {"pre": 0, "str": "A"}},          # duplicate name
        {"ie": 7, "sort": 0},
        {"ie": 8, "const": {"name": 9, "us": []}},
        {"ie": 3, "const": {"name": 5, "us": []}},          # duplicate after merge
        {"ie": 4, "app": {"fn": 8, "arg": 3}},
        {"thm": {"all": [5], "levelParams": [], "name": 9, "type": 7, "value": 4}},
    ]
    out = mutate.renumber(lines)
    assert [r["in"] for r in out if "in" in r] == [1]
    assert [r["ie"] for r in out if "ie" in r] == [0, 1, 2]
    app = next(r for r in out if "app" in r)
    assert app["app"] == {"fn": 1, "arg": 1}
    thm = out[-1]["thm"]
    assert thm["name"] == 1 and thm["all"] == [1] and thm["type"] == 0 and thm["value"] == 2

#!/usr/bin/env python3
"""EXP-0007 linter for Architecture D generated output.  Run from lean-cert/:

    python3 -I scripts/lint_kpilot.py NAME [--regen] [--statement FILE]

Exit 0 = all checks pass; exit 1 = a violation (each printed as `LINT FAIL: ...`).

What it checks (see research/EXP-0007-kpilot-hardening/generator-security.md):
  1. Provenance: data/kp/NAME/MANIFEST.json parses; the two output directories contain exactly the manifest's files
     plus MANIFEST.json and SHA256SUMS (no extra files, no symlinks, no subdirectories); every file's SHA-256 and size
     match; SHA256SUMS is exactly the expected listing.
  2. Data files: every line is `k a b` in canonical decimal; keys strictly increase within a leaf and across the
     leaves of a table; entry counts match the manifest.
  3. Grammar: every statement of every generated Lean file must match exactly one rule of a fixed grammar for its file
     kind and layout. Anything else (axiom, sorry, instance, notation, macro, set_option other than the one generated,
     attribute, open ... in, #eval, run_cmd, extra imports, other paths, non-ASCII look-alikes, ...) is rejected
     because no rule matches it. A deny-list scan runs in addition (defence in depth, reported separately).
  4. Structure (resource architecture): every kdata_tree leaf has its path, byte count and FNV-1a-64 equal to the
     real file; the routing tree of each table uses every leaf and every routing node exactly once, in key order, with
     correct pivots; every leaf has exactly one completion theorem; slice chains are complete, consecutive and of the
     manifest's slice size; Assembly imports every chunk module exactly once and has exactly one join per routing node
     whose arguments are exactly that node's children and their pieces.
  5. --regen: re-runs the generator with the manifest's arguments in a temporary directory and byte-compares every file.
  6. --statement FILE: the hand-written statement module has the expected shape and its N, B equal the manifest's.

This linter protects the *resource architecture and provenance*; soundness of any accepted theorem does not depend on
it (`kcert_sound` holds for every tree), and it does not replace the kernel replay or the pinned-target check.
"""
import hashlib, json, os, re, shutil, subprocess, sys, tempfile

FAILS = []


def fail(msg):
    FAILS.append(msg)


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def fnv1a64(b):
    h = 14695981039346656037
    for c in b:
        h = ((h ^ c) * 1099511628211) & 0xFFFFFFFFFFFFFFFF
    return h


DENY = re.compile(r"\b(axiom|sorry|admit|native_decide|implemented_by|extern|unsafe|partial|opaque|instance|notation|"
                  r"infix|infixl|infixr|prefix|postfix|macro|macro_rules|elab|elab_rules|syntax|run_cmd|run_tac|run_elab|"
                  r"attribute|initialize|builtin_initialize|local|scoped|export|private|protected|mutual|"
                  r"deriving|in)\b|#eval|#reduce|#exit|@\[|debug\.|Lean\.|\bset_option\b(?! maxRecDepth 100000$| maxHeartbeats 400$)",
                  re.M)


def statements(text):
    """Split into statements: a line that starts with two spaces continues the previous one."""
    out = []
    for ln in text.split("\n"):
        if ln.startswith("  ") and out:
            out[-1] += "\n" + ln
        else:
            out.append(ln)
    if out and out[-1] == "":
        out.pop()
    else:
        fail("file does not end with a newline")
    return out


class Lint:
    def __init__(self, name):
        self.name = name
        self.ns = "ICLCert.KPilot.%s" % name
        self.ddir = "data/kp/%s" % name
        self.ldir = "ICLCert/KPilot/Gen/%s" % name
        e = re.escape
        self.NS = e(self.ns)
        self.LEAF = r"%s\.[GP]c\d{4}" % self.NS
        self.NODE = r"%s\.[GP](?:c\d{4}|T[01]*)" % self.NS

    # ---------------------------------------------------------------- provenance
    def load_manifest(self):
        p = "%s/MANIFEST.json" % self.ddir
        try:
            self.mraw = open(p, "rb").read()
            m = json.loads(self.mraw)
        except (OSError, ValueError) as ex:
            fail("cannot read %s: %s" % (p, ex)); return False
        if m.get("schema") != "icl-kpilot-manifest/1" or m.get("dataset") != self.name:
            fail("manifest schema or dataset mismatch"); return False
        self.m = m
        self.layout = m["layout"]["layout"]
        self.checker = m["layout"]["checker"]
        if self.layout not in ("count", "cost") or self.checker not in ("base", "fast"):
            fail("unknown layout/checker in manifest"); return False
        self.files = {f["path"]: f for f in m["files"]}
        return True

    def check_files(self):
        expect = set(self.files) | {"%s/MANIFEST.json" % self.ddir, "%s/SHA256SUMS" % self.ddir}
        for f in self.files:
            if not (f.startswith(self.ddir + "/") or f.startswith(self.ldir + "/")) or "/." in f or ".." in f:
                fail("manifest lists a path outside the output directories: %s" % f)
        seen = set()
        for d in (self.ddir, self.ldir):
            if not os.path.isdir(d) or os.path.islink(d):
                fail("missing or symlinked directory %s" % d); continue
            for fn in os.listdir(d):
                full = "%s/%s" % (d, fn)
                if os.path.islink(full) or not os.path.isfile(full):
                    fail("not a regular file: %s" % full)
                seen.add(full)
        for x in sorted(seen - expect):
            fail("unexpected file not in manifest: %s" % x)
        for x in sorted(expect - seen):
            fail("file listed in manifest is missing: %s" % x)
        self.bytes = {}
        for p, f in sorted(self.files.items()):
            if p not in seen:
                continue
            b = open(p, "rb").read()
            self.bytes[p] = b
            if sha256(b) != f["sha256"] or len(b) != f["bytes"]:
                fail("sha256/size mismatch: %s" % p)
        want = dict((p, f["sha256"]) for p, f in self.files.items())
        want["%s/MANIFEST.json" % self.ddir] = sha256(self.mraw)
        sums = "".join("%s  %s\n" % (h, p) for p, h in sorted(want.items()))
        try:
            got = open("%s/SHA256SUMS" % self.ddir).read()
        except OSError:
            got = None
        if got != sums:
            fail("SHA256SUMS is not exactly the manifest listing")

    # ---------------------------------------------------------------- data files
    def read_table(self, path):
        b = self.bytes.get(path)
        if b is None:
            fail("data file not available: %s" % path); return []
        try:
            txt = b.decode("ascii")
        except UnicodeDecodeError:
            fail("non-ASCII data file %s" % path); return []
        keys = []
        if not txt.endswith("\n") or not txt:
            fail("data file %s empty or not newline-terminated" % path); return []
        for ln in txt[:-1].split("\n"):
            if not re.fullmatch(r"(0|[1-9]\d*) (0|[1-9]\d*) (0|[1-9]\d*)", ln):
                fail("bad data line in %s: %r" % (path, ln[:80])); return keys
            keys.append(int(ln.split(" ", 1)[0]))
        for a, b2 in zip(keys, keys[1:]):
            if not a < b2:
                fail("keys not strictly increasing in %s" % path); break
        return keys

    # ---------------------------------------------------------------- grammar + model
    def F(self, tab):
        if tab == "P":
            return "(primeChk %s.P)" % self.ns
        return "(%s %s.G %s.P)" % ("claimChk" if self.checker == "base" else "claimChkF", self.ns, self.ns)

    def lint_data(self, text):
        NS, LEAF, NODE, nm = self.NS, self.LEAF, self.NODE, re.escape(self.name)
        st = statements(text)
        imports = ["import ICLCert.KPilot.Load"] + (["import ICLCert.KPilot.Fast"] if self.layout == "cost" else [])
        base = os.path.basename(self.m["input"]["path"])
        head = imports + ["", "/-! GENERATED by scripts/gen_kpilot.py from %s. -/" % base, "open ICLCert.K", ""]
        if st[:len(head)] != head:
            fail("Data.lean: header lines differ from the expected imports/comment/open")
        self.kdata, self.defs, self.roots = {}, {}, {}
        for s in st[len(head):]:
            if s == "":
                continue
            m = re.fullmatch(r'kdata_tree (%s) "(data/kp/%s/([GP])_(\d{4})\.txt)" (\d+) (\d+)' % (LEAF, nm), s)
            if m:
                c, path, tab, idx, n, h = m.groups()
                if c != "%s.%sc%s" % (self.ns, tab, idx):
                    fail("kdata_tree constant/path index mismatch: %s" % s)
                if c in self.kdata:
                    fail("kdata_tree constant defined twice: %s" % c)
                self.kdata[c] = (tab, int(idx), path, int(n), int(h)); continue
            m = re.fullmatch(r"noncomputable def (%s\.([GP])T[01]*) : KTree := \.split (0|[1-9]\d*) (%s) (%s)"
                             % (NS, NODE, NODE), s)
            if m:
                c, tab, piv, l, r = m.groups()
                if c in self.defs:
                    fail("routing node defined twice: %s" % c)
                self.defs[c] = (tab, int(piv), l, r); continue
            m = re.fullmatch(r"noncomputable def %s\.([GP]) : KTree := (%s)" % (NS, NODE), s)
            if m:
                if m.group(1) in self.roots:
                    fail("root defined twice")
                self.roots[m.group(1)] = m.group(2); continue
            fail("Data.lean: statement matches no rule: %r" % s[:120])

    def parse_chain(self, s, leaf):
        m = re.fullmatch(r"(%s)_s(\d+)" % re.escape(leaf), s)
        if m:
            return None, [int(m.group(2))]
        m = re.fullmatch(r"\(all_of_take_drop _ (\d+) _ %s_s(\d+) (.*)\)" % re.escape(leaf), s, re.S)
        if not m:
            raise ValueError("bad slice chain")
        n, i, rest = int(m.group(1)), int(m.group(2)), m.group(3)
        n2, ids = self.parse_chain(rest, leaf)
        if n2 is not None and n2 != n:
            raise ValueError("slice sizes differ inside one chain")
        return n, [i] + ids

    def lint_module(self, path, text):
        nm, LEAF = re.escape(self.name), self.LEAF
        st = statements(text)
        lam_cache = {}
        sliced = False
        k = 0
        if self.layout == "count":
            if st[:1] != ["import ICLCert.KPilot.Gen.%s.Data" % self.name]:
                fail("%s: first import must be the Data module" % path)
            sliced = len(st) > 1 and st[1] == "import ICLCert.KPilot.Sound"
            head = (["import ICLCert.KPilot.Gen.%s.Data" % self.name] + (["import ICLCert.KPilot.Sound"] if sliced else [])
                    + ["open ICLCert.K", ""] + (["set_option maxRecDepth 100000", ""] if sliced else []))
        else:
            head = ["import ICLCert.KPilot.Gen.%s.Data" % self.name, "open ICLCert.K", ""]
        if st[:len(head)] != head:
            fail("%s: header lines differ from the expected imports/open/options" % path)
        used_slices = False
        for s in st[len(head):]:
            if self.layout == "cost":
                m = re.fullmatch(r"theorem (%s)_ok : Checked (\(.*?\)) (%s) := ⟨by decide \+kernel⟩" % (LEAF, LEAF), s)
                if m and m.group(1) == m.group(3):
                    self.add_piece(m.group(1), m.group(2), path); continue
                fail("%s: statement matches no rule: %r" % (path, s[:120])); continue
            m = re.fullmatch(r"theorem (%s)_all : (%s)\.allB (\(.*?\)) = true := by decide \+kernel" % (LEAF, LEAF), s)
            if m and m.group(1) == m.group(2):
                self.add_piece(m.group(1), m.group(3), path); continue
            m = re.fullmatch(r"theorem (%s)_s(\d+) : (.*)\.all \(fun e => (\(.*?\)) e\.1 e\.2\.1 e\.2\.2\) = true := by decide \+kernel"
                             % LEAF, s)
            if m:
                leaf, i, expr, f = m.group(1), int(m.group(2)), m.group(3), m.group(4)
                mt = re.fullmatch(r"\((.*)\.take (\d+)\)", expr)
                take = None
                if mt:
                    expr, take = mt.group(1), int(mt.group(2))
                md = re.fullmatch(r"(\(*)\(KTree\.toL (%s) \[\]\)((?:\.drop \d+\))*)" % LEAF, expr)
                drops = re.findall(r"\.drop (\d+)\)", md.group(3)) if md else None
                if not md or md.group(2) != leaf or len(md.group(1)) != len(drops):
                    fail("%s: malformed slice expression: %r" % (path, s[:120])); continue
                self.slices.setdefault(leaf, {})
                if i in self.slices[leaf]:
                    fail("slice %s_s%d defined twice" % (leaf, i))
                self.slices[leaf][i] = (take, [int(d) for d in drops], f, path)
                used_slices = True; continue
            m = re.fullmatch(r"theorem (%s)_all : (%s)\.allB (\(.*?\)) = true :=\n  (.*)" % (LEAF, LEAF), s, re.S)
            if m and m.group(1) == m.group(2):
                try:
                    n, ids = self.parse_chain(m.group(4), m.group(1))
                except ValueError as ex:
                    fail("%s: %s: %r" % (path, ex, s[:120])); continue
                self.chains[m.group(1)] = (n, ids)
                self.add_piece(m.group(1), m.group(3), path); continue
            fail("%s: statement matches no rule: %r" % (path, s[:120]))
        if self.layout == "count" and sliced != used_slices:
            fail("%s: imports Sound / sets maxRecDepth iff it has slices (sliced=%s, slices=%s)" % (path, sliced, used_slices))

    def add_piece(self, leaf, f, path):
        if leaf in self.pieces:
            fail("leaf %s has more than one completion theorem (%s, %s)" % (leaf, self.pieces[leaf][1], path))
        self.pieces[leaf] = (f, path)

    def lint_assembly(self, text, nmods):
        NS, NODE = self.NS, self.NODE
        st = statements(text)
        sound = "import ICLCert.KPilot.Sound" if self.layout == "count" else "import ICLCert.KPilot.FastSound"
        head = [sound] + ["import ICLCert.KPilot.Gen.%s.M_%04d" % (self.name, i) for i in range(nmods)] + ["", "open ICLCert.K", ""]
        if self.layout == "cost":
            head += ["-- EXP-0007: joins must be cheap; a heartbeat cap (honoured by the kernel) turns hidden re-evaluation into an error",
                     "set_option maxHeartbeats 400", ""]
        if st[:len(head)] != head:
            fail("Assembly.lean: imports must be exactly the soundness module and M_0000..M_%04d once each" % (nmods - 1))
        self.joins, self.rootthm = {}, {}
        suf = "_all" if self.layout == "count" else "_ok"
        for s in st[len(head):]:
            if self.layout == "count":
                m = re.fullmatch(r"theorem (%s\.[GP]T[01]*)_all : (%s\.[GP]T[01]*)\.allB (\(.*?\)) = true :=\n  KTree\.allB_split "
                                 r"\(p := (0|[1-9]\d*)\) \(l := (%s)\) \(r := (%s)\) (%s)_all (%s)_all" % (NS, NS, NODE, NODE, NODE, NODE), s)
                ok = m and m.group(1) == m.group(2)
                g = m.groups() if m else None
                if ok:
                    c, _, f, piv, l, r, pl, pr = g
            else:
                m = re.fullmatch(r"theorem (%s\.[GP]T[01]*)_ok : Checked (\(.*?\)) (%s\.[GP]T[01]*) :=\n  Checked\.split "
                                 r"\(p := (0|[1-9]\d*)\) \(l := (%s)\) \(r := (%s)\) (%s)_ok (%s)_ok" % (NS, NS, NODE, NODE, NODE, NODE), s)
                ok = m and m.group(1) == m.group(3)
                if ok:
                    c, f, _, piv, l, r, pl, pr = m.groups()
            if ok:
                if c in self.joins:
                    fail("join for %s appears twice" % c)
                self.joins[c] = (f, int(piv), l, r, pl, pr); continue
            if self.layout == "count":
                m = re.fullmatch(r"theorem %s\.([GP])_all : %s\.([GP])\.allB (\(.*?\)) = true := (%s)_all" % (NS, NS, NODE), s)
                ok = m and m.group(1) == m.group(2)
                if ok:
                    tab, f, x = m.group(1), m.group(3), m.group(4)
            else:
                m = re.fullmatch(r"theorem %s\.([GP])_ok : Checked (\(.*?\)) %s\.([GP]) := (%s)_ok" % (NS, NS, NODE), s)
                ok = m and m.group(1) == m.group(3)
                if ok:
                    tab, f, x = m.group(1), m.group(2), m.group(4)
            if ok:
                if tab in self.rootthm:
                    fail("root theorem for %s twice" % tab)
                self.rootthm[tab] = (f, x); continue
            fail("Assembly.lean: statement matches no rule: %r" % s[:120])
        del suf

    # ---------------------------------------------------------------- structure
    def check_budgets(self, leaves_by_mod):
        """Cost layout (round-2 R2-L1): every leaf with more than one entry stays within leaf_ms, and every module with
        more than one piece within module_ms, by the generator's cost estimate recomputed from the data files."""
        from importlib import util
        spec = util.spec_from_file_location("gen_kpilot", os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_kpilot.py"))
        g = util.module_from_spec(spec); spec.loader.exec_module(g)
        lay = self.m["layout"]
        lcost = {}
        for c, (tab, idx, path, n, h) in self.kdata.items():
            txt = self.bytes.get(path, b"").decode("ascii", "replace")
            rows = [tuple(map(int, ln.split())) for ln in txt.split("\n") if ln]
            try:
                lcost[c] = (sum(g.claim_cost(k, a, b) for k, a, b in rows) if tab == "G" else g.COST_PRIME * len(rows))
            except g.Reject as ex:
                fail("leaf %s: %s" % (c, ex)); lcost[c] = 0
            if len(rows) > 1 and lcost[c] > lay["leaf_ms"] + 1e-6:
                fail("leaf %s: estimated %.0f ms > leaf budget %.0f ms with %d entries" % (c, lcost[c], lay["leaf_ms"], len(rows)))
        for mod, cs in leaves_by_mod.items():
            tot = sum(lcost.get(c, 0) for c in cs)
            if len(cs) > 1 and tot > lay["module_ms"] + 1e-6:
                fail("%s: estimated %.0f ms > module budget %.0f ms" % (mod, tot, lay["module_ms"]))

    def check_structure(self):
        leaves = {"G": [], "P": []}
        for c, (tab, idx, path, n, h) in self.kdata.items():
            leaves[tab].append((idx, c, path, n, h))
        firstkey, count = {}, {"G": 0, "P": 0}
        for tab in ("G", "P"):
            leaves[tab].sort()
            if [i for i, *_ in leaves[tab]] != list(range(len(leaves[tab]))):
                fail("%s leaves are not numbered 0..n-1" % tab)
            prev = None
            for idx, c, path, n, h in leaves[tab]:
                b = self.bytes.get(path)
                if b is None:
                    fail("kdata_tree path not in manifest: %s" % path); continue
                if len(b) != n or fnv1a64(b) != h:
                    fail("stale-data guard values wrong for %s" % path)
                keys = self.read_table(path)
                if not keys:
                    fail("empty leaf %s" % path); continue
                if prev is not None and not prev < keys[0]:
                    fail("keys not increasing across leaves at %s" % path)
                prev = keys[-1]
                firstkey[c] = keys[0]
                count[tab] += len(keys)
                self.leafcount[c] = len(keys)
        t = self.m["tables"]
        if count["G"] != t["claims"] or count["P"] != t["primes"]:
            fail("entry counts %s differ from manifest tables %s/%s" % (count, t["claims"], t["primes"]))
        if len(leaves["G"]) != t["G_leaves"] or len(leaves["P"]) != t["P_leaves"]:
            fail("leaf counts differ from manifest")
        # routing trees
        used = {}
        for tab in ("G", "P"):
            root = self.roots.get(tab)
            if root is None:
                fail("no root definition for %s" % tab); continue
            order = []

            def walk(x, depth):
                if depth > 64:
                    raise ValueError("routing tree too deep / cyclic")
                used[x] = used.get(x, 0) + 1
                if x in self.defs:
                    t2, piv, l, r = self.defs[x]
                    if t2 != tab:
                        fail("routing node %s in the wrong table" % x)
                    lo = len(order)
                    walk(l, depth + 1)
                    mid = len(order)
                    walk(r, depth + 1)
                    if mid == lo or mid == len(order):
                        fail("routing node %s has an empty side" % x)
                    elif firstkey.get(order[mid]) != piv:
                        fail("pivot of %s is not the first key of its right subtree" % x)
                elif x in self.kdata:
                    order.append(x)
                else:
                    fail("routing tree references an undefined constant %s" % x)
            try:
                walk(root, 0)
            except ValueError as ex:
                fail(str(ex))
            if order != [c for _, c, *_ in leaves[tab]]:
                fail("%s routing tree does not visit every leaf exactly once in key order" % tab)
        for x, n in used.items():
            if n != 1:
                fail("constant %s used %d times in the routing trees" % (x, n))
        for x in self.defs:
            if x not in used:
                fail("unused routing node %s" % x)
        # pieces
        for tab in ("G", "P"):
            for _, c, *_ in leaves[tab]:
                if c not in self.pieces:
                    fail("leaf %s has no completion theorem" % c); continue
                if self.pieces[c][0] != self.F(tab):
                    fail("leaf %s checked with the wrong function %s" % (c, self.pieces[c][0]))
        for c in self.pieces:
            if c not in self.kdata:
                fail("completion theorem for an unknown leaf %s" % c)
        # slices
        lay = self.m["layout"]
        for c, (tab, idx, *_r) in sorted(self.kdata.items()):
            want_sliced = self.layout == "count" and tab == "G" and lay["slice"] > 0 and idx >= lay["slice_from"]
            has = c in self.chains
            if want_sliced != has or (c in self.slices) != has:
                fail("leaf %s: sliced=%s but the manifest layout says %s" % (c, has, want_sliced)); continue
            if not has:
                continue
            n, ids = self.chains[c]
            sl = self.slices[c]
            k = -(-self.leafcount[c] // lay["slice"])
            if ids != list(range(k)) or sorted(sl) != list(range(k)):
                fail("slice chain of %s is not s0..s%d exactly once in order" % (c, k - 1)); continue
            if k > 1 and n != lay["slice"]:
                fail("slice size of %s chain differs from the manifest" % c)
            for i, (take, drops, f, _p) in sl.items():
                if f != self.F("G") or drops != [lay["slice"]] * i or take != (lay["slice"] if i < k - 1 else None):
                    fail("slice %s_s%d has the wrong drop/take shape" % (c, i))
        if self.layout == "cost":
            bymod = {}
            for c, (f, path) in self.pieces.items():
                bymod.setdefault(path, []).append(c)
            self.check_budgets(bymod)
        # assembly joins
        for x, (tab, piv, l, r) in self.defs.items():
            j = self.joins.get(x)
            if j is None:
                fail("no join for routing node %s" % x); continue
            f, p2, l2, r2, pl, pr = j
            if (f, p2, l2, r2, pl, pr) != (self.F(tab), piv, l, r, l, r):
                fail("join for %s does not match the routing node (pivot/children/pieces/function)" % x)
        for x in self.joins:
            if x not in self.defs:
                fail("join for an unknown routing node %s" % x)
        for tab in ("G", "P"):
            rt = self.rootthm.get(tab)
            if rt is None or rt != (self.F(tab), self.roots.get(tab)):
                fail("root theorem for %s missing or not about the root" % tab)

    # ---------------------------------------------------------------- statement
    def check_statement(self, path):
        try:
            txt = open(path).read()
        except OSError as ex:
            fail("cannot read statement %s: %s" % (path, ex)); return
        st = statements(txt)
        N, B = int(self.m["statement"]["N"]), self.m["statement"]["B"]
        suf, thm = ("_all", "kcert_sound") if self.layout == "count" else ("_ok", "kcertF_sound")
        if self.checker == "fast" and self.layout == "count":
            fail("unsupported combination")
        m = None
        if (len(st) == 5 and st[0] == "import ICLCert.KPilot.Gen.%s.Assembly" % self.name
                and re.fullmatch(r"/-! [^\n]*? -/", st[1]) and "-/" not in st[1][3:-2] and "/-" not in st[1][3:]
                and st[2] == "open ICLCert.K IntegerComplexity"):
            m = re.fullmatch(r"theorem ([a-z0-9_]+) : LowerBound \(2 \^ (\d+) - 1\) (\d+) :=\n  %s %s\.P%s %s\.G%s \(by decide \+kernel\)"
                             % (thm, self.NS, suf, self.NS, suf), st[3])
        if not m or st[4] != "#print axioms %s" % m.group(1):
            fail("statement module %s does not have the expected shape" % path); return
        if 2 ** int(m.group(2)) - 1 != N or int(m.group(3)) != B:
            fail("statement %s proves (2^%s-1, %s) but the manifest says (%d, %d)" % (path, m.group(2), m.group(3), N, B))

    # ---------------------------------------------------------------- driver
    def run(self, regen, statement):
        self.pieces, self.slices, self.chains, self.leafcount = {}, {}, {}, {}
        if not self.load_manifest():
            return
        self.check_files()
        lean = sorted(p for p in self.files if p.endswith(".lean"))
        mods = sorted(p for p in lean if re.fullmatch(r"%s/M_\d{4}\.lean" % re.escape(self.ldir), p))
        if set(lean) != set(mods) | {"%s/Data.lean" % self.ldir, "%s/Assembly.lean" % self.ldir}:
            fail("unexpected Lean files in the manifest")
        if [p for p in mods] != ["%s/M_%04d.lean" % (self.ldir, i) for i in range(len(mods))]:
            fail("chunk modules are not numbered M_0000..")
        if len(mods) != self.m["tables"]["modules"]:
            fail("module count differs from the manifest")
        txt = {}
        for p in lean:
            b = self.bytes.get(p)
            if b is None:
                continue
            try:
                t = b.decode("utf-8")
            except UnicodeDecodeError:
                fail("%s is not UTF-8" % p); continue
            if any(ord(ch) > 127 and ch not in "⟨⟩" for ch in t) or (self.layout == "count" and any(ord(ch) > 127 for ch in t)):
                fail("%s contains unexpected non-ASCII characters" % p)
            for mm in DENY.finditer(t):
                fail("deny-list token %r in %s" % (mm.group(0), p))
            txt[p] = t
        if "%s/Data.lean" % self.ldir in txt:
            self.lint_data(txt["%s/Data.lean" % self.ldir])
        for p in mods:
            if p in txt:
                self.lint_module(p, txt[p])
        if "%s/Assembly.lean" % self.ldir in txt:
            self.lint_assembly(txt["%s/Assembly.lean" % self.ldir], len(mods))
        if hasattr(self, "joins") and hasattr(self, "defs"):
            self.check_structure()
        if statement:
            self.check_statement(statement)
        if regen:
            self.regen()

    def regen(self):
        here = os.getcwd()
        cert = self.m["input"]["path"]
        if (not isinstance(cert, str) or not re.fullmatch(r"data/certs/[A-Za-z0-9_][A-Za-z0-9_.-]*\.jsonl(\.gz)?", cert)
                or os.path.normpath(cert) != cert or not isinstance(self.m.get("arguments"), list)
                or not all(isinstance(x, str) for x in self.m["arguments"])):
            fail("manifest input path / arguments are not in the allowed form; refusing to regenerate"); return
        with tempfile.TemporaryDirectory() as tmp:
            for f in ("lean-toolchain", "lake-manifest.json", cert):
                os.makedirs(os.path.dirname(os.path.join(tmp, f)) or tmp, exist_ok=True)
                shutil.copyfile(os.path.join(here, f), os.path.join(tmp, f))
            if sha256(open(os.path.join(tmp, cert), "rb").read()) != self.m["input"]["sha256"]:
                fail("input certificate %s differs from the manifest's sha256" % cert); return
            r = subprocess.run([sys.executable, "-I", os.path.join(here, "scripts/gen_kpilot.py")] + self.m["arguments"],
                               cwd=tmp, capture_output=True, text=True)
            if r.returncode != 0:
                fail("regeneration failed: %s" % r.stderr.strip()); return
            for p in sorted(set(self.files) | {"%s/MANIFEST.json" % self.ddir, "%s/SHA256SUMS" % self.ddir}):
                a = os.path.join(tmp, p)
                if not os.path.isfile(a) or open(a, "rb").read() != open(p, "rb").read():
                    fail("regenerated %s differs from the committed file" % p)


def main(argv):
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("name")
    ap.add_argument("--regen", action="store_true")
    ap.add_argument("--statement")
    a = ap.parse_args(argv)
    del FAILS[:]
    try:
        Lint(a.name).run(a.regen, a.statement)
    except (KeyError, TypeError, ValueError, AttributeError, IndexError) as ex:   # malformed manifest/input: a finding
        fail("malformed input (%s: %s)" % (type(ex).__name__, ex))
    for f in FAILS:
        print("LINT FAIL: %s" % f)
    print("lint %s: %s (%d findings)" % (a.name, "OK" if not FAILS else "FAILED", len(FAILS)))
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

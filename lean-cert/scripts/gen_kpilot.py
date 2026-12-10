#!/usr/bin/env python3
"""Architecture D generator (EXP-0006, hardened in EXP-0007): certificate (.jsonl[.gz]) -> order-free table
data files + generated Lean modules + provenance manifest.

NOT in the trust base. `ICLCert.K.kcert_sound` (and `kcertF_sound`) hold for every pair of trees, and the final
statement (target N, bound B) is hand-written in a separate Lean file. A bug here can only make a kernel check fail,
or (layout bugs) move kernel work into the wrong declaration; `scripts/lint_kpilot.py` checks the output.

Usage (run from lean-cert/):
  legacy layout (EXP-0006 pilots; byte-identical Lean output to the committed K20/K30/K40):
    gen_kpilot.py CERT NAME GCHUNKS PCHUNKS CHUNKS_PER_MODULE [SLICE SLICEFROM]
  cost layout (EXP-0007): leaves cut by estimated kernel cost, no slices, `Checked` pieces:
    gen_kpilot.py --layout cost [--checker base|fast] [--leaf-ms MS] [--module-ms MS] CERT NAME

  SLICE > 0 (legacy): every claim chunk with index >= SLICEFROM is proved in slices of SLICE entries
  (lemma ICLCert.K.all_of_take_drop, chained).
Writes data/kp/NAME/{G,P}_XXXX.txt, data/kp/NAME/MANIFEST.json, data/kp/NAME/SHA256SUMS and
ICLCert/KPilot/Gen/NAME/{Data,Assembly,M_XXXX}.lean. Check: `sha256sum -c data/kp/NAME/SHA256SUMS`.

Input validation (EXP-0007; rules derived from algorithms/certificate_emit.py, the spec
research/2026-11-25-certificate-architecture.md §4 and check_lower_strict.py): see `validate()`. On any violation
the generator writes nothing and exits with status 2.

Tables: G = one entry per m with the LARGEST j (see `generator-security.md` for why this is sound and complete);
        with --checker fast, j is raised to jcube(m) = max{j : 3^j < m^3} when smaller (a claim the cube rule proves).
        P = every Pratt record plus every prime < 2^16 used as a factor or as a Pratt q (trial division).
Packing: a list of numbers is stored as one Nat in little-endian base 2^64 digits (at most 64 digits: `unpack 64`).
"""
import argparse, gzip, hashlib, json, math, os, re, sys, zlib

GENERATOR_VERSION = "2.0.0"
W = 1 << 64
SMALL = 1 << 16
MAX_DIGITS = 64                      # Core.lean: `unpack 64`
TRIVIAL_TABLE_SHA = hashlib.sha256(bytes([0, 1])).hexdigest()
TABLE_FORMAT = "uint8, index v = ||v||, v=0 unused"
CERT_RE = re.compile(r"data/certs/[A-Za-z0-9_][A-Za-z0-9_.-]*\.jsonl(\.gz)?")
NAME_RE = re.compile(r"[A-Z][A-Za-z0-9]{0,15}\Z")
# cost model (EXP-0006 performance-model §7, fitted on K40 + k61 sample bands): ms of kernel time
COST_CLAIM, COST_SPLIT, COST_PRIME = 6.6, 3.4, 9.3
MAX_SUM_SPLITS = 100000              # far above any genuine claim (k = 61: 2.5 M sum splits over 1.66 M claims)
JOIN_HEARTBEATS = 400               # cost layout: cap for every join declaration in Assembly.lean


class Reject(Exception):
    pass


def fnv1a64(b):
    h = 14695981039346656037
    for c in b:
        h = ((h ^ c) * 1099511628211) & 0xFFFFFFFFFFFFFFFF
    return h


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def pack(xs):
    if len(xs) > MAX_DIGITS:
        raise Reject("list of %d numbers exceeds %d packed digits" % (len(xs), MAX_DIGITS))
    n = 0
    for x in reversed(xs):
        if not (0 <= x < W):
            raise Reject("number %d does not fit in a 64-bit digit" % x)
        n = n * W + x
    return n


def is_int(x):
    return type(x) is int          # bool is a subclass of int in Python and is rejected here


def trial_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def jcube(m):
    """Largest j with 3^j < m^3 (m >= 2)."""
    c, j = m ** 3, 0
    while 3 ** (j + 1) < c:
        j += 1
    return j


def _no_float(s):
    raise Reject("non-integer JSON number %r" % s)


def _pairs_hook(kv):
    keys = [k for k, _ in kv]
    if len(set(keys)) != len(keys):
        raise Reject("duplicate JSON key")
    return dict(kv)


def read_lines(path):
    raw = open(path, "rb").read()
    try:
        body = gzip.decompress(raw) if path.endswith(".gz") else raw
    except (EOFError, OSError, zlib.error) as e:
        raise Reject("cannot decompress input (truncated or corrupt gzip): %s" % e)
    try:
        txt = body.decode("utf-8", errors="strict")
    except UnicodeDecodeError as e:
        raise Reject("input is not UTF-8: %s" % e)
    if not txt.endswith("\n"):
        raise Reject("input does not end with a newline (truncated?)")
    lines = txt[:-1].split("\n")
    return raw, body, lines


def expect_keys(r, keys, what):
    if set(r) != set(keys):
        raise Reject("%s record has fields %s, expected exactly %s" % (what, sorted(r), sorted(keys)))


def validate(path):
    """Strictly parse and check a table-free lower-bound certificate. Returns (header, claims, primes, stats, raw, body).

    Rules (each derived from the producer certificate_emit.py / the spec §4 / check_lower_strict.py):
      * UTF-8 text, one JSON object per line, newline-terminated, no blank lines, no CR, no duplicate keys,
        no floats / NaN / Infinity, integers are JSON integers (not bool, not strings) except header.target.
      * line 1 is the header: exactly {type, version, target, claim_gt, table, generator}; version 1;
        target a canonical decimal string >= 2; claim_gt int >= 0; table = {T: 1, sha256 of the trivial table
        [0, 1], format}; generator = {code: str, commit: str}. Only table-free certificates (T = 1) are accepted:
        the Lean tables contain no base table.
      * prime record: exactly {type, p, a, q}; 2^16 <= p; 2 <= a < p; q a non-empty strictly increasing list of
        primes known earlier (p' < 2^16 prime by trial division, or an earlier prime record) that fully factor p-1;
        Lucas: a^(p-1) = 1 and a^((p-1)/q) != 1 mod p. At most 64 q's, each < 2^64.
        A repeated p with identical (a, q) is counted and ignored; a conflicting repeat is rejected.
      * claim record: exactly {type, m, j, f}; m >= 2; j >= 0; f a non-empty list of [p, e] pairs with p strictly
        increasing, e >= 1, p known prime earlier, prod p^e = m; at most 32 pairs, all numbers < 2^64.
        A repeated m must have the identical f; the largest j is kept.
      * the last line is the end record exactly {type, records} with records = number of prime + claim records;
        the last claim is (target, claim_gt) (spec: "The last claim must be G(target, claim_gt)").
      * any other type, a second header, or anything after end is rejected.
    """
    raw, body, lines = read_lines(path)
    claims, primes = {}, {}
    st = {"prime_records": 0, "claim_records": 0, "duplicate_prime_records": 0, "duplicate_claim_records": 0,
          "claims_superseded_by_larger_j": 0}
    header, last_claim, done = None, None, False
    for no, line in enumerate(lines, 1):
        try:
            if "\r" in line:
                raise Reject("CR character")
            if not line:
                raise Reject("blank line")
            if done:
                raise Reject("record after end")
            r = json.loads(line, parse_float=_no_float, parse_constant=_no_float, object_pairs_hook=_pairs_hook)
            if type(r) is not dict:
                raise Reject("record is not a JSON object")
            t = r.get("type")
            if no == 1:
                if t != "header":
                    raise Reject("first record is not a header")
                expect_keys(r, ("type", "version", "target", "claim_gt", "table", "generator"), "header")
                tg = r["target"]
                if not (r["version"] == 1 and is_int(r["version"])):
                    raise Reject("unsupported header version")
                if not (type(tg) is str and re.fullmatch(r"[1-9][0-9]*", tg) and int(tg) >= 2):
                    raise Reject("header target must be a canonical decimal string >= 2")
                if not (is_int(r["claim_gt"]) and r["claim_gt"] >= 0):
                    raise Reject("header claim_gt must be an integer >= 0")
                tb, gn = r["table"], r["generator"]
                if type(tb) is not dict:
                    raise Reject("header table must be an object")
                expect_keys(tb, ("T", "sha256", "format"), "header.table")
                if not (is_int(tb["T"]) and tb["T"] == 1 and tb["sha256"] == TRIVIAL_TABLE_SHA
                        and tb["format"] == TABLE_FORMAT):
                    raise Reject("only table-free certificates (T = 1, trivial table) are supported")
                if type(gn) is not dict:
                    raise Reject("header generator must be an object")
                expect_keys(gn, ("code", "commit"), "header.generator")
                if not (type(gn["code"]) is str and type(gn["commit"]) is str):
                    raise Reject("header generator fields must be strings")
                header = r
                continue
            if t == "header":
                raise Reject("second header")
            if t == "prime":
                expect_keys(r, ("type", "p", "a", "q"), "prime")
                p, a, qs = r["p"], r["a"], r["q"]
                if not (is_int(p) and is_int(a) and type(qs) is list and all(is_int(q) for q in qs)):
                    raise Reject("prime record fields must be integers / a list of integers")
                if p < SMALL:
                    raise Reject("prime record for p < 2^16 (the producer never writes one)")
                if not (2 <= a < p):
                    raise Reject("Pratt witness out of range")
                if not qs or len(qs) > MAX_DIGITS:
                    raise Reject("q list empty or longer than %d" % MAX_DIGITS)
                rest, last = p - 1, 1
                for q in qs:
                    if q <= last:
                        raise Reject("q list not strictly increasing")
                    last = q
                    if not ((q < SMALL and trial_prime(q)) or q in primes):
                        raise Reject("q = %d is not a known prime" % q)
                    if rest % q:
                        raise Reject("q = %d does not divide p - 1" % q)
                    while rest % q == 0:
                        rest //= q
                if rest != 1:
                    raise Reject("p - 1 not completely factored by q")
                if pow(a, p - 1, p) != 1 or any(pow(a, (p - 1) // q, p) == 1 for q in qs):
                    raise Reject("Lucas condition fails")
                packed = pack(qs)
                if p in primes:
                    if primes[p] != (a, packed):
                        raise Reject("conflicting duplicate prime record for p = %d" % p)
                    st["duplicate_prime_records"] += 1
                primes[p] = (a, packed)
                st["prime_records"] += 1
            elif t == "claim":
                expect_keys(r, ("type", "m", "j", "f"), "claim")
                m, j, f = r["m"], r["j"], r["f"]
                if not (is_int(m) and is_int(j) and type(f) is list):
                    raise Reject("claim fields must be integers / a list")
                if m < 2 or j < 0:
                    raise Reject("claim needs m >= 2 and j >= 0")
                if m > int(header["target"]):
                    raise Reject("claim m exceeds the target (the producer only emits m <= target)")
                if j > 3 * m.bit_length() - 3:
                    # ||m|| <= 3 bitlen(m) - 2 for m >= 2 (binary Horner expansion: (1+1)*x and (1+1)*x+1 per bit), so a
                    # claim ||m|| > j with j >= 3 bitlen(m) - 2 is false. Also bounds 3^j (round-1 F-5).
                    raise Reject("claim j = %d is impossible for m = %d (||m|| <= 3 bitlen(m) - 2)" % (j, m))
                if not f or 2 * len(f) > MAX_DIGITS:
                    raise Reject("factorization empty or longer than %d pairs" % (MAX_DIGITS // 2))
                prod, last, flat = 1, 1, []
                for pe in f:
                    if not (type(pe) is list and len(pe) == 2 and is_int(pe[0]) and is_int(pe[1])):
                        raise Reject("factor entry must be [int, int]")
                    q, e = pe
                    if q <= last or e < 1 or e > m.bit_length():
                        raise Reject("factorization not strictly increasing, or exponent < 1 or > bitlen(m)")
                    last = q
                    if not ((q < SMALL and trial_prime(q)) or q in primes):
                        raise Reject("factor %d is not a known prime" % q)
                    prod *= q ** e
                    flat += [q, e]
                if prod != m:
                    raise Reject("factorization product != m")
                packed = pack(flat)
                if m in claims:
                    st["duplicate_claim_records"] += 1
                    if claims[m][1] != packed:
                        raise Reject("conflicting factorizations for m = %d" % m)
                    if claims[m][0] < j:
                        st["claims_superseded_by_larger_j"] += 1
                        claims[m] = (j, packed)
                else:
                    claims[m] = (j, packed)
                st["claim_records"] += 1
                last_claim = (m, j)
            elif t == "end":
                expect_keys(r, ("type", "records"), "end")
                n = st["prime_records"] + st["claim_records"]
                if not (is_int(r["records"]) and r["records"] == n):
                    raise Reject("end.records = %r but %d prime + claim records were read" % (r["records"], n))
                if last_claim != (int(header["target"]), header["claim_gt"]):
                    raise Reject("last claim is %r, expected (target, claim_gt)" % (last_claim,))
                done = True
            else:
                raise Reject("unknown record type %r" % (t,))
        except Reject as e:
            raise Reject("line %d: %s" % (no, e))
        except (ValueError, RecursionError) as e:       # json.JSONDecodeError is a ValueError
            raise Reject("line %d: malformed JSON (%s)" % (no, e))
    if header is None:
        raise Reject("empty input")
    if not done:
        raise Reject("no end record (truncated input)")
    return header, claims, primes, st, raw, body


def small_primes(claims, primes):
    small = set()
    for _, packed in claims.values():
        xs = unpack(packed)
        small.update(p for p in xs[0::2] if p < SMALL)
    for _, packed in primes.values():
        small.update(q for q in unpack(packed) if q < SMALL)
    return small


def unpack(n):
    xs = []
    while n:
        xs.append(n % W); n //= W
    return xs


def claim_cost(m, j, packed):
    """Estimated kernel ms for one claim entry (EXP-0006 cost model; sum splits priced like product splits)."""
    if 3 ** j < m ** 3:
        return COST_CLAIM
    xs = unpack(packed)
    divs = [1]
    for p, e in zip(xs[0::2], xs[1::2]):
        divs = [d * p ** i for d in divs for i in range(e + 1)]
    prods = sum(1 for d in divs if d >= 2 and d * d <= m)
    t, x, sums = 3 ** j, 1, 0
    while 2 * x <= m and (x * (m - x)) ** 3 <= t:
        sums += 1; x += 1
        if sums > MAX_SUM_SPLITS:
            # round-2 R2-G1: a (false) claim with a huge j would make this loop, and the kernel, run ~2^(0.585 b) steps
            raise Reject("claim (m = %d, j = %d) needs more than %d sum splits" % (m, j, MAX_SUM_SPLITS))
    return COST_CLAIM + COST_SPLIT * (prods + sums)


def split_even(items, k):
    k = max(1, min(k, len(items)))
    size = (len(items) + k - 1) // k
    return [items[i:i + size] for i in range(0, len(items), size)]


def split_cost(items, cost, budget):
    """Contiguous greedy partition: a new group starts when adding the next item would exceed the budget."""
    out, cur, acc = [], [], 0.0
    for it in items:
        c = cost(it)
        if cur and acc + c > budget:
            out.append(cur); cur, acc = [], 0.0
        cur.append(it); acc += c
    if cur:
        out.append(cur)
    return out


def toolchain_identity():
    tc = open("lean-toolchain", "rb").read()
    lm = open("lake-manifest.json", "rb").read()
    revs = {p["name"]: p["rev"] for p in json.loads(lm)["packages"]}
    return {"lean_toolchain": tc.decode().strip(), "lean_toolchain_sha256": sha256(tc),
            "lake_manifest_sha256": sha256(lm), "mathlib_rev": revs.get("mathlib")}


GEN_FILE_RE = re.compile(r"([GP]_\d{4}\.txt|M_\d{4}\.lean|Data\.lean|Assembly\.lean|MANIFEST\.json|SHA256SUMS)\Z")


def prepare_dir(d, keep):
    """Create d; delete stale generated files not in `keep`; refuse if d holds anything we did not generate."""
    os.makedirs(d, exist_ok=True)
    for fn in sorted(os.listdir(d)):
        full = "%s/%s" % (d, fn)
        if not GEN_FILE_RE.match(fn) or not os.path.isfile(full) or os.path.islink(full):
            raise Reject("refusing to write into %s: unexpected entry %s" % (d, fn))
        if full not in keep:
            os.remove(full)


def generate(args):
    if not NAME_RE.match(args.name):
        raise Reject("NAME must match %s" % NAME_RE.pattern)
    header, claims, primes, st, raw, content = validate(args.cert)
    for p in small_primes(claims, primes):
        if not trial_prime(p):                       # unreachable after validate(); kept as a guard
            raise Reject("small factor %d is not prime" % p)
        primes.setdefault(p, (0, 0))
    raised = 0
    if args.checker == "fast":
        for m in list(claims):
            j, pk = claims[m]
            jc = jcube(m)
            if j < jc:
                claims[m] = (jc, pk); raised += 1
    name = args.name
    ns = "ICLCert.KPilot.%s" % name
    ddir = "data/kp/%s" % name
    ldir = "ICLCert/KPilot/Gen/%s" % name
    files = {}                                       # path -> bytes, written only after everything is built

    data = (["import ICLCert.KPilot.Load"] if args.layout == "count"
            else ["import ICLCert.KPilot.Load", "import ICLCert.KPilot.Fast"]) + [
            "",
            "/-! GENERATED by scripts/gen_kpilot.py from %s. -/" % os.path.basename(args.cert), "open ICLCert.K", ""]
    leaves, sizes = {}, {}
    gitems, pitems = sorted(claims.items()), sorted(primes.items())
    if args.layout == "count":
        gchunks, pchunks = split_even(gitems, args.gchunks), split_even(pitems, args.pchunks)
    else:
        gchunks = split_cost(gitems, lambda it: claim_cost(it[0], it[1][0], it[1][1]), args.leaf_ms)
        pchunks = split_cost(pitems, lambda it: COST_PRIME, args.leaf_ms)
    cost, maxcost = {}, {}
    for tab, chunks in (("G", gchunks), ("P", pchunks)):
        leaves[tab] = []
        for i, ch in enumerate(chunks):
            fn = "%s/%s_%04d.txt" % (ddir, tab, i)
            txt = "".join("%d %d %d\n" % (key, a, b) for key, (a, b) in ch).encode()
            files[fn] = txt
            c = "%s.%sc%04d" % (ns, tab, i)
            data.append('kdata_tree %s "%s" %d %d' % (c, fn, len(txt), fnv1a64(txt)))
            leaves[tab].append((c, ch[0][0]))
            sizes[c] = (tab, i, len(ch))
            cost[c] = (sum(claim_cost(k, a, b) for k, (a, b) in ch) if tab == "G" else COST_PRIME * len(ch))
            maxcost[c] = (max(claim_cost(k, a, b) for k, (a, b) in ch) if tab == "G" else COST_PRIME)
    tops = {}

    def top(tab, lo, hi, path):
        if hi - lo == 1:
            return leaves[tab][lo][0]
        mid = (lo + hi) // 2
        l, r = top(tab, lo, mid, path + "0"), top(tab, mid, hi, path + "1")
        c = "%s.%sT%s" % (ns, tab, path)
        piv = leaves[tab][mid][1]
        data.append("noncomputable def %s : KTree := .split %d %s %s" % (c, piv, l, r))
        tops.setdefault(tab, []).append((c, piv, l, r))
        return c
    data.append("")
    roots = {tab: top(tab, 0, len(leaves[tab]), "") for tab in ("G", "P")}
    data.append("noncomputable def %s.G : KTree := %s" % (ns, roots["G"]))
    data.append("noncomputable def %s.P : KTree := %s" % (ns, roots["P"]))
    files["%s/Data.lean" % ldir] = ("\n".join(data) + "\n").encode()

    chk = "claimChk" if args.checker == "base" else "claimChkF"
    F = {"G": "(%s %s.G %s.P)" % (chk, ns, ns), "P": "(primeChk %s.P)" % ns}
    jobs = [(tab, c) for tab in ("P", "G") for c, _ in leaves[tab]]
    if args.layout == "count":
        mods = split_even(jobs, (len(jobs) + args.per - 1) // args.per)
    else:
        mods = split_cost(jobs, lambda tc: cost[tc[1]], args.module_ms)
    asm = ["import ICLCert.KPilot.Sound" if args.layout == "count" else "import ICLCert.KPilot.FastSound"]
    for mi, js in enumerate(mods):
        mn = "M_%04d" % mi
        if args.layout == "count":
            sliced = any(t == "G" and args.slice > 0 and sizes[c][1] >= args.slice_from for t, c in js)
            body = (["import ICLCert.KPilot.Gen.%s.Data" % name] + (["import ICLCert.KPilot.Sound"] if sliced else [])
                    + ["open ICLCert.K", ""] + (["set_option maxRecDepth 100000", ""] if sliced else []))
        else:
            sliced = False
            body = ["import ICLCert.KPilot.Gen.%s.Data" % name, "open ICLCert.K", ""]
        for tab, c in js:
            _, idx, cnt = sizes[c]
            if args.layout == "cost":
                body.append("theorem %s_ok : Checked %s %s := ⟨by decide +kernel⟩" % (c, F[tab], c))
            elif tab == "G" and args.slice > 0 and idx >= args.slice_from:
                k = (cnt + args.slice - 1) // args.slice
                lam = "(fun e => %s e.1 e.2.1 e.2.2)" % F[tab]

                def L(i):
                    t = "(KTree.toL %s [])" % c
                    for _ in range(i):
                        t = "(%s.drop %d)" % (t, args.slice)
                    return t
                for i in range(k - 1):
                    body.append("theorem %s_s%d : (%s.take %d).all %s = true := by decide +kernel"
                                % (c, i, L(i), args.slice, lam))
                body.append("theorem %s_s%d : %s.all %s = true := by decide +kernel" % (c, k - 1, L(k - 1), lam))
                t = "%s_s%d" % (c, k - 1)
                for i in reversed(range(k - 1)):
                    t = "(all_of_take_drop _ %d _ %s_s%d %s)" % (args.slice, c, i, t)
                body.append("theorem %s_all : %s.allB %s = true :=\n  %s" % (c, c, F[tab], t))
            else:
                body.append("theorem %s_all : %s.allB %s = true := by decide +kernel" % (c, c, F[tab]))
        files["%s/%s.lean" % (ldir, mn)] = ("\n".join(body) + "\n").encode()
        asm.append("import ICLCert.KPilot.Gen.%s.%s" % (name, mn))
    asm += ["", "open ICLCert.K", ""] + ([] if args.layout == "count" else [
        "-- EXP-0007: joins must be cheap; a heartbeat cap (honoured by the kernel) turns hidden re-evaluation into an error",
        "set_option maxHeartbeats %d" % JOIN_HEARTBEATS, ""])
    for tab in ("P", "G"):
        for c, piv, l, r in tops.get(tab, []):
            if args.layout == "count":
                asm.append("theorem %s_all : %s.allB %s = true :=\n  KTree.allB_split (p := %d) (l := %s) (r := %s) %s_all %s_all"
                           % (c, c, F[tab], piv, l, r, l, r))
            else:
                asm.append("theorem %s_ok : Checked %s %s :=\n  Checked.split (p := %d) (l := %s) (r := %s) %s_ok %s_ok"
                           % (c, F[tab], c, piv, l, r, l, r))
        if args.layout == "count":
            asm.append("theorem %s.%s_all : %s.%s.allB %s = true := %s_all" % (ns, tab, ns, tab, F[tab], roots[tab]))
        else:
            asm.append("theorem %s.%s_ok : Checked %s %s.%s := %s_ok" % (ns, tab, F[tab], ns, tab, roots[tab]))
    files["%s/Assembly.lean" % ldir] = ("\n".join(asm) + "\n").encode()

    # provenance manifest (deterministic: sorted keys, no timestamps, paths relative to lean-cert/)
    gen_src = open(os.path.abspath(__file__), "rb").read()
    manifest = {
        "schema": "icl-kpilot-manifest/1",
        "dataset": name,
        "generator": {"path": "scripts/gen_kpilot.py", "version": GENERATOR_VERSION, "sha256": sha256(gen_src)},
        "arguments": args.argv,
        "layout": {"layout": args.layout, "checker": args.checker, "gchunks": args.gchunks, "pchunks": args.pchunks,
                   "per": args.per, "slice": args.slice, "slice_from": args.slice_from,
                   "leaf_ms": args.leaf_ms, "module_ms": args.module_ms},
        "input": {"path": args.cert, "sha256": sha256(raw), "bytes": len(raw), "content_sha256": sha256(content),
                  "target": header["target"], "claim_gt": header["claim_gt"], "header_generator": header["generator"],
                  "records": st},
        "statement": {"N": header["target"], "B": header["claim_gt"] + 1},
        "tables": {"claims": len(claims), "claims_raised_to_jcube": raised, "primes": len(primes),
                   "pratt_primes": sum(1 for p in primes if p >= SMALL),
                   "small_primes": sum(1 for p in primes if p < SMALL),
                   "G_leaves": len(leaves["G"]), "P_leaves": len(leaves["P"]), "modules": len(mods),
                   "estimated_kernel_ms": round(sum(cost.values())),
                   "max_leaf_estimated_ms": round(max(cost.values())),
                   "max_entry_estimated_ms": round(max(maxcost.values())),
                   "max_module_estimated_ms": round(max(sum(cost[c] for _, c in js) for js in mods))},
        "toolchain": toolchain_identity(),
        "files": [{"path": p, "sha256": sha256(b), "bytes": len(b)} for p, b in sorted(files.items())],
    }
    mtxt = (json.dumps(manifest, sort_keys=True, indent=1) + "\n").encode()
    files["%s/MANIFEST.json" % ddir] = mtxt
    sums = "".join("%s  %s\n" % (sha256(b), p) for p, b in sorted(files.items())).encode()
    files["%s/SHA256SUMS" % ddir] = sums
    keep = set(files)
    prepare_dir(ddir, keep); prepare_dir(ldir, keep)
    for p, b in sorted(files.items()):
        with open(p, "wb") as fh:
            fh.write(b)
    print("claims(distinct m)=%d primes=%d Gchunks=%d Pchunks=%d modules=%d est_kernel_s=%.0f" %
          (len(claims), len(primes), len(leaves["G"]), len(leaves["P"]), len(mods), sum(cost.values()) / 1000),
          file=sys.stderr)


def parse_args(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--layout", choices=("count", "cost"), default="count")
    ap.add_argument("--checker", choices=("base", "fast"), default="base")
    ap.add_argument("--leaf-ms", type=float, default=3000.0)
    ap.add_argument("--module-ms", type=float, default=60000.0)
    ap.add_argument("cert")
    ap.add_argument("name")
    ap.add_argument("nums", nargs="*", type=int)
    a = ap.parse_args(argv)
    if a.layout == "count":
        if len(a.nums) not in (3, 5) or a.checker != "base":
            ap.error("count layout: CERT NAME GCHUNKS PCHUNKS PER [SLICE SLICEFROM], base checker only")
        a.gchunks, a.pchunks, a.per = a.nums[:3]
        a.slice, a.slice_from = (a.nums[3:] or [0, 0])
        if min(a.gchunks, a.pchunks, a.per) < 1 or a.slice < 0 or a.slice_from < 0:
            ap.error("chunk counts must be >= 1")
    else:
        if a.nums:
            ap.error("cost layout takes no chunk counts")
        if not (math.isfinite(a.leaf_ms) and math.isfinite(a.module_ms)) or a.leaf_ms <= 0 or a.module_ms <= 0:
            ap.error("budgets must be positive")
        a.gchunks = a.pchunks = a.per = a.slice = a.slice_from = 0
    if not CERT_RE.fullmatch(a.cert) or os.path.normpath(a.cert) != a.cert:
        ap.error("CERT must be a normalized relative path data/certs/<file>.jsonl[.gz] (it is recorded in the manifest)")
    a.argv = list(argv)
    return a


def main(argv=None):
    args = parse_args(sys.argv[1:] if argv is None else argv)
    try:
        generate(args)
    except Reject as e:
        print("REJECTED: %s" % e, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

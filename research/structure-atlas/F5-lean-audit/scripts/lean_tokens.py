#!/usr/bin/env python3
"""F5 audit: flag trust-relevant Lean constructs in source files, ignoring comments.

    python3 -I lean_tokens.py FILE.lean [FILE.lean ...]

Comments (`--`, nested `/- -/`, including doc and module comments) and string
literals are removed first, so prose such as "binary syntax" is not flagged.
Then every identifier-like token is compared with the list below.  Prints each
hit as FILE:LINE: TOKEN and exits 1 if there is any hit (or an unreadable file),
0 otherwise.  A clean result says nothing about proofs; it only rules out the
listed ways of bypassing or redirecting the kernel and the elaborator:

  sorry admit                      unfinished proofs
  axiom opaque partial unsafe      new trusted constants / unchecked definitions
  native_decide +native ofReduceBool ofReduceNat trustCompiler
                                   trusting compiled code instead of the kernel
  implemented_by extern csimp      replacing code seen by the compiler
  macro macro_rules syntax elab elab_rules notation infix infixl infixr prefix postfix
                                   new syntax that could change what a statement means
  instance attribute deriving      new or re-registered instances (could change `^`, `∣`, ...)
  set_option                       e.g. debug.skipKernelTC, maxRecDepth tricks
  #eval #exit run_cmd run_tac run_elab initialize builtin_initialize
                                   running meta code at compile time
  import Lean / import Lake        metaprogramming access to the environment
"""
import re
import sys

FLAG = {
    "sorry", "admit", "axiom", "opaque", "partial", "unsafe", "native_decide", "ofReduceBool",
    "ofReduceNat", "trustCompiler", "implemented_by", "extern", "csimp", "macro", "macro_rules",
    "syntax", "elab", "elab_rules", "notation", "infix", "infixl", "infixr", "prefix", "postfix",
    "instance", "attribute", "deriving", "set_option", "#eval", "#exit", "run_cmd", "run_tac",
    "run_elab", "initialize", "builtin_initialize",
}


def strip(src):
    """Replace comments and string literals by spaces, keeping newlines."""
    out, i, n, depth = [], 0, len(src), 0
    while i < n:
        c = src[i]
        if depth:
            if src.startswith("/-", i):
                depth += 1; out.append("  "); i += 2
            elif src.startswith("-/", i):
                depth -= 1; out.append("  "); i += 2
            else:
                out.append("\n" if c == "\n" else " "); i += 1
        elif src.startswith("/-", i):
            depth = 1; out.append("  "); i += 2
        elif src.startswith("--", i):
            j = src.find("\n", i)
            j = n if j < 0 else j
            out.append(" " * (j - i)); i = j
        elif c == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == "\\" else 1
            out.append(" " * (j + 1 - i)); i = j + 1
        else:
            out.append(c); i += 1
    if depth:
        raise ValueError("unterminated block comment")
    return "".join(out)


TOKEN = re.compile(r"#?[A-Za-z_][A-Za-z0-9_'!?.]*|\+native")


def scan(path):
    hits = []
    text = strip(open(path, encoding="utf-8").read())
    for ln, line in enumerate(text.split("\n"), 1):
        m = re.match(r"\s*import\s+(\S+)", line)
        if m and (m.group(1) == "Lean" or m.group(1).startswith(("Lean.", "Lake"))):
            hits.append((ln, "import " + m.group(1)))
        for tok in TOKEN.findall(line):
            last = tok.split(".")[-1] if not tok.startswith("#") else tok
            if tok in FLAG or last in FLAG or tok == "+native":
                hits.append((ln, tok))
    return hits


def main(paths):
    if not paths:
        print("usage: lean_tokens.py FILE.lean ...", file=sys.stderr)
        return 2
    bad = 0
    for p in paths:
        try:
            hits = scan(p)
        except (OSError, ValueError, UnicodeDecodeError) as e:
            print("%s: cannot scan: %s" % (p, e)); bad += 1
            continue
        for ln, tok in hits:
            print("%s:%d: %s" % (p, ln, tok)); bad += 1
    print("lean_tokens: %d files, %s" % (len(paths), "no flagged construct" if not bad else "%d hits" % bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

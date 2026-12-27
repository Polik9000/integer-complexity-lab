"""Recheck PDF production, examples and finite arithmetic. No external data."""

from html.parser import HTMLParser
from itertools import product
from math import isqrt, log2, prod
from pathlib import Path
import re
from subprocess import check_output


ROOT = Path(__file__).resolve().parent


def require(ok, detail):
    if not ok:
        raise AssertionError(detail)


def output(*args):
    return check_output(args, cwd=ROOT, encoding="utf-8")


def check_pdfs():
    for stem in ("main", "brief"):
        name = stem + ".pdf"
        log = (ROOT / "build" / (stem + ".log")).read_text(errors="replace")
        for marker in ("Overfull", "Underfull", "LaTeX Warning", "pdfTeX warning",
                       "Missing character:", "Package hyperref Warning",
                       "Rerun to get", "undefined references", "multiply defined"):
            require(marker not in log, (stem, marker))
        info = output("pdfinfo", name)
        pages = int(re.search(r"Pages:\s+(\d+)", info).group(1))
        require("A4" in info and (pages == 2 if stem == "brief" else pages > 6), info)
        page_text = output("pdftotext", "-layout", name, "-").split("\f")
        if not page_text[-1].strip():
            page_text.pop()
        require(len(page_text) == pages, stem)
        for i, body in enumerate(page_text):
            require(len(body.strip()) > 500 and "??" not in body and "\ufffd" not in body,
                    (stem, "page text", i + 1))
        body = "\n".join(page_text)
        for marker in ["4096", "R0399", "upper_real", "27 December 2026"]:
            require(marker in body, (name, marker))
        fonts = output("pdffonts", name).strip().splitlines()[2:]
        require(fonts and all(f.split()[-5] == "yes" and "Type 3" not in f for f in fonts),
                ("font embedding", name))
        print(f"{name}: {pages} A4 pages, {len(fonts)} embedded font entries, text and log OK")


def weight(x):
    total = 0
    while x:
        x, digit = divmod(x, 3)
        total += digit
    return total


def check_bounds():
    # At the left endpoint of each ceiling interval (E-1,E] use
    # 2^(E+1) <= 4*2^D. The E=0 interval is a single point.
    for e in range(3001):
        left = max(0, e - 1)
        require(8 * (288 * e * (e + 2) + 1) <= 4096 * (left + 2)**2, e)
    require(9**6 > 2 * 8**6, "tick")
    rows = ([], [])
    for d in (2, 9, 12, 30, 60):
        p = (d + 2)**2 * (14.5 + 2.53 * log2(d + 2))
        t = p * (2**d + 10.1 * d)
        b = 4096 * (d + 2)**2 * 2**d
        for row, bound in zip(rows, (t + 15.7*d, .525*t + 77.1*d)):
            row.append(f"{b / bound:.2f}")
    tex = (ROOT / "main.tex").read_text()
    for row in rows:
        require(" & ".join(row) in tex, row)
    brief = (ROOT / "brief.tex").read_text()
    values = [3**(d // 3 - 1) for d in (9, 12, 15, 30, 60)]
    require(" & ".join(f"{n:,}" for n in values) in brief, values)
    print("Upper envelope, comparison ratios and five lower-bound examples OK")


def check_digits():
    count = 0
    for r in range(2, 5):
        for n in range(1, 5):
            for qs in product(range(1, 4), repeat=r):
                step, factors = n, []
                for i, q in enumerate(qs):
                    c = (2 if i == 0 else 1) * sum(3**(j*step) for j in range(q))
                    require(c % 3 and weight(c) == (2 if i == 0 else 1) * q, (n, qs))
                    for z in range(1, 21):
                        require(weight(c*z) >= weight(c), (n, qs, z))
                    factors.append(c)
                    step *= q
                require(((3**n-1)//2)*prod(factors)+1 == 3**step, (n, qs))
                count += 1
    for i in range(2, 20):
        for j in range(i+2, i+30):
            a = (3**i + 2) * (3**j + 1)
            require((a+1) % 3 == 0 and a+1+12*a == 13*a+1, (i, j))
            require(weight(a+1) == 5 < 6 <= weight(a+1)+weight(12) == 7, (i, j))
    for k in range(10):
        for x in range(1, 3**k+1):
            require(weight(3**k-x) + weight(x-1) == 2*k, (k, x))
    print(f"{count} parameter tuples, 504 terminal-charge regressions and all borrows through 9 digits OK")


def check_complexity():
    # Independent from the guide's unpruned JS recurrence. For an improving
    # sum a+b=m, a<=b, we need C(a)<=best-1-LB(ceil(m/2)).
    # The integer cube bound gives a safe limit on a without using floats.
    limit = 30000
    lower = [0] * (limit + 1)
    c = [0] * (limit + 1)
    c[1] = 1
    for m in range(1, limit+1):
        k = lower[m-1]
        while 3**k < m**3:
            k += 1
        lower[m] = k
    for m in range(2, limit+1):
        best = c[m-1] + 1
        for a in range(2, isqrt(m)+1):
            if m % a == 0:
                best = min(best, c[a] + c[m//a])
        lb = lower[(m+1)//2]
        for a in range(2, m//2+1):
            if lower[a]+lb >= best:
                break
            best = min(best, c[a]+c[m-a])
        c[m] = best
        require(best >= lower[m] and weight(m) <= best, m)
    sequences = {1: [1]+[0]*6, 3: [3]*7, 11: [8]*7,
                 107: [16]+[15]*5, 683: [22]+[20]*3, 3019: [27, 27, 26]}
    for m, target in sequences.items():
        require([c[m*3**i]-3*i for i in range(len(target))] == target, m)
    (ROOT / "build" / "complexity.bin").write_bytes(bytes(c))
    print("Integer recurrence to 30,000 and all six displayed trajectory prefixes OK")


class Guide(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.local = set(), []
        self.dependencies = []

    def handle_starttag(self, tag, attrs):
        info = dict(attrs)
        if "id" in info:
            require(info["id"] not in self.ids, info["id"])
            self.ids.add(info["id"])
        if tag in {"link", "iframe", "img"} or (tag == "script" and "src" in info):
            self.dependencies.append(tag)
        if tag == "a" and not info["href"].startswith("https://"):
            self.local.append(info["href"])


def check_guide():
    parser = Guide()
    parser.feed((ROOT / "pruvodce.html").read_text())
    require(not parser.dependencies, parser.dependencies)
    for link in parser.local:
        require(link[1:] in parser.ids if link.startswith("#") else (ROOT / link).is_file(), link)
    print("Guide fragments, companion files and absence of external resources OK")


if __name__ == "__main__":
    check_pdfs()
    check_bounds()
    check_digits()
    check_complexity()
    check_guide()


"""Minimum depth after coalescing adjacent equal operations (OEIS A210659)."""
from reference import Table


def min_depth(table: Table) -> list[int]:
    # h[n][op] counts the least *additional* depth below a parent of type op.
    # An empty parent label represents the outside of the tree.
    h = [{}, {"": 0, "+": 0, "*": 0}]
    for n in range(2, len(table) + 1):
        choices = [(op, max(h[a][op], h[b][op])) for op, a, b in table[n].roots]
        h.append({parent: min(d + (op != parent) for op, d in choices)
                  for parent in ("", "+", "*")})
    return [entry[""] for entry in h[1:]]

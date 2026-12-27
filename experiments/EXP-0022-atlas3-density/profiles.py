"""Finite transfer check. Never infer the tail after the last observed column."""
import csv
import mmap
import sys

SEEDS = (107, 3019, 1787, 14513, 3643)


def columns(c, a, end):
    return [c[a*3**j]-3*j for j in range(end+1)]


def profiles(c, writer, seeds=SEEDS):
    writer.writerow("a h L W before after masks same_prefix exact_costs first_at_h".split())
    for h, a in enumerate(seeds, 1):
        costs = columns(c, a, h)
        assert costs[:-1] == [costs[0]]*h and costs[h] < costs[0]
        L = 1
        while 3**h * a * (3**L+(3**L-1)//2) < len(c):
            for W in sorted({max(1, L//4), (L+1)//2, L}):
                same = exact = first = 0
                for mask in range(1, 1 << W, 2):
                    H = 3**L + sum(3**i for i in range(W) if mask >> i & 1)
                    actual = columns(c, a*H, h)
                    offsets = [y-x for x, y in zip(costs, actual)]
                    assert max(offsets) <= c[H] <= 3*L+mask.bit_count()
                    same += len(set(offsets)) == 1
                    exact += min(offsets) == 3*L+mask.bit_count()
                    first += actual[h-1] == actual[0] and actual[h] < actual[0]
                assert exact <= same <= first
                writer.writerow([a, h, L, W, costs[0], costs[h], 1 << (W-1), same, exact, first])
            L += 1


if __name__ == "__main__":
    with open(sys.argv[1], "rb") as f, mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ) as table:
        profiles(table, csv.writer(sys.stdout, lineterminator="\n"))

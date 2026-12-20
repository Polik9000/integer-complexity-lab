// Optional independent check. Input is a CSV on stdin. No policy iteration,
// imported cost data, floating-point logarithm or 1.33 approximation.
import { readFileSync } from 'node:fs';
import { strict as assert } from 'node:assert';

const start = process.hrtime.bigint();
const M = 2n ** 6n * 3n ** 2n * 5n * 7n;
const costs = new Map([[2n, 1n], [3n, 2n], [5n, 3n], [7n, 4n]]);
const rows = readFileSync(0, 'ascii').trimEnd().split('\n').map(line => {
    assert.match(line, /^-?\d+,[2357]$/);
    return line.split(',').map(BigInt);
});
assert.equal(BigInt(rows.length), M);
const limits = new Map();
for (const p of costs.keys()) {
    const power = p ** (13290n * p);
    limits.set(p, BigInt(power.toString(2).length) - 1n);
}

let minGap;
let worst;
for (let x = 0n; x < M; ++x) {
    const [h, p] = rows[x];
    assert(-28668n <= h && h <= 45987n);
    // Enumerate the congruence p*y + digit = x (mod M).
    const r = x % p;
    let lhs = p * (10000n * (costs.get(p) + r) + 1n - h);
    let count = 0n;
    for (let y = (x - r) / p; y < M; y += M / p) {
        assert.equal((p * y + r) % M, x);
        lhs += rows[y][0];
        count++;
    }
    assert.equal(count, p);
    // Equivalent to 2^lhs <= p^(13290*p), including negative lhs.
    const gap = limits.get(p) - lhs;
    assert(gap >= 0n, 'inequality failed for state ' + x);
    if (minGap === undefined || gap < minGap) {
        minGap = gap;
        worst = x;
    }
}

console.log('states=%s min_integer_gap=%s first=%s', String(M), String(minGap), String(worst));
const { userCPUTime, systemCPUTime, maxRSS } = process.resourceUsage();
console.log('cpu_us=%d wall_us=%s maxrss_KiB=%d', userCPUTime + systemCPUTime,
            String((process.hrtime.bigint() - start) / 1000n), maxRSS);

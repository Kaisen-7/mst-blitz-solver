"""Exact MST total weight, Kruskal with union-find.

Reads one graph from /input/<id>.in, writes the answer to
/output/<id>.out. Falls back to stdin/stdout for local samples.
Edges are packed into single ints (weight, then endpoints) so the
sort runs on plain ints with no tuple overhead.
"""
import os
import sys


def solve(data: bytes) -> str:
    nums = list(map(int, data.split()))
    if len(nums) < 2:
        return "-1\n"
    n, m = nums[0], nums[1]
    if n == 1:
        return "0\n"
    # Pack edge as one int: w in high bits, u and v below (n <= 50000 < 2^16).
    edges = []
    append = edges.append
    it = iter(nums[2:2 + 3 * m])
    for u, v, w in zip(it, it, it):
        if u != v:
            append((w << 32) | (u << 16) | v)
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    par, siz = parent, size
    for e in edges:
        u = (e >> 16) & 0xFFFF
        v = e & 0xFFFF
        # find with path halving
        ru = u
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        rv = v
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru == rv:
            continue
        if siz[ru] < siz[rv]:
            ru, rv = rv, ru
        par[rv] = ru
        siz[ru] += siz[rv]
        total += e >> 32
        taken += 1
        if taken == need:
            return str(total) + "\n"
    return "-1\n"


def main() -> None:
    case = None
    if os.path.isdir("/input"):
        for name in sorted(os.listdir("/input")):
            if name.endswith(".in"):
                case = name
                break
    if case is None:
        sys.stdout.write(solve(sys.stdin.buffer.read()))
        return
    with open(os.path.join("/input", case), "rb") as fh:
        result = solve(fh.read())
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", case[:-3] + ".out"), "w") as fh:
        fh.write(result)


if __name__ == "__main__":
    main()

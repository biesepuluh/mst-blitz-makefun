"""Exact minimum spanning tree total weight, optimised for speed.

Reads the single graph in /input/<id>.in and writes the MST total weight
(or -1 when disconnected) to /output/<id>.out. Python 3.13, stdlib only.

Method: bucketed Kruskal. Edges are packed into single integers
(w << 32 | u << 16 | v) and dropped into 64 buckets keyed by the top bits
of the weight; buckets are sorted lazily in order, so dense graphs finish
after the lightest buckets instead of sorting every edge. Union-find is
iterative with path halving and union by size. All arithmetic uses exact
Python integers, so weights up to 2^62 - 1 and totals past 2^63 are safe.
"""

import os
import sys


def solve(inp, outp):
    with open(inp, "rb") as f:
        data = f.read()

    # Header first: cheap shortcuts avoid tokenising the whole file.
    nl = data.find(b"\n")
    head = data[:nl].split() if nl >= 0 else data.split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        # Tokenise only the body: the header integers are already parsed.
        # (A file with no newline at all keeps the full token stream.)
        if nl >= 0:
            it = map(int, data[nl + 1:].split())
        else:
            it = map(int, data.split())
            next(it)
            next(it)

        buckets = [[] for _ in range(64)]
        apps = [b.append for b in buckets]
        for u, v, w in zip(it, it, it):
            if u != v:
                apps[w >> 56](w << 32 | u << 16 | v)

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for b in buckets:
            if len(b) > 1:
                b.sort()
            for e in b:
                u = e >> 16 & 65535
                v = e & 65535
                ru = u
                while parent[ru] != ru:
                    parent[ru] = parent[parent[ru]]
                    ru = parent[ru]
                rv = v
                while parent[rv] != rv:
                    parent[rv] = parent[parent[rv]]
                    rv = parent[rv]
                if ru != rv:
                    if size[ru] < size[rv]:
                        ru, rv = rv, ru
                    parent[rv] = ru
                    size[ru] += size[rv]
                    total += e >> 32
                    taken += 1
                    if taken == need:
                        break
            if taken == need:
                break
        ans = total if taken == need else -1

    with open(outp, "w") as f:
        f.write(str(ans) + "\n")


if len(sys.argv) > 2:
    solve(sys.argv[1], sys.argv[2])
else:
    name = os.listdir("/input")[0]
    solve("/input/" + name, "/output/" + name.rsplit(".", 1)[0] + ".out")

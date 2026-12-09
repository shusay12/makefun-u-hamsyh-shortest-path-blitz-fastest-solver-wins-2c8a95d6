#!/usr/bin/env python3
"""Shortest Path Blitz: exact Dijkstra per distinct source, early stop.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
Standard input/output are not used. Stdlib only, exact integers.
"""
import os
import sys
from heapq import heappop, heappush


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    names.sort()
    in_path = os.path.join(in_dir, names[0])
    case_id = names[0][:-3]
    out_path = os.path.join(out_dir, case_id + ".out")

    with open(in_path, "rb") as f:
        data = f.read().split()
    it = iter(map(int, data))
    n = next(it)
    m = next(it)
    q = next(it)

    # Adjacency, keeping only the lightest parallel edge per (u, v).
    adj = [dict() for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        d = adj[u]
        old = d.get(v)
        if old is None or w < old:
            d[v] = w
    adj = [list(d.items()) for d in adj]

    queries = [(next(it), next(it)) for _ in range(q)]

    answers = [-1] * q
    # Group query indices by source.
    by_source = {}
    for i, (s, t) in enumerate(queries):
        if s == t:
            answers[i] = 0
        else:
            by_source.setdefault(s, []).append((i, t))

    if by_source:
        dist = [0] * n          # valid only where seen[node] == mark
        seen = [0] * n
        mark = 0
        push = heappush
        pop = heappop
        for s, qlist in by_source.items():
            mark += 1
            targets = {}
            for i, t in qlist:
                targets.setdefault(t, []).append(i)
            remaining = len(targets)
            dist[s] = 0
            seen[s] = mark
            heap = [(0, s)]
            while heap and remaining:
                du, u = pop(heap)
                if seen[u] != mark or dist[u] != du:
                    continue
                idxs = targets.get(u)
                if idxs is not None:
                    for i in idxs:
                        answers[i] = du
                    remaining -= 1
                    if not remaining:
                        break
                for v, w in adj[u]:
                    nd = du + w
                    if seen[v] != mark or nd < dist[v]:
                        seen[v] = mark
                        dist[v] = nd
                        push(heap, (nd, v))

    out = "\n".join(str(a) for a in answers) + "\n"
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="ascii") as f:
        f.write(out)


if __name__ == "__main__":
    main()

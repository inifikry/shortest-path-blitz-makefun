"""Shortest Path Blitz: fastest exact solver.

Reads one case from /input/<id>.in and writes answers to /output/<id>.out.
Dijkstra (binary heap, exact Python ints) once per distinct query source,
stopping as soon as every target of that source is settled. Repeated
(s, t) pairs are answered from a cache. Standard library only.
"""

import os
from heapq import heappop, heappush

INF = 1 << 62  # larger than any possible path: (N-1) * 10**12 < 2.5e16


def dijkstra(src, targets, adj, n):
    """Distances from src to each node in targets (dict node -> dist).

    Only targets reachable from src appear in the result. Stops early
    once every target is settled, so work is bounded by the reach of
    the queries, not by the whole graph.
    """
    dist = [INF] * n
    dist[src] = 0
    heap = [(0, src)]
    push = heappush
    pop = heappop
    remaining = set(targets)
    found = {}
    while heap and remaining:
        d, u = pop(heap)
        if d != dist[u]:
            continue
        if u in remaining:
            found[u] = d
            remaining.discard(u)
            if not remaining:
                break
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd, v))
    return found


def main():
    in_dir = "/input"
    name = os.listdir(in_dir)[0]
    case_id = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().split()
    it = iter(map(int, data))
    n = next(it)
    m = next(it)
    q = next(it)

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))

    # Group query indices by source; s == t is always 0.
    by_source = {}
    answers = [-1] * q
    for i in range(q):
        s = next(it)
        t = next(it)
        if s == t:
            answers[i] = 0
        else:
            by_source.setdefault(s, []).append((i, t))

    pair_cache = {}
    for src, jobs in by_source.items():
        # Distinct targets for this source, minus pairs already cached.
        todo = []
        seen = set()
        for i, t in jobs:
            if (src, t) in pair_cache:
                answers[i] = pair_cache[(src, t)]
            elif t not in seen:
                seen.add(t)
                todo.append(t)
        if not todo:
            continue
        found = dijkstra(src, todo, adj, n)
        for i, t in jobs:
            d = pair_cache.get((src, t))
            if d is None:
                d = found.get(t, -1)
                pair_cache[(src, t)] = d
            answers[i] = d

    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", case_id + ".out"), "w") as f:
        f.write("\n".join(map(str, answers)))
        f.write("\n")


if __name__ == "__main__":
    main()

"""Shortest Path Blitz: fastest exact single-source shortest path solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
Standard input is closed and standard output is not read, so this program
never touches stdin/stdout.

Approach: Dijkstra (heapq) once per distinct query source, stopping as soon
as every target asked from that source is settled. Distances are exact
Python ints (path totals reach ~1e16, past 2**53, so no floats anywhere).
Distance arrays are allocated once and reused across sources via a
timestamp ("seen") array, so many-source cases pay no O(N) reset per source.
"""

import os
from heapq import heappop, heappush


def main():
    in_dir = "/input"
    out_dir = "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Compact adjacency: list per node of (neighbour, weight) tuples.
    # Parallel edges are kept as-is (Dijkstra handles them); zero-weight
    # edges, self-loops and directed-only edges are all honoured.
    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    # Group queries by source; s == t is 0 without any search.
    # ans defaults to -1 (unreachable).
    ans = [-1] * q
    by_src = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        if s == t:
            ans[qi] = 0
        else:
            lst = by_src.get(s)
            if lst is None:
                by_src[s] = [(t, qi)]
            else:
                lst.append((t, qi))

    if by_src:
        _solve(adj, by_src, ans, n)

    out = "\n".join(map(str, ans))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
        f.write(out.encode())
        f.write(b"\n")


def _solve(adj, by_src, ans, n):
    dist = [0] * n
    seen = [0] * n
    is_target = [0] * n
    stamp = 0
    push = heappush
    pop = heappop
    for s, qlist in by_src.items():
        stamp += 1
        # targets for this source: target -> list of query indices
        targets = {}
        for t, qi in qlist:
            lst = targets.get(t)
            if lst is None:
                targets[t] = [qi]
            else:
                lst.append(qi)
        for t in targets:
            is_target[t] = stamp
        remaining = len(targets)
        dist[s] = 0
        seen[s] = stamp
        heap = [(0, s)]
        while heap and remaining:
            du, u = pop(heap)
            if du != dist[u]:
                continue
            if is_target[u] == stamp:
                for qi in targets[u]:
                    ans[qi] = du
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = du + w
                if seen[v] != stamp:
                    seen[v] = stamp
                    dist[v] = nd
                    push(heap, (nd, v))
                elif nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))


if __name__ == "__main__":
    main()

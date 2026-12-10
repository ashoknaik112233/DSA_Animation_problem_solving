# Better: one DFS with parent tracking, then check every node was reached
# Time: O(V + E)
# Space: O(V + E)


def solve(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = {0}
    stack = [(0, -1)]
    while stack:
        cur, parent = stack.pop()
        for nb in adj[cur]:
            if nb == parent:
                continue
            if nb in seen:
                return False
            seen.add(nb)
            stack.append((nb, cur))
    return len(seen) == n


# ---- cases ----
cases = [{'input': {'n': 5, 'edges': [[0, 1], [0, 2], [0, 3], [1, 4]]}, 'expected': True},
 {'input': {'n': 5, 'edges': [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]}, 'expected': False},
 {'input': {'n': 4, 'edges': [[0, 1], [1, 2], [2, 0]]}, 'expected': False}]

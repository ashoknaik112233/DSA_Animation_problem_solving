# Brute force: remove each edge (last first) and check for a tree
# Time: O(n^2)
# Space: O(n)


def solve(edges):
    n = len(edges)
    for skip in range(n - 1, -1, -1):
        adj = {i: [] for i in range(1, n + 1)}
        for i, (u, v) in enumerate(edges):
            if i != skip:
                adj[u].append(v)
                adj[v].append(u)
        seen, stack = {1}, [1]
        while stack:
            cur = stack.pop()
            for nb in adj[cur]:
                if nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
        if len(seen) == n:
            return edges[skip]
    return []


# ---- cases ----
cases = [{'input': {'edges': [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]}, 'expected': [1, 4]},
 {'input': {'edges': [[1, 2], [1, 3], [2, 3]]}, 'expected': [2, 3]},
 {'input': {'edges': [[2, 3], [1, 2], [1, 3], [3, 4]]}, 'expected': [1, 3]}]

# Brute force: for each edge, check whether its ends stay connected without it
# Time: O(E * (V + E))
# Space: O(V + E)


def solve(n, edges):
    def reach(start, skip):
        adj = [[] for _ in range(n)]
        for i, (u, v) in enumerate(edges):
            if i != skip:
                adj[u].append(v)
                adj[v].append(u)
        seen, stack = {start}, [start]
        while stack:
            cur = stack.pop()
            for nb in adj[cur]:
                if nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
        return seen

    for i, (u, v) in enumerate(edges):
        if v in reach(u, i):
            return False
    return len(reach(0, -1)) == n


# ---- cases ----
cases = [{'input': {'n': 5, 'edges': [[0, 1], [0, 2], [0, 3], [1, 4]]}, 'expected': True},
 {'input': {'n': 5, 'edges': [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]}, 'expected': False},
 {'input': {'n': 4, 'edges': [[0, 1], [1, 2], [2, 0]]}, 'expected': False}]

# Better: DFS from every unvisited node
# Time: O(V + E)
# Space: O(V + E)


def solve(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = [False] * n
    count = 0
    for start in range(n):
        if seen[start]:
            continue
        count += 1
        seen[start] = True
        stack = [start]
        while stack:
            cur = stack.pop()
            for nb in adj[cur]:
                if not seen[nb]:
                    seen[nb] = True
                    stack.append(nb)
    return count


# ---- cases ----
cases = [{'input': {'n': 5, 'edges': [[0, 1], [1, 2], [3, 4]]}, 'expected': 2},
 {'input': {'n': 4, 'edges': []}, 'expected': 4},
 {'input': {'n': 4, 'edges': [[0, 1], [1, 2], [2, 3]]}, 'expected': 1}]

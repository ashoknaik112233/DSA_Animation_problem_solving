# Better: before adding each edge, DFS to see if its ends are connected
# Time: O(n^2)
# Space: O(n)


def solve(edges):
    adj = {}
    for u, v in edges:
        seen, stack = {u}, [u]
        while stack:
            cur = stack.pop()
            for nb in adj.get(cur, []):
                if nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
        if v in seen:
            return [u, v]
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
    return []


# ---- cases ----
cases = [{'input': {'edges': [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]}, 'expected': [1, 4]},
 {'input': {'edges': [[1, 2], [1, 3], [2, 3]]}, 'expected': [2, 3]},
 {'input': {'edges': [[2, 3], [1, 2], [1, 3], [3, 4]]}, 'expected': [1, 3]}]

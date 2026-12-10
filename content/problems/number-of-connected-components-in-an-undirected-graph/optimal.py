# Optimal: union-find, count successful merges
# Time: O(E * alpha(V))
# Space: O(V)


def solve(n, edges):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    count = n
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            count -= 1
    return count


# ---- cases ----
cases = [{'input': {'n': 5, 'edges': [[0, 1], [1, 2], [3, 4]]}, 'expected': 2},
 {'input': {'n': 4, 'edges': []}, 'expected': 4},
 {'input': {'n': 4, 'edges': [[0, 1], [1, 2], [2, 3]]}, 'expected': 1}]

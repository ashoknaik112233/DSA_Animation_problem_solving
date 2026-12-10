# Optimal: exactly n - 1 edges, and union-find finds no cycle
# Time: O(E * alpha(V))
# Space: O(V)


def solve(n, edges):
    if len(edges) != n - 1:
        return False
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            return False
        parent[ru] = rv
    return True


# ---- cases ----
cases = [{'input': {'n': 5, 'edges': [[0, 1], [0, 2], [0, 3], [1, 4]]}, 'expected': True},
 {'input': {'n': 5, 'edges': [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]}, 'expected': False},
 {'input': {'n': 4, 'edges': [[0, 1], [1, 2], [2, 0]]}, 'expected': False}]

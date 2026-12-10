# Optimal: union-find with path compression and union by size
# Time: O(n * alpha(n))
# Space: O(n)


def solve(edges):
    parent = list(range(len(edges) + 1))
    size = [1] * (len(edges) + 1)

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            return [u, v]
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
    return []


# ---- cases ----
cases = [{'input': {'edges': [[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]}, 'expected': [1, 4]},
 {'input': {'edges': [[1, 2], [1, 3], [2, 3]]}, 'expected': [2, 3]},
 {'input': {'edges': [[2, 3], [1, 2], [1, 3], [3, 4]]}, 'expected': [1, 3]}]

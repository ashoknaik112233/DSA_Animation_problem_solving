# Brute force: label propagation over the edges until stable
# Time: O(V * E)
# Space: O(V)


def solve(n, edges):
    label = list(range(n))
    changed = True
    while changed:
        changed = False
        for u, v in edges:
            low = min(label[u], label[v])
            if label[u] != low or label[v] != low:
                label[u] = label[v] = low
                changed = True
    return len(set(label))


# ---- cases ----
cases = [{'input': {'n': 5, 'edges': [[0, 1], [1, 2], [3, 4]]}, 'expected': 2},
 {'input': {'n': 4, 'edges': []}, 'expected': 4},
 {'input': {'n': 4, 'edges': [[0, 1], [1, 2], [2, 3]]}, 'expected': 1}]

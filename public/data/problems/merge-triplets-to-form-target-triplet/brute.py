# Brute force: merge every subset of triplets
# Time: O(n * 2^n)
# Space: O(1)


def solve(triplets, target):
    n = len(triplets)
    for mask in range(1, 1 << n):
        merged = [0, 0, 0]
        for i in range(n):
            if mask >> i & 1:
                merged = [max(a, b) for a, b in zip(merged, triplets[i])]
        if merged == target:
            return True
    return False


# ---- cases ----
cases = [{'input': {'triplets': [[1, 4, 2], [3, 2, 1], [2, 4, 5], [1, 1, 3]], 'target': [3, 4, 3]},
  'expected': True},
 {'input': {'triplets': [[5, 1, 1], [1, 2, 3]], 'target': [4, 2, 3]}, 'expected': False},
 {'input': {'triplets': [[2, 3, 4]], 'target': [2, 3, 4]}, 'expected': True}]

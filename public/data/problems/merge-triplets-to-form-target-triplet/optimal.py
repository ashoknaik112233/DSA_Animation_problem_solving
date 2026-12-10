# Optimal: merge every usable triplet in one pass
# Time: O(n)
# Space: O(1)


def solve(triplets, target):
    best = [0, 0, 0]
    for a, b, c in triplets:
        if a <= target[0] and b <= target[1] and c <= target[2]:
            best = [max(best[0], a), max(best[1], b), max(best[2], c)]
    return best == target


# ---- cases ----
cases = [{'input': {'triplets': [[1, 4, 2], [3, 2, 1], [2, 4, 5], [1, 1, 3]], 'target': [3, 4, 3]},
  'expected': True},
 {'input': {'triplets': [[5, 1, 1], [1, 2, 3]], 'target': [4, 2, 3]}, 'expected': False},
 {'input': {'triplets': [[2, 3, 4]], 'target': [2, 3, 4]}, 'expected': True}]

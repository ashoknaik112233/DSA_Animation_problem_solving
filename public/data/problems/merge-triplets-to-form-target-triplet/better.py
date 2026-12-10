# Better: find a usable triplet matching each position
# Time: O(3n)
# Space: O(1)


def solve(triplets, target):
    for pos in range(3):
        found = False
        for t in triplets:
            if all(t[k] <= target[k] for k in range(3)) and t[pos] == target[pos]:
                found = True
                break
        if not found:
            return False
    return True


# ---- cases ----
cases = [{'input': {'triplets': [[1, 4, 2], [3, 2, 1], [2, 4, 5], [1, 1, 3]], 'target': [3, 4, 3]},
  'expected': True},
 {'input': {'triplets': [[5, 1, 1], [1, 2, 3]], 'target': [4, 2, 3]}, 'expected': False},
 {'input': {'triplets': [[2, 3, 4]], 'target': [2, 3, 4]}, 'expected': True}]

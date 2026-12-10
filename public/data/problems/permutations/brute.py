# Brute force: every length-n sequence, keep those without repeats
# Time: O(n^n * n)
# Space: O(n * n!) for the output
from itertools import product


def solve(nums):
    out = []
    for seq in product(nums, repeat=len(nums)):
        if len(set(seq)) == len(nums):
            out.append(list(seq))
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'nums': [1, 2, 3]},
  'expected': [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]},
 {'input': {'nums': [5, 8]}, 'expected': [[5, 8], [8, 5]]},
 {'input': {'nums': [4]}, 'expected': [[4]]}]

# Optimal: XOR of all indices and values
# Time: O(n)
# Space: O(1)


def solve(nums):
    acc = len(nums)
    for i, x in enumerate(nums):
        acc ^= i ^ x
    return acc


# ---- cases ----
cases = [{'input': {'nums': [0, 4, 1, 2]}, 'expected': 3},
 {'input': {'nums': [1]}, 'expected': 0},
 {'input': {'nums': [0, 1]}, 'expected': 2}]

# Optimal: XOR everything
# Time: O(n)
# Space: O(1)


def solve(nums):
    acc = 0
    for x in nums:
        acc ^= x
    return acc


# ---- cases ----
cases = [{'input': {'nums': [7, 3, 5, 3, 7]}, 'expected': 5},
 {'input': {'nums': [1]}, 'expected': 1},
 {'input': {'nums': [-2, 9, 9]}, 'expected': -2}]

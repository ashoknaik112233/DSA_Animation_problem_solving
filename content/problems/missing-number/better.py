# Better: a set of the numbers present
# Time: O(n)
# Space: O(n)


def solve(nums):
    present = set(nums)
    for candidate in range(len(nums) + 1):
        if candidate not in present:
            return candidate
    return -1


# ---- cases ----
cases = [{'input': {'nums': [0, 4, 1, 2]}, 'expected': 3},
 {'input': {'nums': [1]}, 'expected': 0},
 {'input': {'nums': [0, 1]}, 'expected': 2}]

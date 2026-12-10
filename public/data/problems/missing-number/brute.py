# Brute force: scan the list for every candidate
# Time: O(n^2)
# Space: O(1)


def solve(nums):
    for candidate in range(len(nums) + 1):
        if candidate not in nums:
            return candidate
    return -1


# ---- cases ----
cases = [{'input': {'nums': [0, 4, 1, 2]}, 'expected': 3},
 {'input': {'nums': [1]}, 'expected': 0},
 {'input': {'nums': [0, 1]}, 'expected': 2}]

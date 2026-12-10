# Brute force: count each number with a full scan
# Time: O(n^2)
# Space: O(1)


def solve(nums):
    for x in nums:
        if nums.count(x) == 1:
            return x
    return None


# ---- cases ----
cases = [{'input': {'nums': [7, 3, 5, 3, 7]}, 'expected': 5},
 {'input': {'nums': [1]}, 'expected': 1},
 {'input': {'nums': [-2, 9, 9]}, 'expected': -2}]

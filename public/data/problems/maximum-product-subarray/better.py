# Better: running product from each start
# Time: O(n^2)
# Space: O(1)


def solve(nums):
    best = nums[0]
    for i in range(len(nums)):
        prod = 1
        for j in range(i, len(nums)):
            prod *= nums[j]
            best = max(best, prod)
    return best


# ---- cases ----
cases = [{'input': {'nums': [-1, 4, -3, 0, 5]}, 'expected': 12},
 {'input': {'nums': [-2]}, 'expected': -2},
 {'input': {'nums': [0, -3, -2]}, 'expected': 6}]

# Better: the same recursion with a memo
# Time: O(n)
# Space: O(n)


def solve(nums):
    n = len(nums)
    if n == 1:
        return nums[0]
    memo = {}

    def rob(i, first):
        if i >= n or (i == n - 1 and first):
            return 0
        if (i, first) not in memo:
            memo[(i, first)] = max(rob(i + 1, first), nums[i] + rob(i + 2, first or i == 0))
        return memo[(i, first)]

    return rob(0, False)


# ---- cases ----
cases = [{'input': {'nums': [4, 2, 6, 5]}, 'expected': 10},
 {'input': {'nums': [7, 3, 9]}, 'expected': 9},
 {'input': {'nums': [1]}, 'expected': 1}]

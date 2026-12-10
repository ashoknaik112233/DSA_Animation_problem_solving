# Better: take-or-skip recursion with a memo
# Time: O(n)
# Space: O(n)


def solve(nums):
    memo = {}

    def rob(i):
        if i >= len(nums):
            return 0
        if i not in memo:
            memo[i] = max(rob(i + 1), nums[i] + rob(i + 2))
        return memo[i]

    return rob(0)


# ---- cases ----
cases = [{'input': {'nums': [6, 1, 2, 8, 3]}, 'expected': 14},
 {'input': {'nums': [5]}, 'expected': 5},
 {'input': {'nums': [3, 10, 3, 1, 10]}, 'expected': 20}]

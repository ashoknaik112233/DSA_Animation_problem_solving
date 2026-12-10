# Better: dp[i] = longest increasing subsequence ending at i
# Time: O(n^2)
# Space: O(n)


def solve(nums):
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
    return max(dp)


# ---- cases ----
cases = [{'input': {'nums': [4, 10, 4, 3, 8, 9]}, 'expected': 3},
 {'input': {'nums': [7, 7, 7]}, 'expected': 1},
 {'input': {'nums': [1, 2, 3]}, 'expected': 3}]

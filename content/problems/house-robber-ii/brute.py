# Brute force: recursion that remembers whether house 0 was taken
# Time: O(2^n)
# Space: O(n)


def solve(nums):
    n = len(nums)
    if n == 1:
        return nums[0]

    def rob(i, first):
        if i >= n or (i == n - 1 and first):
            return 0
        return max(rob(i + 1, first), nums[i] + rob(i + 2, first or i == 0))

    return rob(0, False)


# ---- cases ----
cases = [{'input': {'nums': [4, 2, 6, 5]}, 'expected': 10},
 {'input': {'nums': [7, 3, 9]}, 'expected': 9},
 {'input': {'nums': [1]}, 'expected': 1}]

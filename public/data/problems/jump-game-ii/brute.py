# Brute force: recursion over every landing stone
# Time: exponential
# Space: O(n)


def solve(nums):
    last = len(nums) - 1

    def fewest(i):
        if i >= last:
            return 0
        best = float("inf")
        for step in range(1, nums[i] + 1):
            best = min(best, 1 + fewest(i + step))
        return best

    return fewest(0)


# ---- cases ----
cases = [{'input': {'nums': [2, 1, 2, 1, 3, 1]}, 'expected': 3},
 {'input': {'nums': [0]}, 'expected': 0},
 {'input': {'nums': [4, 1, 1, 1, 1]}, 'expected': 1}]

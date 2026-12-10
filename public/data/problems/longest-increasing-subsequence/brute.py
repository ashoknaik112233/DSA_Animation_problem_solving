# Brute force: take-or-skip recursion over every subsequence
# Time: O(2^n)
# Space: O(n)


def solve(nums):
    def longest(i, last):
        if i == len(nums):
            return 0
        best = longest(i + 1, last)
        if nums[i] > last:
            best = max(best, 1 + longest(i + 1, nums[i]))
        return best

    return longest(0, float("-inf"))


# ---- cases ----
cases = [{'input': {'nums': [4, 10, 4, 3, 8, 9]}, 'expected': 3},
 {'input': {'nums': [7, 7, 7]}, 'expected': 1},
 {'input': {'nums': [1, 2, 3]}, 'expected': 3}]

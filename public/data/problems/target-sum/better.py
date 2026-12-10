# Better: memoise on (index, running total)
# Time: O(n * sum)
# Space: O(n * sum)


def solve(nums, target):
    memo = {}

    def count(i, total):
        if i == len(nums):
            return 1 if total == target else 0
        if (i, total) not in memo:
            memo[(i, total)] = count(i + 1, total + nums[i]) + count(i + 1, total - nums[i])
        return memo[(i, total)]

    return count(0, 0)


# ---- cases ----
cases = [{'input': {'nums': [2, 1, 1, 2], 'target': 0}, 'expected': 4},
 {'input': {'nums': [1], 'target': 2}, 'expected': 0},
 {'input': {'nums': [3, 3], 'target': 0}, 'expected': 2}]

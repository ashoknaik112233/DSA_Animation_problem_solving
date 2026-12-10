# Optimal: two straight passes (without first, without last)
# Time: O(n)
# Space: O(1)


def solve(nums):
    if len(nums) == 1:
        return nums[0]

    def line(houses):
        prev2 = prev = 0
        for x in houses:
            prev2, prev = prev, max(prev, prev2 + x)
        return prev

    return max(line(nums[1:]), line(nums[:-1]))


# ---- cases ----
cases = [{'input': {'nums': [4, 2, 6, 5]}, 'expected': 10},
 {'input': {'nums': [7, 3, 9]}, 'expected': 9},
 {'input': {'nums': [1]}, 'expected': 1}]

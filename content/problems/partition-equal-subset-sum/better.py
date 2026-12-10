# Better: memoise on (index, remaining)
# Time: O(n * target)
# Space: O(n * target)


def solve(nums):
    total = sum(nums)
    if total % 2:
        return False
    memo = {}

    def reach(i, remaining):
        if remaining == 0:
            return True
        if i == len(nums) or remaining < 0:
            return False
        if (i, remaining) not in memo:
            memo[(i, remaining)] = reach(i + 1, remaining - nums[i]) or reach(i + 1, remaining)
        return memo[(i, remaining)]

    return reach(0, total // 2)


# ---- cases ----
cases = [{'input': {'nums': [3, 1, 5, 9, 2]}, 'expected': True},
 {'input': {'nums': [2, 3, 4]}, 'expected': False},
 {'input': {'nums': [1, 2, 5]}, 'expected': False}]

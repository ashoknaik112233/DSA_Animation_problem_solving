# Brute force: try every jump from every stone
# Time: exponential
# Space: O(n)


def solve(nums):
    last = len(nums) - 1

    def can(i):
        if i >= last:
            return True
        for step in range(nums[i], 0, -1):
            if can(i + step):
                return True
        return False

    return can(0)


# ---- cases ----
cases = [{'input': {'nums': [1, 3, 0, 0, 2]}, 'expected': True},
 {'input': {'nums': [3, 1, 0, 0, 5]}, 'expected': False},
 {'input': {'nums': [0]}, 'expected': True}]

# Optimal: greedy farthest reach
# Time: O(n)
# Space: O(1)


def solve(nums):
    reach = 0
    for i, jump in enumerate(nums):
        if i > reach:
            return False
        reach = max(reach, i + jump)
    return True


# ---- cases ----
cases = [{'input': {'nums': [1, 3, 0, 0, 2]}, 'expected': True},
 {'input': {'nums': [3, 1, 0, 0, 5]}, 'expected': False},
 {'input': {'nums': [0]}, 'expected': True}]

# Optimal: count subsets with sum (total + target) / 2
# Time: O(n * P)
# Space: O(P)


def solve(nums, target):
    total = sum(nums)
    if (total + target) % 2 or abs(target) > total:
        return 0
    goal = (total + target) // 2
    ways = [1] + [0] * goal
    for x in nums:
        for s in range(goal, x - 1, -1):
            ways[s] += ways[s - x]
    return ways[goal]


# ---- cases ----
cases = [{'input': {'nums': [2, 1, 1, 2], 'target': 0}, 'expected': 4},
 {'input': {'nums': [1], 'target': 2}, 'expected': 0},
 {'input': {'nums': [3, 3], 'target': 0}, 'expected': 2}]

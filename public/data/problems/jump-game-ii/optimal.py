# Optimal: greedy BFS over windows of reachable stones
# Time: O(n)
# Space: O(1)


def solve(nums):
    jumps = end = far = 0
    for i in range(len(nums) - 1):
        far = max(far, i + nums[i])
        if i == end:
            jumps += 1
            end = far
    return jumps


# ---- cases ----
cases = [{'input': {'nums': [2, 1, 2, 1, 3, 1]}, 'expected': 3},
 {'input': {'nums': [0]}, 'expected': 0},
 {'input': {'nums': [4, 1, 1, 1, 1]}, 'expected': 1}]

# Better: DP over stones
# Time: O(n^2)
# Space: O(n)


def solve(nums):
    n = len(nums)
    jumps = [0] + [float("inf")] * (n - 1)
    for i in range(n):
        for j in range(i + 1, min(n, i + nums[i] + 1)):
            if jumps[i] + 1 < jumps[j]:
                jumps[j] = jumps[i] + 1
    return jumps[-1]


# ---- cases ----
cases = [{'input': {'nums': [2, 1, 2, 1, 3, 1]}, 'expected': 3},
 {'input': {'nums': [0]}, 'expected': 0},
 {'input': {'nums': [4, 1, 1, 1, 1]}, 'expected': 1}]

# Optimal: interval DP on the last balloon to burst
# Time: O(n^3)
# Space: O(n^2)


def solve(nums):
    vals = [1] + list(nums) + [1]
    n = len(vals)
    best = [[0] * n for _ in range(n)]
    for size in range(2, n):
        for l in range(n - size):
            r = l + size
            for k in range(l + 1, r):
                score = vals[l] * vals[k] * vals[r] + best[l][k] + best[k][r]
                if score > best[l][r]:
                    best[l][r] = score
    return best[0][n - 1]


# ---- cases ----
cases = [{'input': {'nums': [2, 4, 3]}, 'expected': 33},
 {'input': {'nums': [1, 5]}, 'expected': 10},
 {'input': {'nums': [5]}, 'expected': 5}]

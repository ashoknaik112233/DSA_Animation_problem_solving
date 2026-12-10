# Better: brute force pruned by the bound (j - i) * height[i]
# Time: O(n^2) worst case, usually much less
# Space: O(1)


def solve(height):
    n = len(height)
    best = 0
    for i in range(n):
        for j in range(n - 1, i, -1):
            if (j - i) * height[i] <= best:
                break
            area = (j - i) * min(height[i], height[j])
            best = max(best, area)
    return best


# ---- cases ----
cases = [
    {"input": {"height": [3, 7, 2, 6, 4, 8, 1, 5]}, "expected": 30},
    {"input": {"height": [5, 2, 6]}, "expected": 10},
    {"input": {"height": [4, 4]}, "expected": 4},
]

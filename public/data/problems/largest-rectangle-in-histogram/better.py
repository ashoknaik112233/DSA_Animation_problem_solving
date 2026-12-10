# Better: fix the left edge, extend right with a running minimum
# Time: O(n^2)
# Space: O(1)


def solve(heights):
    n = len(heights)
    best = 0
    for i in range(n):
        low = heights[i]
        for j in range(i, n):
            low = min(low, heights[j])
            best = max(best, low * (j - i + 1))
    return best


# ---- cases ----
cases = [{'input': {'heights': [3, 1, 4, 5, 2, 2]}, 'expected': 8},
 {'input': {'heights': [2, 2]}, 'expected': 4},
 {'input': {'heights': [6]}, 'expected': 6}]

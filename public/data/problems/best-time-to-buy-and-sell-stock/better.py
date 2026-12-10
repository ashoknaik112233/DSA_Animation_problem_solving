# Better: precompute the best selling price after each day
# Time: O(n)
# Space: O(n)


def solve(prices):
    n = len(prices)
    best_after = [0] * n
    for i in range(n - 2, -1, -1):
        best_after[i] = max(best_after[i + 1], prices[i + 1])
    best = 0
    for i in range(n - 1):
        best = max(best, best_after[i] - prices[i])
    return best


# ---- cases ----
cases = [
    {"input": {"prices": [9, 4, 6, 2, 8, 5, 7]}, "expected": 6},
    {"input": {"prices": [5, 4, 4, 1]}, "expected": 0},
    {"input": {"prices": [2, 9, 1, 5]}, "expected": 7},
]

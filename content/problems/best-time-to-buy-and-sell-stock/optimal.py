# Optimal: one pass with the lowest price so far
# Time: O(n)
# Space: O(1)


def solve(prices):
    lowest = float("inf")
    best = 0
    for price in prices:
        best = max(best, price - lowest)
        lowest = min(lowest, price)
    return best


# ---- cases ----
cases = [
    {"input": {"prices": [9, 4, 6, 2, 8, 5, 7]}, "expected": 6},
    {"input": {"prices": [5, 4, 4, 1]}, "expected": 0},
    {"input": {"prices": [2, 9, 1, 5]}, "expected": 7},
]

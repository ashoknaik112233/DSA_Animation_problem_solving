# Brute force: every buy day with every later sell day
# Time: O(n^2)
# Space: O(1)


def solve(prices):
    n = len(prices)
    best = 0
    for i in range(n):
        for j in range(i + 1, n):
            profit = prices[j] - prices[i]
            if profit > best:
                best = profit
    return best


# ---- cases ----
cases = [
    {"input": {"prices": [9, 4, 6, 2, 8, 5, 7]}, "expected": 6},
    {"input": {"prices": [5, 4, 4, 1]}, "expected": 0},
    {"input": {"prices": [2, 9, 1, 5]}, "expected": 7},
]

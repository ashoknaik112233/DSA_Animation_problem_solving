# Optimal: 1-D table, coins in the outer loop
# Time: O(coins * amount)
# Space: O(amount)


def solve(amount, coins):
    ways = [1] + [0] * amount
    for c in coins:
        for a in range(c, amount + 1):
            ways[a] += ways[a - c]
    return ways[amount]


# ---- cases ----
cases = [{'input': {'amount': 6, 'coins': [1, 3, 4]}, 'expected': 4},
 {'input': {'amount': 3, 'coins': [2]}, 'expected': 0},
 {'input': {'amount': 0, 'coins': [7]}, 'expected': 1}]

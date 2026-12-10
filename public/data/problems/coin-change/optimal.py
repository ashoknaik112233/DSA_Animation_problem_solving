# Optimal: bottom-up table from 0 to amount
# Time: O(amount * coins)
# Space: O(amount)


def solve(coins, amount):
    dp = [0] + [float("inf")] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
    return -1 if dp[amount] == float("inf") else dp[amount]


# ---- cases ----
cases = [{'input': {'coins': [1, 4, 5], 'amount': 8}, 'expected': 2},
 {'input': {'coins': [3], 'amount': 7}, 'expected': -1},
 {'input': {'coins': [2], 'amount': 0}, 'expected': 0}]

# Brute force: use the current coin again, or move on
# Time: exponential
# Space: O(amount)


def solve(amount, coins):
    def ways(i, remaining):
        if remaining == 0:
            return 1
        if i == len(coins) or remaining < 0:
            return 0
        return ways(i, remaining - coins[i]) + ways(i + 1, remaining)

    return ways(0, amount)


# ---- cases ----
cases = [{'input': {'amount': 6, 'coins': [1, 3, 4]}, 'expected': 4},
 {'input': {'amount': 3, 'coins': [2]}, 'expected': 0},
 {'input': {'amount': 0, 'coins': [7]}, 'expected': 1}]

# Better: memoise on (coin index, remaining)
# Time: O(coins * amount)
# Space: O(coins * amount)


def solve(amount, coins):
    memo = {}

    def ways(i, remaining):
        if remaining == 0:
            return 1
        if i == len(coins) or remaining < 0:
            return 0
        if (i, remaining) not in memo:
            memo[(i, remaining)] = ways(i, remaining - coins[i]) + ways(i + 1, remaining)
        return memo[(i, remaining)]

    return ways(0, amount)


# ---- cases ----
cases = [{'input': {'amount': 6, 'coins': [1, 3, 4]}, 'expected': 4},
 {'input': {'amount': 3, 'coins': [2]}, 'expected': 0},
 {'input': {'amount': 0, 'coins': [7]}, 'expected': 1}]

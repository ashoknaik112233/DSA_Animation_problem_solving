# Better: recursion with a memo on the amount
# Time: O(amount * coins)
# Space: O(amount)


def solve(coins, amount):
    memo = {0: 0}

    def fewest(a):
        if a in memo:
            return memo[a]
        best = float("inf")
        for c in coins:
            if c <= a:
                best = min(best, 1 + fewest(a - c))
        memo[a] = best
        return best

    result = fewest(amount)
    return -1 if result == float("inf") else result


# ---- cases ----
cases = [{'input': {'coins': [1, 4, 5], 'amount': 8}, 'expected': 2},
 {'input': {'coins': [3], 'amount': 7}, 'expected': -1},
 {'input': {'coins': [2], 'amount': 0}, 'expected': 0}]

# Better: memoise on (day, holding)
# Time: O(n)
# Space: O(n)


def solve(prices):
    memo = {}

    def best(day, holding):
        if day >= len(prices):
            return 0
        if (day, holding) not in memo:
            wait = best(day + 1, holding)
            if holding:
                memo[(day, holding)] = max(wait, prices[day] + best(day + 2, False))
            else:
                memo[(day, holding)] = max(wait, -prices[day] + best(day + 1, True))
        return memo[(day, holding)]

    return best(0, False)


# ---- cases ----
cases = [{'input': {'prices': [1, 4, 2, 7, 1, 5]}, 'expected': 7},
 {'input': {'prices': [5]}, 'expected': 0},
 {'input': {'prices': [1, 2, 3]}, 'expected': 2}]

# Brute force: recursion over days with a holding flag
# Time: O(2^n)
# Space: O(n)


def solve(prices):
    def best(day, holding):
        if day >= len(prices):
            return 0
        wait = best(day + 1, holding)
        if holding:
            return max(wait, prices[day] + best(day + 2, False))
        return max(wait, -prices[day] + best(day + 1, True))

    return best(0, False)


# ---- cases ----
cases = [{'input': {'prices': [1, 4, 2, 7, 1, 5]}, 'expected': 7},
 {'input': {'prices': [5]}, 'expected': 0},
 {'input': {'prices': [1, 2, 3]}, 'expected': 2}]

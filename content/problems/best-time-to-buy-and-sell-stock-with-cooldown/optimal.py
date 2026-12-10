# Optimal: three-state machine with running values
# Time: O(n)
# Space: O(1)


def solve(prices):
    hold, sold, rest = float("-inf"), float("-inf"), 0
    for p in prices:
        hold, sold, rest = max(hold, rest - p), hold + p, max(rest, sold)
    return max(sold, rest)


# ---- cases ----
cases = [{'input': {'prices': [1, 4, 2, 7, 1, 5]}, 'expected': 7},
 {'input': {'prices': [5]}, 'expected': 0},
 {'input': {'prices': [1, 2, 3]}, 'expected': 2}]

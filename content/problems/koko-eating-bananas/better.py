# Better: start at the lowest speed that could possibly work
# Time: O((max(piles) - total / h) * n)
# Space: O(1)


def solve(piles, h):
    k = max(1, (sum(piles) + h - 1) // h)
    while True:
        hours = 0
        for p in piles:
            hours += (p + k - 1) // k
        if hours <= h:
            return k
        k += 1


# ---- cases ----
cases = [{'input': {'piles': [3, 6, 7, 11], 'h': 8}, 'expected': 4},
 {'input': {'piles': [9, 4], 'h': 2}, 'expected': 9},
 {'input': {'piles': [5, 5, 5], 'h': 6}, 'expected': 3}]

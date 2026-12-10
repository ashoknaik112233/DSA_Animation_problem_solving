# Optimal: binary search on the speed
# Time: O(n log max(piles))
# Space: O(1)


def solve(piles, h):
    lo, hi = 1, max(piles)
    while lo < hi:
        mid = (lo + hi) // 2
        hours = 0
        for p in piles:
            hours += (p + mid - 1) // mid
        if hours <= h:
            hi = mid
        else:
            lo = mid + 1
    return lo


# ---- cases ----
cases = [{'input': {'piles': [3, 6, 7, 11], 'h': 8}, 'expected': 4},
 {'input': {'piles': [9, 4], 'h': 2}, 'expected': 9},
 {'input': {'piles': [5, 5, 5], 'h': 6}, 'expected': 3}]

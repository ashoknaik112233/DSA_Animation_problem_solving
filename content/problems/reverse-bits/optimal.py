# Optimal: swap halves, quarters, ... with masks (5 steps)
# Time: O(log 32)
# Space: O(1)


def solve(n):
    n = ((n >> 16) | (n << 16)) & 0xFFFFFFFF
    n = ((n & 0xFF00FF00) >> 8) | ((n & 0x00FF00FF) << 8)
    n = ((n & 0xF0F0F0F0) >> 4) | ((n & 0x0F0F0F0F) << 4)
    n = ((n & 0xCCCCCCCC) >> 2) | ((n & 0x33333333) << 2)
    n = ((n & 0xAAAAAAAA) >> 1) | ((n & 0x55555555) << 1)
    return n


# ---- cases ----
cases = [{'input': {'n': 1}, 'expected': 2147483648},
 {'input': {'n': 6}, 'expected': 1610612736},
 {'input': {'n': 0}, 'expected': 0}]

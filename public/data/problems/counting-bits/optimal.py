# Optimal: bits[i] = bits[i >> 1] + (i & 1)
# Time: O(n)
# Space: O(1) extra


def solve(n):
    bits = [0] * (n + 1)
    for i in range(1, n + 1):
        bits[i] = bits[i >> 1] + (i & 1)
    return bits


# ---- cases ----
cases = [{'input': {'n': 5}, 'expected': [0, 1, 1, 2, 1, 2]},
 {'input': {'n': 0}, 'expected': [0]},
 {'input': {'n': 2}, 'expected': [0, 1, 1]}]

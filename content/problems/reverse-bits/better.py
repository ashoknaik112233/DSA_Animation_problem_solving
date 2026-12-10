# Better: move bits one at a time, 32 times
# Time: O(32)
# Space: O(1)


def solve(n):
    result = 0
    for _ in range(32):
        result = (result << 1) | (n & 1)
        n >>= 1
    return result


# ---- cases ----
cases = [{'input': {'n': 1}, 'expected': 2147483648},
 {'input': {'n': 6}, 'expected': 1610612736},
 {'input': {'n': 0}, 'expected': 0}]

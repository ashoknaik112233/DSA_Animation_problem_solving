# Brute force: reverse the 32-character binary string
# Time: O(32)
# Space: O(32)


def solve(n):
    text = format(n, "032b")
    return int(text[::-1], 2)


# ---- cases ----
cases = [{'input': {'n': 1}, 'expected': 2147483648},
 {'input': {'n': 6}, 'expected': 1610612736},
 {'input': {'n': 0}, 'expected': 0}]

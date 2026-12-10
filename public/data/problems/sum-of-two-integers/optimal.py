# Optimal: XOR for the sum, AND-shift for the carry
# Time: O(longest carry chain), at most 32 rounds
# Space: O(1)
MASK = 0xFFFFFFFF


def solve(a, b):
    a, b = a & MASK, b & MASK
    while b:
        a, b = (a ^ b) & MASK, ((a & b) << 1) & MASK
    return a if a < 1 << 31 else a ^ ~MASK


# ---- cases ----
cases = [{'input': {'a': 5, 'b': 9}, 'expected': 14},
 {'input': {'a': -3, 'b': 7}, 'expected': 4},
 {'input': {'a': -2, 'b': -6}, 'expected': -8}]

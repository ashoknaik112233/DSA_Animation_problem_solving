# Better: 32-bit ripple-carry adder
# Time: O(32)
# Space: O(1)


def solve(a, b):
    result, carry = 0, 0
    for i in range(32):
        x, y = a >> i & 1, b >> i & 1
        result |= (x ^ y ^ carry) << i
        carry = (x & y) | (carry & (x ^ y))
    return result if result < 1 << 31 else result ^ ~0xFFFFFFFF


# ---- cases ----
cases = [{'input': {'a': 5, 'b': 9}, 'expected': 14},
 {'input': {'a': -3, 'b': 7}, 'expected': 4},
 {'input': {'a': -2, 'b': -6}, 'expected': -8}]

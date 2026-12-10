# Better: add with a carry into a new list
# Time: O(n)
# Space: O(n)


def solve(digits):
    out = []
    carry = 1
    for d in reversed(digits):
        carry, d = divmod(d + carry, 10)
        out.append(d)
    if carry:
        out.append(carry)
    return out[::-1]


# ---- cases ----
cases = [{'input': {'digits': [4, 9, 9]}, 'expected': [5, 0, 0]},
 {'input': {'digits': [9]}, 'expected': [1, 0]},
 {'input': {'digits': [0]}, 'expected': [1]}]

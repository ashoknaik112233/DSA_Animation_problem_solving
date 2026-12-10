# Brute force: every way to place cuts, keep all-palindrome splits
# Time: O(n * 2^n)
# Space: O(n)


def solve(s):
    n = len(s)
    out = []
    for mask in range(1 << (n - 1)):
        pieces, start = [], 0
        for i in range(n - 1):
            if mask >> i & 1:
                pieces.append(s[start:i + 1])
                start = i + 1
        pieces.append(s[start:])
        if all(p == p[::-1] for p in pieces):
            out.append(pieces)
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'s': 'abba'}, 'expected': [['a', 'b', 'b', 'a'], ['a', 'bb', 'a'], ['abba']]},
 {'input': {'s': 'xyx'}, 'expected': [['x', 'y', 'x'], ['xyx']]},
 {'input': {'s': 'q'}, 'expected': [['q']]}]

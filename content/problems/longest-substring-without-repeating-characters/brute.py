# Brute force: test every substring for repeated characters
# Time: O(n^3)
# Space: O(min(n, alphabet))


def solve(s):
    n = len(s)
    best = 0
    for i in range(n):
        for j in range(i, n):
            seen = set()
            unique = True
            for k in range(i, j + 1):
                if s[k] in seen:
                    unique = False
                    break
                seen.add(s[k])
            if unique:
                best = max(best, j - i + 1)
    return best


# ---- cases ----
cases = [
    {"input": {"s": "tracker"}, "expected": 6},
    {"input": {"s": "zzzz"}, "expected": 1},
    {"input": {"s": "abba"}, "expected": 2},
]

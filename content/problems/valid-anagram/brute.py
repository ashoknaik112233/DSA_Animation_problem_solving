# Brute force: find an unused partner in t for every letter of s
# Time: O(n^2)
# Space: O(n)


def solve(s, t):
    if len(s) != len(t):
        return False
    used = [False] * len(t)
    for ch in s:
        found = False
        for j in range(len(t)):
            if not used[j] and t[j] == ch:
                used[j] = True
                found = True
                break
        if not found:
            return False
    return True


# ---- cases ----
cases = [
    {"input": {"s": "stressed", "t": "desserts"}, "expected": True},
    {"input": {"s": "hello", "t": "hollo"}, "expected": False},
    {"input": {"s": "ab", "t": "a"}, "expected": False},
]

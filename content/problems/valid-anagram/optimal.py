# Optimal: count letters up for s and down for t
# Time: O(n)
# Space: O(1)  (at most 26 keys)


def solve(s, t):
    if len(s) != len(t):
        return False
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1
    for ch in t:
        if count.get(ch, 0) == 0:
            return False
        count[ch] -= 1
    return True


# ---- cases ----
cases = [
    {"input": {"s": "stressed", "t": "desserts"}, "expected": True},
    {"input": {"s": "hello", "t": "hollo"}, "expected": False},
    {"input": {"s": "ab", "t": "a"}, "expected": False},
]

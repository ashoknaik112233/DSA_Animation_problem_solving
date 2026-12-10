# Better: sort both strings and compare
# Time: O(n log n)
# Space: O(n)


def solve(s, t):
    if len(s) != len(t):
        return False
    a = sorted(s)
    b = sorted(t)
    return a == b


# ---- cases ----
cases = [
    {"input": {"s": "stressed", "t": "desserts"}, "expected": True},
    {"input": {"s": "hello", "t": "hollo"}, "expected": False},
    {"input": {"s": "ab", "t": "a"}, "expected": False},
]

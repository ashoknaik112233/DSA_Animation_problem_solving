# Optimal: sliding window that jumps using each character's last index
# Time: O(n)
# Space: O(min(n, alphabet))


def solve(s):
    last = {}
    left = 0
    best = 0
    for right, ch in enumerate(s):
        if ch in last:
            left = max(left, last[ch] + 1)
        last[ch] = right
        best = max(best, right - left + 1)
    return best


# ---- cases ----
cases = [
    {"input": {"s": "tracker"}, "expected": 6},
    {"input": {"s": "zzzz"}, "expected": 1},
    {"input": {"s": "abba"}, "expected": 2},
]

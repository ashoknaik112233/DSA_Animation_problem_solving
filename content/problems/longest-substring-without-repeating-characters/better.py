# Better: sliding window with a set, shrinking one step at a time
# Time: O(n)  (each character enters and leaves once)
# Space: O(min(n, alphabet))


def solve(s):
    window = set()
    left = 0
    best = 0
    for right in range(len(s)):
        while s[right] in window:
            window.remove(s[left])
            left += 1
        window.add(s[right])
        best = max(best, right - left + 1)
    return best


# ---- cases ----
cases = [
    {"input": {"s": "tracker"}, "expected": 6},
    {"input": {"s": "zzzz"}, "expected": 1},
    {"input": {"s": "abba"}, "expected": 2},
]

# Better: one cleaned copy, compared with two pointers
# Time: O(n)
# Space: O(n)  (one extra copy)


def solve(s):
    cleaned = [ch.lower() for ch in s if ch.isalnum()]
    left, right = 0, len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True


# ---- cases ----
cases = [
    {"input": {"s": "Never odd, or even!"}, "expected": True},
    {"input": {"s": "Step on a cat"}, "expected": False},
    {"input": {"s": ".,!"}, "expected": True},
]

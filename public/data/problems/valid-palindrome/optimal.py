# Optimal: two pointers on the original string, skipping symbols
# Time: O(n)
# Space: O(1)


def solve(s):
    left, right = 0, len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
        elif not s[right].isalnum():
            right -= 1
        elif s[left].lower() != s[right].lower():
            return False
        else:
            left += 1
            right -= 1
    return True


# ---- cases ----
cases = [
    {"input": {"s": "Never odd, or even!"}, "expected": True},
    {"input": {"s": "Step on a cat"}, "expected": False},
    {"input": {"s": ".,!"}, "expected": True},
]

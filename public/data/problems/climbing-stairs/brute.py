# Brute force: plain recursion on the last move
# Time: O(2^n)
# Space: O(n)  (call stack)


def solve(n):
    def ways(k):
        if k <= 1:
            return 1
        return ways(k - 1) + ways(k - 2)

    return ways(n)


# ---- cases ----
cases = [
    {"input": {"n": 5}, "expected": 8},
    {"input": {"n": 1}, "expected": 1},
    {"input": {"n": 4}, "expected": 5},
]

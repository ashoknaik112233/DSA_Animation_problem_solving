# Optimal: bottom-up with two rolling variables
# Time: O(n)
# Space: O(1)


def solve(n):
    prev, cur = 1, 1
    for _ in range(2, n + 1):
        prev, cur = cur, prev + cur
    return cur


# ---- cases ----
cases = [
    {"input": {"n": 5}, "expected": 8},
    {"input": {"n": 1}, "expected": 1},
    {"input": {"n": 4}, "expected": 5},
]

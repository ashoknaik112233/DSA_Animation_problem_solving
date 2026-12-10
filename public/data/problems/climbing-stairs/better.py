# Better: recursion with a memo so each k is solved once
# Time: O(n)
# Space: O(n)


def solve(n):
    memo = {}

    def ways(k):
        if k <= 1:
            return 1
        if k in memo:
            return memo[k]
        memo[k] = ways(k - 1) + ways(k - 2)
        return memo[k]

    return ways(n)


# ---- cases ----
cases = [
    {"input": {"n": 5}, "expected": 8},
    {"input": {"n": 1}, "expected": 1},
    {"input": {"n": 4}, "expected": 5},
]

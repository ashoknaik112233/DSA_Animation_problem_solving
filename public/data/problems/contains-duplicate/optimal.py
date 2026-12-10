# Optimal: remember every value in a set
# Time: O(n)
# Space: O(n)


def solve(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False


# ---- cases ----
cases = [
    {"input": {"nums": [8, 3, 5, 1, 9, 5]}, "expected": True},
    {"input": {"nums": [2, 7, 4, 6]}, "expected": False},
    {"input": {"nums": [0, -1, 0]}, "expected": True},
]

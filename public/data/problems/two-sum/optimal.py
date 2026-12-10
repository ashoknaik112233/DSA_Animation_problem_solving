# Optimal: one pass with a value -> index map
# Time: O(n)
# Space: O(n)


def solve(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], i]
        seen[x] = i
    return []


# ---- cases ----
def normalize(pair):
    return sorted(pair)


cases = [
    {"input": {"nums": [10, 3, 17, 8, 1, 14, 21, 6], "target": 7}, "expected": [4, 7]},
    {"input": {"nums": [4, 9, 1, 6], "target": 7}, "expected": [2, 3]},
        {"input": {"nums": [-3, 4, 3, 90], "target": 0}, "expected": [0, 2]},
]

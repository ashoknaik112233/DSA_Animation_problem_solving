# Better: sort positions by value, then close in with two pointers
# Time: O(n log n)
# Space: O(n)


def solve(nums, target):
    order = sorted(range(len(nums)), key=lambda k: nums[k])
    left, right = 0, len(order) - 1
    while left < right:
        total = nums[order[left]] + nums[order[right]]
        if total == target:
            return sorted([order[left], order[right]])
        if total < target:
            left += 1
        else:
            right -= 1
    return []


# ---- cases ----
def normalize(pair):
    return sorted(pair)


cases = [
    {"input": {"nums": [10, 3, 17, 8, 1, 14, 21, 6], "target": 7}, "expected": [4, 7]},
    {"input": {"nums": [4, 9, 1, 6], "target": 7}, "expected": [2, 3]},
        {"input": {"nums": [-3, 4, 3, 90], "target": 0}, "expected": [0, 2]},
]

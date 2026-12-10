# Optimal: two pointers, always move the shorter plank
# Time: O(n)
# Space: O(1)


def solve(height):
    left, right = 0, len(height) - 1
    best = 0
    while left < right:
        area = (right - left) * min(height[left], height[right])
        best = max(best, area)
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    return best


# ---- cases ----
cases = [
    {"input": {"height": [3, 7, 2, 6, 4, 8, 1, 5]}, "expected": 30},
    {"input": {"height": [5, 2, 6]}, "expected": 10},
    {"input": {"height": [4, 4]}, "expected": 4},
]

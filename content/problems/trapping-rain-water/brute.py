# Brute force: for each column scan both sides for the tallest pillar
# Time: O(n^2)
# Space: O(1)


def solve(height):
    n = len(height)
    water = 0
    for i in range(n):
        left = max(height[:i + 1])
        right = max(height[i:])
        water += min(left, right) - height[i]
    return water


# ---- cases ----
cases = [{'input': {'height': [3, 0, 2, 0, 4, 1, 2]}, 'expected': 8},
 {'input': {'height': [2, 1, 3]}, 'expected': 1},
 {'input': {'height': [5, 4, 1]}, 'expected': 0}]

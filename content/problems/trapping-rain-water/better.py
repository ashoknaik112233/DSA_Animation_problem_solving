# Better: prefix and suffix maxima arrays
# Time: O(n)
# Space: O(n)


def solve(height):
    n = len(height)
    if n == 0:
        return 0
    left_max = [0] * n
    right_max = [0] * n
    left_max[0] = height[0]
    for i in range(1, n):
        left_max[i] = max(left_max[i - 1], height[i])
    right_max[n - 1] = height[n - 1]
    for i in range(n - 2, -1, -1):
        right_max[i] = max(right_max[i + 1], height[i])
    water = 0
    for i in range(n):
        water += min(left_max[i], right_max[i]) - height[i]
    return water


# ---- cases ----
cases = [{'input': {'height': [3, 0, 2, 0, 4, 1, 2]}, 'expected': 8},
 {'input': {'height': [2, 1, 3]}, 'expected': 1},
 {'input': {'height': [5, 4, 1]}, 'expected': 0}]

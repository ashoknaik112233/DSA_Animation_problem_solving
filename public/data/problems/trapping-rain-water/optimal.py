# Optimal: two pointers with running maxima
# Time: O(n)
# Space: O(1)


def solve(height):
    l, r = 0, len(height) - 1
    left_max = right_max = 0
    water = 0
    while l <= r:
        left_max = max(left_max, height[l])
        right_max = max(right_max, height[r])
        if left_max <= right_max:
            water += left_max - height[l]
            l += 1
        else:
            water += right_max - height[r]
            r -= 1
    return water


# ---- cases ----
cases = [{'input': {'height': [3, 0, 2, 0, 4, 1, 2]}, 'expected': 8},
 {'input': {'height': [2, 1, 3]}, 'expected': 1},
 {'input': {'height': [5, 4, 1]}, 'expected': 0}]

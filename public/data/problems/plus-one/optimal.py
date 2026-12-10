# Optimal: in place, stop at the first digit that isn't 9
# Time: O(n) worst case
# Space: O(1) extra


def solve(digits):
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        digits[i] = 0
    return [1] + digits


# ---- cases ----
cases = [{'input': {'digits': [4, 9, 9]}, 'expected': [5, 0, 0]},
 {'input': {'digits': [9]}, 'expected': [1, 0]},
 {'input': {'digits': [0]}, 'expected': [1]}]

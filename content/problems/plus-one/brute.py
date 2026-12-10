# Brute force: convert to an integer and back
# Time: O(n)
# Space: O(n)


def solve(digits):
    value = 0
    for d in digits:
        value = value * 10 + d
    return [int(ch) for ch in str(value + 1)]


# ---- cases ----
cases = [{'input': {'digits': [4, 9, 9]}, 'expected': [5, 0, 0]},
 {'input': {'digits': [9]}, 'expected': [1, 0]},
 {'input': {'digits': [0]}, 'expected': [1]}]

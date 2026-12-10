# Brute force: step a by one, |b| times, with ~ tricks
# Time: O(|b|)
# Space: O(1)


def solve(a, b):
    while b > 0:
        a, b = -~a, ~-b
    while b < 0:
        a, b = ~-a, -~b
    return a


# ---- cases ----
cases = [{'input': {'a': 5, 'b': 9}, 'expected': 14},
 {'input': {'a': -3, 'b': 7}, 'expected': 4},
 {'input': {'a': -2, 'b': -6}, 'expected': -8}]

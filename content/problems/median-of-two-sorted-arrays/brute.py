# Brute force: concatenate and sort
# Time: O((m + n) log(m + n))
# Space: O(m + n)


def solve(a, b):
    merged = sorted(a + b)
    total = len(merged)
    mid = total // 2
    if total % 2 == 1:
        return float(merged[mid])
    return (merged[mid - 1] + merged[mid]) / 2


# ---- cases ----
cases = [{'input': {'a': [1, 4, 9], 'b': [2, 6]}, 'expected': 4.0},
 {'input': {'a': [3, 8], 'b': [5, 10]}, 'expected': 6.5},
 {'input': {'a': [], 'b': [7]}, 'expected': 7.0}]

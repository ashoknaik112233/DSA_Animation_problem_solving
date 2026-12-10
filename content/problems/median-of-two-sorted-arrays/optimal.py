# Optimal: binary search the split point in the shorter list
# Time: O(log min(m, n))
# Space: O(1)


def solve(a, b):
    if len(a) > len(b):
        a, b = b, a
    m, n = len(a), len(b)
    half = (m + n + 1) // 2
    lo, hi = 0, m
    inf = float("inf")
    while lo <= hi:
        i = (lo + hi) // 2
        j = half - i
        a_left = a[i - 1] if i > 0 else -inf
        a_right = a[i] if i < m else inf
        b_left = b[j - 1] if j > 0 else -inf
        b_right = b[j] if j < n else inf
        if a_left <= b_right and b_left <= a_right:
            if (m + n) % 2 == 1:
                return float(max(a_left, b_left))
            return (max(a_left, b_left) + min(a_right, b_right)) / 2
        if a_left > b_right:
            hi = i - 1
        else:
            lo = i + 1
    return 0.0


# ---- cases ----
cases = [{'input': {'a': [1, 4, 9], 'b': [2, 6]}, 'expected': 4.0},
 {'input': {'a': [3, 8], 'b': [5, 10]}, 'expected': 6.5},
 {'input': {'a': [], 'b': [7]}, 'expected': 7.0}]

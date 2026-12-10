# Optimal: expand around every centre
# Time: O(n^2)
# Space: O(1)


def solve(s):
    start, length = 0, 1
    for centre in range(2 * len(s) - 1):
        lo, hi = centre // 2, (centre + 1) // 2
        while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
            lo -= 1
            hi += 1
        if hi - lo - 1 > length:
            start, length = lo + 1, hi - lo - 1
    return s[start:start + length]


# ---- cases ----
cases = [{'input': {'s': 'tracecars'}, 'expected': 'racecar'},
 {'input': {'s': 'z'}, 'expected': 'z'},
 {'input': {'s': 'abccbd'}, 'expected': 'bccb'}]

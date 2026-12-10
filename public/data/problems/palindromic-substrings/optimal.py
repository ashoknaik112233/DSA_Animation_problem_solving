# Optimal: expand around every centre, count successful steps
# Time: O(n^2)
# Space: O(1)


def solve(s):
    count = 0
    for centre in range(2 * len(s) - 1):
        lo, hi = centre // 2, (centre + 1) // 2
        while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
            count += 1
            lo -= 1
            hi += 1
    return count


# ---- cases ----
cases = [{'input': {'s': 'aaa'}, 'expected': 6},
 {'input': {'s': 'abc'}, 'expected': 3},
 {'input': {'s': 'abba'}, 'expected': 6}]

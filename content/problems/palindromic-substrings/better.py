# Better: DP table filled by length, count true entries
# Time: O(n^2)
# Space: O(n^2)


def solve(s):
    n = len(s)
    pal = [[False] * n for _ in range(n)]
    count = 0
    for size in range(1, n + 1):
        for i in range(n - size + 1):
            j = i + size - 1
            if s[i] == s[j] and (size <= 2 or pal[i + 1][j - 1]):
                pal[i][j] = True
                count += 1
    return count


# ---- cases ----
cases = [{'input': {'s': 'aaa'}, 'expected': 6},
 {'input': {'s': 'abc'}, 'expected': 3},
 {'input': {'s': 'abba'}, 'expected': 6}]

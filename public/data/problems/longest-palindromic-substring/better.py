# Better: DP table of palindromic substrings, filled by length
# Time: O(n^2)
# Space: O(n^2)


def solve(s):
    n = len(s)
    pal = [[False] * n for _ in range(n)]
    start, length = 0, 1
    for size in range(1, n + 1):
        for i in range(n - size + 1):
            j = i + size - 1
            if s[i] == s[j] and (size <= 2 or pal[i + 1][j - 1]):
                pal[i][j] = True
                if size > length:
                    start, length = i, size
    return s[start:start + length]


# ---- cases ----
cases = [{'input': {'s': 'tracecars'}, 'expected': 'racecar'},
 {'input': {'s': 'z'}, 'expected': 'z'},
 {'input': {'s': 'abccbd'}, 'expected': 'bccb'}]

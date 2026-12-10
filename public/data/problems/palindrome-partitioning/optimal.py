# Optimal: palindrome table first, O(1) checks while backtracking
# Time: O(n * 2^n)
# Space: O(n^2) table


def solve(s):
    n = len(s)
    pal = [[False] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        for j in range(i, n):
            pal[i][j] = s[i] == s[j] and (j - i < 2 or pal[i + 1][j - 1])
    out = []
    path = []

    def build(start):
        if start == n:
            out.append(path[:])
            return
        for end in range(start, n):
            if pal[start][end]:
                path.append(s[start:end + 1])
                build(end + 1)
                path.pop()

    build(0)
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'s': 'abba'}, 'expected': [['a', 'b', 'b', 'a'], ['a', 'bb', 'a'], ['abba']]},
 {'input': {'s': 'xyx'}, 'expected': [['x', 'y', 'x'], ['xyx']]},
 {'input': {'s': 'q'}, 'expected': [['q']]}]

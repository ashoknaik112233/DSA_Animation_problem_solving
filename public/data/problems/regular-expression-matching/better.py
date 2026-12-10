# Better: memoise on (i, j)
# Time: O(m * n)
# Space: O(m * n)


def solve(s, p):
    memo = {}

    def match(i, j):
        if (i, j) in memo:
            return memo[(i, j)]
        if j == len(p):
            return i == len(s)
        first = i < len(s) and p[j] in (s[i], ".")
        if j + 1 < len(p) and p[j + 1] == "*":
            ans = match(i, j + 2) or (first and match(i + 1, j))
        else:
            ans = first and match(i + 1, j + 1)
        memo[(i, j)] = ans
        return ans

    return match(0, 0)


# ---- cases ----
cases = [{'input': {'s': 'abbb', 'p': 'ab*'}, 'expected': True},
 {'input': {'s': 'ac', 'p': '.*c'}, 'expected': True},
 {'input': {'s': 'aa', 'p': 'a'}, 'expected': False}]

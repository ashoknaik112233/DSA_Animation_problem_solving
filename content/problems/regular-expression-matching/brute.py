# Brute force: recursion over string and pattern positions
# Time: exponential in the worst case
# Space: O(m + n)


def solve(s, p):
    def match(i, j):
        if j == len(p):
            return i == len(s)
        first = i < len(s) and p[j] in (s[i], ".")
        if j + 1 < len(p) and p[j + 1] == "*":
            return match(i, j + 2) or (first and match(i + 1, j))
        return first and match(i + 1, j + 1)

    return match(0, 0)


# ---- cases ----
cases = [{'input': {'s': 'abbb', 'p': 'ab*'}, 'expected': True},
 {'input': {'s': 'ac', 'p': '.*c'}, 'expected': True},
 {'input': {'s': 'aa', 'p': 'a'}, 'expected': False}]

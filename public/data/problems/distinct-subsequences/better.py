# Better: memoise on (i, j)
# Time: O(m * n)
# Space: O(m * n)


def solve(s, t):
    memo = {}

    def ways(i, j):
        if j == len(t):
            return 1
        if i == len(s):
            return 0
        if (i, j) not in memo:
            total = ways(i + 1, j)
            if s[i] == t[j]:
                total += ways(i + 1, j + 1)
            memo[(i, j)] = total
        return memo[(i, j)]

    return ways(0, 0)


# ---- cases ----
cases = [{'input': {'s': 'banana', 't': 'ban'}, 'expected': 3},
 {'input': {'s': 'aaa', 't': 'a'}, 'expected': 3},
 {'input': {'s': 'abc', 't': 'abcd'}, 'expected': 0}]

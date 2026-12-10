# Brute force: use or skip each letter of s
# Time: O(2^m)
# Space: O(m)


def solve(s, t):
    def ways(i, j):
        if j == len(t):
            return 1
        if i == len(s):
            return 0
        total = ways(i + 1, j)
        if s[i] == t[j]:
            total += ways(i + 1, j + 1)
        return total

    return ways(0, 0)


# ---- cases ----
cases = [{'input': {'s': 'banana', 't': 'ban'}, 'expected': 3},
 {'input': {'s': 'aaa', 't': 'a'}, 'expected': 3},
 {'input': {'s': 'abc', 't': 'abcd'}, 'expected': 0}]

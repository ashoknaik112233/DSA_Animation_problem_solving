# Optimal: one row, updated right to left
# Time: O(m * n)
# Space: O(n)


def solve(s, t):
    ways = [1] + [0] * len(t)
    for ch in s:
        for j in range(len(t), 0, -1):
            if t[j - 1] == ch:
                ways[j] += ways[j - 1]
    return ways[len(t)]


# ---- cases ----
cases = [{'input': {'s': 'banana', 't': 'ban'}, 'expected': 3},
 {'input': {'s': 'aaa', 't': 'a'}, 'expected': 3},
 {'input': {'s': 'abc', 't': 'abcd'}, 'expected': 0}]

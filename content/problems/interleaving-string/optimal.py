# Optimal: bottom-up with a single row of booleans
# Time: O(m * n)
# Space: O(n)


def solve(s1, s2, s3):
    m, n = len(s1), len(s2)
    if m + n != len(s3):
        return False
    ok = [False] * (n + 1)
    for i in range(m + 1):
        for j in range(n + 1):
            if i == 0 and j == 0:
                ok[j] = True
            else:
                from_s1 = i > 0 and ok[j] and s1[i - 1] == s3[i + j - 1]
                from_s2 = j > 0 and ok[j - 1] and s2[j - 1] == s3[i + j - 1]
                ok[j] = from_s1 or from_s2
    return ok[n]


# ---- cases ----
cases = [{'input': {'s1': 'aab', 's2': 'axy', 's3': 'aaxaby'}, 'expected': True},
 {'input': {'s1': 'aab', 's2': 'axy', 's3': 'abaaxy'}, 'expected': False},
 {'input': {'s1': '', 's2': '', 's3': ''}, 'expected': True}]

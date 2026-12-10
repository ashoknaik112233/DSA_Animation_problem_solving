# Brute force: try s1 first, then s2, at every position
# Time: O(2^(m + n))
# Space: O(m + n)


def solve(s1, s2, s3):
    if len(s1) + len(s2) != len(s3):
        return False

    def can(i, j):
        if i + j == len(s3):
            return True
        if i < len(s1) and s1[i] == s3[i + j] and can(i + 1, j):
            return True
        return j < len(s2) and s2[j] == s3[i + j] and can(i, j + 1)

    return can(0, 0)


# ---- cases ----
cases = [{'input': {'s1': 'aab', 's2': 'axy', 's3': 'aaxaby'}, 'expected': True},
 {'input': {'s1': 'aab', 's2': 'axy', 's3': 'abaaxy'}, 'expected': False},
 {'input': {'s1': '', 's2': '', 's3': ''}, 'expected': True}]

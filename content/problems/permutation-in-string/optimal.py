# Optimal: count how many letters match and update it in O(1)
# Time: O(n)
# Space: O(26)


def solve(s1, s2):
    m = len(s1)
    if m > len(s2):
        return False
    diff = [0] * 26
    for ch in s1:
        diff[ord(ch) - 97] += 1
    matches = sum(1 for d in diff if d == 0)
    for i, ch in enumerate(s2):
        c = ord(ch) - 97
        diff[c] -= 1
        if diff[c] == 0:
            matches += 1
        elif diff[c] == -1:
            matches -= 1
        if i >= m:
            o = ord(s2[i - m]) - 97
            diff[o] += 1
            if diff[o] == 0:
                matches += 1
            elif diff[o] == 1:
                matches -= 1
        if matches == 26:
            return True
    return False


# ---- cases ----
cases = [{'input': {'s1': 'tea', 's2': 'bratealy'}, 'expected': True},
 {'input': {'s1': 'ab', 's2': 'axxb'}, 'expected': False},
 {'input': {'s1': 'aab', 's2': 'cbaa'}, 'expected': True}]

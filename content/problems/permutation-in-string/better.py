# Better: slide a window and compare letter-count tables
# Time: O(26 * n)
# Space: O(26)


def solve(s1, s2):
    m = len(s1)
    if m > len(s2):
        return False
    need = [0] * 26
    have = [0] * 26
    for ch in s1:
        need[ord(ch) - 97] += 1
    for i, ch in enumerate(s2):
        have[ord(ch) - 97] += 1
        if i >= m:
            have[ord(s2[i - m]) - 97] -= 1
        if have == need:
            return True
    return False


# ---- cases ----
cases = [{'input': {'s1': 'tea', 's2': 'bratealy'}, 'expected': True},
 {'input': {'s1': 'ab', 's2': 'axxb'}, 'expected': False},
 {'input': {'s1': 'aab', 's2': 'cbaa'}, 'expected': True}]

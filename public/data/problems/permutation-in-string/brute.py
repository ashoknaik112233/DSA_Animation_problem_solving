# Brute force: sort every window and compare
# Time: O(n * m log m)
# Space: O(m)


def solve(s1, s2):
    m = len(s1)
    target = sorted(s1)
    for i in range(len(s2) - m + 1):
        if sorted(s2[i:i + m]) == target:
            return True
    return False


# ---- cases ----
cases = [{'input': {'s1': 'tea', 's2': 'bratealy'}, 'expected': True},
 {'input': {'s1': 'ab', 's2': 'axxb'}, 'expected': False},
 {'input': {'s1': 'aab', 's2': 'cbaa'}, 'expected': True}]

# Brute force: check every substring
# Time: O(n^3)
# Space: O(n)


def solve(s):
    count = 0
    for i in range(len(s)):
        for j in range(i, len(s)):
            sub = s[i:j + 1]
            if sub == sub[::-1]:
                count += 1
    return count


# ---- cases ----
cases = [{'input': {'s': 'aaa'}, 'expected': 6},
 {'input': {'s': 'abc'}, 'expected': 3},
 {'input': {'s': 'abba'}, 'expected': 6}]

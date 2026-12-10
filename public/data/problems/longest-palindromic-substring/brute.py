# Brute force: check every substring
# Time: O(n^3)
# Space: O(n)


def solve(s):
    best = ""
    for i in range(len(s)):
        for j in range(i, len(s)):
            sub = s[i:j + 1]
            if len(sub) > len(best) and sub == sub[::-1]:
                best = sub
    return best


# ---- cases ----
cases = [{'input': {'s': 'tracecars'}, 'expected': 'racecar'},
 {'input': {'s': 'z'}, 'expected': 'z'},
 {'input': {'s': 'abccbd'}, 'expected': 'bccb'}]

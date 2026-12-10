# Better: sliding window, check coverage against every needed letter
# Time: O(n * k) where k = distinct letters of t
# Space: O(k)


def solve(s, t):
    need = {}
    for ch in t:
        need[ch] = need.get(ch, 0) + 1
    have = {}
    left = 0
    best = ""
    for right, ch in enumerate(s):
        have[ch] = have.get(ch, 0) + 1
        while all(have.get(c, 0) >= k for c, k in need.items()):
            if not best or right - left + 1 < len(best):
                best = s[left:right + 1]
            have[s[left]] -= 1
            left += 1
    return best


# ---- cases ----
cases = [{'input': {'s': 'XADOBECODEBANC', 't': 'ABC'}, 'expected': 'BANC'},
 {'input': {'s': 'aab', 't': 'aa'}, 'expected': 'aa'},
 {'input': {'s': 'kite', 't': 'z'}, 'expected': ''}]

# Optimal: sliding window with a single "missing" counter
# Time: O(n + |t|)
# Space: O(k)


def solve(s, t):
    need = {}
    for ch in t:
        need[ch] = need.get(ch, 0) + 1
    missing = len(t)
    left = 0
    best_start, best_len = 0, 0
    for right, ch in enumerate(s):
        if need.get(ch, 0) > 0:
            missing -= 1
        need[ch] = need.get(ch, 0) - 1
        while missing == 0:
            if best_len == 0 or right - left + 1 < best_len:
                best_start, best_len = left, right - left + 1
            need[s[left]] += 1
            if need[s[left]] > 0:
                missing += 1
            left += 1
    return s[best_start:best_start + best_len]


# ---- cases ----
cases = [{'input': {'s': 'XADOBECODEBANC', 't': 'ABC'}, 'expected': 'BANC'},
 {'input': {'s': 'aab', 't': 'aa'}, 'expected': 'aa'},
 {'input': {'s': 'kite', 't': 'z'}, 'expected': ''}]

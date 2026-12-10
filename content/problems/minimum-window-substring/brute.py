# Brute force: test every substring
# Time: O(n^2 * (n + |t|))
# Space: O(n)


def solve(s, t):
    need = {}
    for ch in t:
        need[ch] = need.get(ch, 0) + 1
    best = ""
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            if best and j - i >= len(best):
                break
            window = s[i:j]
            if all(window.count(c) >= k for c, k in need.items()):
                best = window
                break
    return best


# ---- cases ----
cases = [{'input': {'s': 'XADOBECODEBANC', 't': 'ABC'}, 'expected': 'BANC'},
 {'input': {'s': 'aab', 't': 'aa'}, 'expected': 'aa'},
 {'input': {'s': 'kite', 't': 'z'}, 'expected': ''}]

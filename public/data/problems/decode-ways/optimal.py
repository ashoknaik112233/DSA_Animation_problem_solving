# Optimal: loop from the end with two variables
# Time: O(n)
# Space: O(1)


def solve(s):
    nxt, nxt2 = 1, 0
    for i in range(len(s) - 1, -1, -1):
        cur = 0
        if s[i] != "0":
            cur = nxt
            if i + 1 < len(s) and 10 <= int(s[i:i + 2]) <= 26:
                cur += nxt2
        nxt, nxt2 = cur, nxt
    return nxt


# ---- cases ----
cases = [{'input': {'s': '1213'}, 'expected': 5},
 {'input': {'s': '06'}, 'expected': 0},
 {'input': {'s': '10'}, 'expected': 1}]

# Optimal: track the range of possible open counts
# Time: O(n)
# Space: O(1)


def solve(s):
    lo = hi = 0
    for ch in s:
        if ch == "(":
            lo, hi = lo + 1, hi + 1
        elif ch == ")":
            lo, hi = lo - 1, hi - 1
        else:
            lo, hi = lo - 1, hi + 1
        if hi < 0:
            return False
        lo = max(lo, 0)
    return lo == 0


# ---- cases ----
cases = [{'input': {'s': '(*))'}, 'expected': True},
 {'input': {'s': '(()*'}, 'expected': True},
 {'input': {'s': '*)('}, 'expected': False}]

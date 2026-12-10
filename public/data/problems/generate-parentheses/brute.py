# Brute force: every bracket string, keep the valid ones
# Time: O(2^(2n) * n)
# Space: O(n) per string
from itertools import product


def solve(n):
    out = []
    for chars in product("()", repeat=2 * n):
        balance = 0
        for ch in chars:
            balance += 1 if ch == "(" else -1
            if balance < 0:
                break
        if balance == 0:
            out.append("".join(chars))
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'n': 3}, 'expected': ['((()))', '(()())', '(())()', '()(())', '()()()']},
 {'input': {'n': 1}, 'expected': ['()']},
 {'input': {'n': 2}, 'expected': ['(())', '()()']}]

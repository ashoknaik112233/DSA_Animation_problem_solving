# Brute force: try every reading of the stars
# Time: O(3^k * n)
# Space: O(n)
from itertools import product


def solve(s):
    stars = [i for i, ch in enumerate(s) if ch == "*"]
    for choice in product(["(", ")", ""], repeat=len(stars)):
        chars = list(s)
        for i, c in zip(stars, choice):
            chars[i] = c
        depth = 0
        for ch in "".join(chars):
            depth += 1 if ch == "(" else -1
            if depth < 0:
                break
        if depth == 0:
            return True
    return False


# ---- cases ----
cases = [{'input': {'s': '(*))'}, 'expected': True},
 {'input': {'s': '(()*'}, 'expected': True},
 {'input': {'s': '*)('}, 'expected': False}]

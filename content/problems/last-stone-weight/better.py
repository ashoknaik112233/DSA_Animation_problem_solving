# Better: keep the pile sorted with binary-search inserts
# Time: O(n^2)
# Space: O(n)
import bisect


def solve(stones):
    pile = sorted(stones)
    while len(pile) > 1:
        y = pile.pop()
        x = pile.pop()
        if y != x:
            bisect.insort(pile, y - x)
    return pile[0] if pile else 0


# ---- cases ----
cases = [{'input': {'stones': [3, 7, 2, 8, 1]}, 'expected': 1},
 {'input': {'stones': [4, 4]}, 'expected': 0},
 {'input': {'stones': [9]}, 'expected': 9}]

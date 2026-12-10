# Brute force: sort again every round
# Time: O(n^2 log n)
# Space: O(n)


def solve(stones):
    pile = list(stones)
    while len(pile) > 1:
        pile.sort()
        y = pile.pop()
        x = pile.pop()
        if y != x:
            pile.append(y - x)
    return pile[0] if pile else 0


# ---- cases ----
cases = [{'input': {'stones': [3, 7, 2, 8, 1]}, 'expected': 1},
 {'input': {'stones': [4, 4]}, 'expected': 0},
 {'input': {'stones': [9]}, 'expected': 9}]

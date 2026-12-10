# Brute force: try every column permutation, check diagonals
# Time: O(n! * n^2)
# Space: O(n)
from itertools import permutations


def solve(n):
    out = []
    for cols in permutations(range(n)):
        ok = True
        for r1 in range(n):
            for r2 in range(r1 + 1, n):
                if abs(cols[r1] - cols[r2]) == r2 - r1:
                    ok = False
        if ok:
            out.append(["." * c + "Q" + "." * (n - c - 1) for c in cols])
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'n': 4},
  'expected': [['.Q..', '...Q', 'Q...', '..Q.'], ['..Q.', 'Q...', '...Q', '.Q..']]},
 {'input': {'n': 1}, 'expected': [['Q']]},
 {'input': {'n': 3}, 'expected': []}]

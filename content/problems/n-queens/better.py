# Better: row-by-row backtracking, compare with every placed queen
# Time: O(n! * n)
# Space: O(n)


def solve(n):
    out = []
    cols = []

    def safe(c):
        r = len(cols)
        for pr, pc in enumerate(cols):
            if pc == c or abs(pc - c) == r - pr:
                return False
        return True

    def place():
        if len(cols) == n:
            out.append(["." * c + "Q" + "." * (n - c - 1) for c in cols])
            return
        for c in range(n):
            if safe(c):
                cols.append(c)
                place()
                cols.pop()

    place()
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'n': 4},
  'expected': [['.Q..', '...Q', 'Q...', '..Q.'], ['..Q.', 'Q...', '...Q', '.Q..']]},
 {'input': {'n': 1}, 'expected': [['Q']]},
 {'input': {'n': 3}, 'expected': []}]

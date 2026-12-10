# Optimal: backtracking with column and diagonal sets (O(1) checks)
# Time: O(n!)
# Space: O(n)


def solve(n):
    out = []
    cols, diag, anti = set(), set(), set()
    board = []

    def place(r):
        if r == n:
            out.append(["." * c + "Q" + "." * (n - c - 1) for c in board])
            return
        for c in range(n):
            if c in cols or r - c in diag or r + c in anti:
                continue
            cols.add(c)
            diag.add(r - c)
            anti.add(r + c)
            board.append(c)
            place(r + 1)
            board.pop()
            cols.remove(c)
            diag.remove(r - c)
            anti.remove(r + c)

    place(0)
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'n': 4},
  'expected': [['.Q..', '...Q', 'Q...', '..Q.'], ['..Q.', 'Q...', '...Q', '.Q..']]},
 {'input': {'n': 1}, 'expected': [['Q']]},
 {'input': {'n': 3}, 'expected': []}]

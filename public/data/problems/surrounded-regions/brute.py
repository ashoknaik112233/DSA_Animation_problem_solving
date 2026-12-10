# Brute force: for every O, search its region for an edge cell
# Time: O((m * n)^2)
# Space: O(m * n)


def solve(board):
    rows, cols = len(board), len(board[0])

    def escapes(r, c):
        stack, seen = [(r, c)], {(r, c)}
        while stack:
            cr, cc = stack.pop()
            if cr in (0, rows - 1) or cc in (0, cols - 1):
                return True
            for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                if board[nr][nc] == "O" and (nr, nc) not in seen:
                    seen.add((nr, nc))
                    stack.append((nr, nc))
        return False

    captured = [(r, c) for r in range(rows) for c in range(cols)
                if board[r][c] == "O" and not escapes(r, c)]
    for r, c in captured:
        board[r][c] = "X"
    return board


# ---- cases ----
cases = [{'input': {'board': [['X', 'X', 'X', 'X', 'X'],
                      ['X', 'O', 'X', 'O', 'X'],
                      ['X', 'O', 'X', 'O', 'O'],
                      ['X', 'X', 'X', 'X', 'X']]},
  'expected': [['X', 'X', 'X', 'X', 'X'],
               ['X', 'X', 'X', 'O', 'X'],
               ['X', 'X', 'X', 'O', 'O'],
               ['X', 'X', 'X', 'X', 'X']]},
 {'input': {'board': [['O']]}, 'expected': [['O']]},
 {'input': {'board': [['X', 'X', 'X'], ['X', 'O', 'X'], ['X', 'X', 'X']]},
  'expected': [['X', 'X', 'X'], ['X', 'X', 'X'], ['X', 'X', 'X']]}]

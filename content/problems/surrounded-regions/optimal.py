# Optimal: mark edge-connected O's safe, then one sweep
# Time: O(m * n)
# Space: O(m * n) recursion in the worst case


def solve(board):
    rows, cols = len(board), len(board[0])

    def mark(r, c):
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != "O":
            return
        board[r][c] = "S"
        mark(r + 1, c)
        mark(r - 1, c)
        mark(r, c + 1)
        mark(r, c - 1)

    for r in range(rows):
        mark(r, 0)
        mark(r, cols - 1)
    for c in range(cols):
        mark(0, c)
        mark(rows - 1, c)
    for r in range(rows):
        for c in range(cols):
            if board[r][c] == "O":
                board[r][c] = "X"
            elif board[r][c] == "S":
                board[r][c] = "O"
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

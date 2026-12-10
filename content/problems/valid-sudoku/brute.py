# Brute force: for each filled cell, rescan its row, column and box
# Time: O(N^3) for an N x N board
# Space: O(1)


def solve(board):
    n = len(board)
    k = int(n ** 0.5)
    for r in range(n):
        for c in range(n):
            d = board[r][c]
            if d == ".":
                continue
            for j in range(n):
                if j != c and board[r][j] == d:
                    return False
            for i in range(n):
                if i != r and board[i][c] == d:
                    return False
            br, bc = r - r % k, c - c % k
            for i in range(br, br + k):
                for j in range(bc, bc + k):
                    if (i, j) != (r, c) and board[i][j] == d:
                        return False
    return True


# ---- cases ----
cases = [{'input': {'board': [['1', '.', '.', '4'],
                      ['.', '4', '1', '.'],
                      ['2', '.', '.', '3'],
                      ['.', '3', '2', '.']]},
  'expected': True},
 {'input': {'board': [['1', '.', '.', '4'],
                      ['.', '1', '.', '.'],
                      ['.', '.', '.', '.'],
                      ['.', '.', '.', '.']]},
  'expected': False},
 {'input': {'board': [['3', '.', '.', '.'],
                      ['.', '.', '.', '.'],
                      ['3', '.', '.', '.'],
                      ['.', '.', '.', '.']]},
  'expected': False}]

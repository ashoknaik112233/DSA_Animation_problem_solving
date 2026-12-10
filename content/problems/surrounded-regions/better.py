# Better: explore each region once; flip it if it never touched the edge
# Time: O(m * n)
# Space: O(m * n)


def solve(board):
    rows, cols = len(board), len(board[0])
    visited = set()
    for r in range(rows):
        for c in range(cols):
            if board[r][c] != "O" or (r, c) in visited:
                continue
            region, stack, edge = [], [(r, c)], False
            visited.add((r, c))
            while stack:
                cr, cc = stack.pop()
                region.append((cr, cc))
                if cr in (0, rows - 1) or cc in (0, cols - 1):
                    edge = True
                for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O" and (nr, nc) not in visited:
                        visited.add((nr, nc))
                        stack.append((nr, nc))
            if not edge:
                for cr, cc in region:
                    board[cr][cc] = "X"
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

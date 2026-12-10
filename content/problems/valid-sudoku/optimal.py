# Optimal: one pass, a set per row, column and box
# Time: O(N^2)
# Space: O(N^2)


def solve(board):
    n = len(board)
    k = int(n ** 0.5)
    rows = [set() for _ in range(n)]
    cols = [set() for _ in range(n)]
    boxes = [set() for _ in range(n)]
    for r in range(n):
        for c in range(n):
            d = board[r][c]
            if d == ".":
                continue
            b = (r // k) * k + c // k
            if d in rows[r] or d in cols[c] or d in boxes[b]:
                return False
            rows[r].add(d)
            cols[c].add(d)
            boxes[b].add(d)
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

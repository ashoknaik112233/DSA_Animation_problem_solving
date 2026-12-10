# Better: check every row, then every column, then every box with a set
# Time: O(N^2)
# Space: O(N)


def solve(board):
    n = len(board)
    k = int(n ** 0.5)
    for r in range(n):
        seen = set()
        for c in range(n):
            d = board[r][c]
            if d != "." and d in seen:
                return False
            seen.add(d)
    for c in range(n):
        seen = set()
        for r in range(n):
            d = board[r][c]
            if d != "." and d in seen:
                return False
            seen.add(d)
    for b in range(n):
        seen = set()
        for i in range(n):
            d = board[(b // k) * k + i // k][(b % k) * k + i % k]
            if d != "." and d in seen:
                return False
            seen.add(d)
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

# Optimal: one multi-source BFS from all gates
# Time: O(m * n)
# Space: O(m * n)
from collections import deque

INF = 2147483647


def solve(rooms):
    rows, cols = len(rooms), len(rooms[0])
    queue = deque((r, c) for r in range(rows) for c in range(cols) if rooms[r][c] == 0)
    while queue:
        r, c = queue.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and rooms[nr][nc] == INF:
                rooms[nr][nc] = rooms[r][c] + 1
                queue.append((nr, nc))
    return rooms


# ---- cases ----
cases = [{'input': {'rooms': [[2147483647, -1, 0, 2147483647],
                      [2147483647, 2147483647, 2147483647, 2147483647],
                      [0, -1, 2147483647, -1]]},
  'expected': [[2, -1, 0, 1], [1, 2, 1, 2], [0, -1, 2, -1]]},
 {'input': {'rooms': [[2147483647]]}, 'expected': [[2147483647]]},
 {'input': {'rooms': [[0, 2147483647, 2147483647]]}, 'expected': [[0, 1, 2]]}]

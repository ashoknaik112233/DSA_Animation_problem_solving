# Brute force: BFS from every empty room until a gate is found
# Time: O((m * n)^2)
# Space: O(m * n)
from collections import deque

INF = 2147483647


def solve(rooms):
    rows, cols = len(rooms), len(rooms[0])
    for r in range(rows):
        for c in range(cols):
            if rooms[r][c] != INF:
                continue
            queue, seen = deque([(r, c, 0)]), {(r, c)}
            while queue:
                cr, cc, d = queue.popleft()
                if rooms[cr][cc] == 0:
                    rooms[r][c] = d
                    break
                for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and rooms[nr][nc] != -1 and (nr, nc) not in seen:
                        seen.add((nr, nc))
                        queue.append((nr, nc, d + 1))
    return rooms


# ---- cases ----
cases = [{'input': {'rooms': [[2147483647, -1, 0, 2147483647],
                      [2147483647, 2147483647, 2147483647, 2147483647],
                      [0, -1, 2147483647, -1]]},
  'expected': [[2, -1, 0, 1], [1, 2, 1, 2], [0, -1, 2, -1]]},
 {'input': {'rooms': [[2147483647]]}, 'expected': [[2147483647]]},
 {'input': {'rooms': [[0, 2147483647, 2147483647]]}, 'expected': [[0, 1, 2]]}]

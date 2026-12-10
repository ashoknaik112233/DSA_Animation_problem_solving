# Brute force: measure the island from every land cell separately
# Time: O((m * n)^2)
# Space: O(m * n)
from collections import deque


def solve(grid):
    rows, cols = len(grid), len(grid[0])
    best = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1:
                continue
            seen = {(r, c)}
            queue = deque([(r, c)])
            while queue:
                cr, cc = queue.popleft()
                for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1 and (nr, nc) not in seen:
                        seen.add((nr, nc))
                        queue.append((nr, nc))
            best = max(best, len(seen))
    return best


# ---- cases ----
cases = [{'input': {'grid': [[0, 1, 1, 0, 0], [0, 1, 0, 0, 1], [1, 0, 0, 1, 1], [1, 1, 0, 0, 1]]},
  'expected': 4},
 {'input': {'grid': [[0, 0, 0]]}, 'expected': 0},
 {'input': {'grid': [[1, 1], [1, 1]]}, 'expected': 4}]

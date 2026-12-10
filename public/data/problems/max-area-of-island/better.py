# Better: BFS once per island with a shared visited set
# Time: O(m * n)
# Space: O(m * n)
from collections import deque


def solve(grid):
    rows, cols = len(grid), len(grid[0])
    visited = set()
    best = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 1 or (r, c) in visited:
                continue
            visited.add((r, c))
            queue = deque([(r, c)])
            area = 0
            while queue:
                cr, cc = queue.popleft()
                area += 1
                for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1 and (nr, nc) not in visited:
                        visited.add((nr, nc))
                        queue.append((nr, nc))
            best = max(best, area)
    return best


# ---- cases ----
cases = [{'input': {'grid': [[0, 1, 1, 0, 0], [0, 1, 0, 0, 1], [1, 0, 0, 1, 1], [1, 1, 0, 0, 1]]},
  'expected': 4},
 {'input': {'grid': [[0, 0, 0]]}, 'expected': 0},
 {'input': {'grid': [[1, 1], [1, 1]]}, 'expected': 4}]

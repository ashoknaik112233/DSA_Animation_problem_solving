# Better: BFS from every new land cell, with a visited set
# Time: O(m * n)
# Space: O(m * n)
from collections import deque


def solve(grid):
    rows, cols = len(grid), len(grid[0])
    visited = set()
    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in visited:
                count += 1
                visited.add((r, c))
                queue = deque([(r, c)])
                while queue:
                    cr, cc = queue.popleft()
                    for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == "1" and (nr, nc) not in visited:
                            visited.add((nr, nc))
                            queue.append((nr, nc))
    return count


# ---- cases ----
cases = [{'input': {'grid': [['1', '1', '0', '0', '1'],
                     ['1', '0', '0', '1', '1'],
                     ['0', '0', '1', '0', '0'],
                     ['0', '1', '1', '0', '1']]},
  'expected': 4},
 {'input': {'grid': [['0', '0'], ['0', '0']]}, 'expected': 0},
 {'input': {'grid': [['1', '1', '1'], ['0', '1', '0'], ['1', '1', '1']]}, 'expected': 1}]

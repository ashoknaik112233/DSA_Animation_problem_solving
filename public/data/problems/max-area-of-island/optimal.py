# Optimal: DFS that sinks land and returns the area
# Time: O(m * n)
# Space: O(m * n) recursion in the worst case


def solve(grid):
    rows, cols = len(grid), len(grid[0])

    def area(r, c):
        if not (0 <= r < rows and 0 <= c < cols) or grid[r][c] != 1:
            return 0
        grid[r][c] = 0
        return 1 + area(r + 1, c) + area(r - 1, c) + area(r, c + 1) + area(r, c - 1)

    best = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                best = max(best, area(r, c))
    return best


# ---- cases ----
cases = [{'input': {'grid': [[0, 1, 1, 0, 0], [0, 1, 0, 0, 1], [1, 0, 0, 1, 1], [1, 1, 0, 0, 1]]},
  'expected': 4},
 {'input': {'grid': [[0, 0, 0]]}, 'expected': 0},
 {'input': {'grid': [[1, 1], [1, 1]]}, 'expected': 4}]

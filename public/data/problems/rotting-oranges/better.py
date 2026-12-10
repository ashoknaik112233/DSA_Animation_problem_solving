# Better: each minute, collect the fresh oranges that will rot, then rot them
# Time: O((m * n)^2)
# Space: O(m * n)


def solve(grid):
    rows, cols = len(grid), len(grid[0])
    minutes = 0
    while True:
        turning = []
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and any(
                    0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 2
                    for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1))
                ):
                    turning.append((r, c))
        if not turning:
            break
        for r, c in turning:
            grid[r][c] = 2
        minutes += 1
    return -1 if any(1 in row for row in grid) else minutes


# ---- cases ----
cases = [{'input': {'grid': [[2, 1, 0], [1, 1, 0], [0, 1, 1]]}, 'expected': 4},
 {'input': {'grid': [[2, 0, 1]]}, 'expected': -1},
 {'input': {'grid': [[0, 2]]}, 'expected': 0}]

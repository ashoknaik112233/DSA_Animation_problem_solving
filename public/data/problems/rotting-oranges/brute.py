# Brute force: copy the grid and simulate one minute at a time
# Time: O((m * n)^2)
# Space: O(m * n)


def solve(grid):
    rows, cols = len(grid), len(grid[0])
    minutes = 0
    while True:
        nxt = [row[:] for row in grid]
        changed = False
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 2:
                            nxt[r][c] = 2
                            changed = True
        if not changed:
            break
        grid = nxt
        minutes += 1
    if any(1 in row for row in grid):
        return -1
    return minutes


# ---- cases ----
cases = [{'input': {'grid': [[2, 1, 0], [1, 1, 0], [0, 1, 1]]}, 'expected': 4},
 {'input': {'grid': [[2, 0, 1]]}, 'expected': -1},
 {'input': {'grid': [[0, 2]]}, 'expected': 0}]

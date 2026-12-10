# Optimal: DFS that sinks land in place (no visited set)
# Time: O(m * n)
# Space: O(m * n) recursion in the worst case


def solve(grid):
    rows, cols = len(grid), len(grid[0])

    def sink(r, c):
        if not (0 <= r < rows and 0 <= c < cols) or grid[r][c] != "1":
            return
        grid[r][c] = "0"
        sink(r + 1, c)
        sink(r - 1, c)
        sink(r, c + 1)
        sink(r, c - 1)

    count = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                count += 1
                sink(r, c)
    return count


# ---- cases ----
cases = [{'input': {'grid': [['1', '1', '0', '0', '1'],
                     ['1', '0', '0', '1', '1'],
                     ['0', '0', '1', '0', '0'],
                     ['0', '1', '1', '0', '1']]},
  'expected': 4},
 {'input': {'grid': [['0', '0'], ['0', '0']]}, 'expected': 0},
 {'input': {'grid': [['1', '1', '1'], ['0', '1', '0'], ['1', '1', '1']]}, 'expected': 1}]

# Brute force: try every water level from the lowest possible upward
# Time: O(n^4)
# Space: O(n^2)


def solve(grid):
    n = len(grid)

    def can_cross(t):
        if grid[0][0] > t:
            return False
        seen, stack = {(0, 0)}, [(0, 0)]
        while stack:
            r, c = stack.pop()
            if (r, c) == (n - 1, n - 1):
                return True
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in seen and grid[nr][nc] <= t:
                    seen.add((nr, nc))
                    stack.append((nr, nc))
        return False

    t = max(grid[0][0], grid[n - 1][n - 1])
    while not can_cross(t):
        t += 1
    return t


# ---- cases ----
cases = [{'input': {'grid': [[0, 6, 5], [1, 8, 4], [2, 7, 3]]}, 'expected': 6},
 {'input': {'grid': [[0]]}, 'expected': 0},
 {'input': {'grid': [[0, 2], [1, 3]]}, 'expected': 3}]

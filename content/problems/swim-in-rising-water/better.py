# Better: binary search on the water level
# Time: O(n^2 log n)
# Space: O(n^2)


def solve(grid):
    n = len(grid)

    def can_cross(t):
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

    lo, hi = max(grid[0][0], grid[n - 1][n - 1]), n * n - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if can_cross(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


# ---- cases ----
cases = [{'input': {'grid': [[0, 6, 5], [1, 8, 4], [2, 7, 3]]}, 'expected': 6},
 {'input': {'grid': [[0]]}, 'expected': 0},
 {'input': {'grid': [[0, 2], [1, 3]]}, 'expected': 3}]

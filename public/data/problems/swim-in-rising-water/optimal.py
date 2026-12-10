# Optimal: min-heap, always extend through the lowest reachable tile
# Time: O(n^2 log n)
# Space: O(n^2)
import heapq


def solve(grid):
    n = len(grid)
    heap = [(grid[0][0], 0, 0)]
    seen = {(0, 0)}
    while heap:
        level, r, c = heapq.heappop(heap)
        if (r, c) == (n - 1, n - 1):
            return level
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in seen:
                seen.add((nr, nc))
                heapq.heappush(heap, (max(level, grid[nr][nc]), nr, nc))
    return -1


# ---- cases ----
cases = [{'input': {'grid': [[0, 6, 5], [1, 8, 4], [2, 7, 3]]}, 'expected': 6},
 {'input': {'grid': [[0]]}, 'expected': 0},
 {'input': {'grid': [[0, 2], [1, 3]]}, 'expected': 3}]

# Brute force: take the first row, rotate the rest, repeat
# Time: O(m * n * min(m, n))
# Space: O(m * n)


def solve(matrix):
    grid = [row[:] for row in matrix]
    out = []
    while grid:
        out += grid.pop(0)
        grid = [list(col) for col in zip(*grid)][::-1]
    return out


# ---- cases ----
cases = [{'input': {'matrix': [[3, 1, 4], [1, 5, 9]]}, 'expected': [3, 1, 4, 9, 5, 1]},
 {'input': {'matrix': [[7], [8], [9]]}, 'expected': [7, 8, 9]},
 {'input': {'matrix': [[1, 2, 3], [8, 9, 4], [7, 6, 5]]}, 'expected': [1, 2, 3, 4, 5, 6, 7, 8, 9]}]

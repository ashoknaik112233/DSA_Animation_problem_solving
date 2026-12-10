# Better: walk with a direction, turn at walls and visited cells
# Time: O(m * n)
# Space: O(m * n)


def solve(matrix):
    rows, cols = len(matrix), len(matrix[0])
    steps = ((0, 1), (1, 0), (0, -1), (-1, 0))
    seen = set()
    r = c = d = 0
    out = []
    for _ in range(rows * cols):
        out.append(matrix[r][c])
        seen.add((r, c))
        nr, nc = r + steps[d][0], c + steps[d][1]
        if not (0 <= nr < rows and 0 <= nc < cols) or (nr, nc) in seen:
            d = (d + 1) % 4
            nr, nc = r + steps[d][0], c + steps[d][1]
        r, c = nr, nc
    return out


# ---- cases ----
cases = [{'input': {'matrix': [[3, 1, 4], [1, 5, 9]]}, 'expected': [3, 1, 4, 9, 5, 1]},
 {'input': {'matrix': [[7], [8], [9]]}, 'expected': [7, 8, 9]},
 {'input': {'matrix': [[1, 2, 3], [8, 9, 4], [7, 6, 5]]}, 'expected': [1, 2, 3, 4, 5, 6, 7, 8, 9]}]

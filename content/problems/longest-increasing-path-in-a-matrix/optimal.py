# Optimal: peel peaks layer by layer (topological order)
# Time: O(m * n)
# Space: O(m * n)


def solve(matrix):
    rows, cols = len(matrix), len(matrix[0])
    steps = ((1, 0), (-1, 0), (0, 1), (0, -1))
    higher = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            for dr, dc in steps:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                    higher[r][c] += 1
    layer = [(r, c) for r in range(rows) for c in range(cols) if higher[r][c] == 0]
    depth = 0
    while layer:
        depth += 1
        nxt = []
        for r, c in layer:
            for dr, dc in steps:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] < matrix[r][c]:
                    higher[nr][nc] -= 1
                    if higher[nr][nc] == 0:
                        nxt.append((nr, nc))
        layer = nxt
    return depth


# ---- cases ----
cases = [{'input': {'matrix': [[1, 2, 3], [6, 5, 4], [7, 8, 9]]}, 'expected': 9},
 {'input': {'matrix': [[7]]}, 'expected': 1},
 {'input': {'matrix': [[3, 1], [3, 4]]}, 'expected': 2}]

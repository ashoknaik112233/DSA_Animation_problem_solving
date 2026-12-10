# Optimal: first row and column as markers, plus one flag
# Time: O(m * n)
# Space: O(1)


def solve(matrix):
    rows, cols = len(matrix), len(matrix[0])
    first_col = any(matrix[r][0] == 0 for r in range(rows))
    for r in range(rows):
        for c in range(1, cols):
            if matrix[r][c] == 0:
                matrix[r][0] = 0
                matrix[0][c] = 0
    for r in range(1, rows):
        for c in range(1, cols):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0
    if matrix[0][0] == 0:
        for c in range(cols):
            matrix[0][c] = 0
    if first_col:
        for r in range(rows):
            matrix[r][0] = 0
    return matrix


# ---- cases ----
cases = [{'input': {'matrix': [[1, 2, 0], [4, 5, 6], [0, 8, 9]]},
  'expected': [[0, 0, 0], [0, 5, 0], [0, 0, 0]]},
 {'input': {'matrix': [[1, 0]]}, 'expected': [[0, 0]]},
 {'input': {'matrix': [[3, 4], [5, 6]]}, 'expected': [[3, 4], [5, 6]]}]

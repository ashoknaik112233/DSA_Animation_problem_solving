# Brute force: scan a copy, wipe rows and columns in the original
# Time: O(m * n * (m + n))
# Space: O(m * n)


def solve(matrix):
    rows, cols = len(matrix), len(matrix[0])
    snapshot = [row[:] for row in matrix]
    for r in range(rows):
        for c in range(cols):
            if snapshot[r][c] == 0:
                for k in range(cols):
                    matrix[r][k] = 0
                for k in range(rows):
                    matrix[k][c] = 0
    return matrix


# ---- cases ----
cases = [{'input': {'matrix': [[1, 2, 0], [4, 5, 6], [0, 8, 9]]},
  'expected': [[0, 0, 0], [0, 5, 0], [0, 0, 0]]},
 {'input': {'matrix': [[1, 0]]}, 'expected': [[0, 0]]},
 {'input': {'matrix': [[3, 4], [5, 6]]}, 'expected': [[3, 4], [5, 6]]}]

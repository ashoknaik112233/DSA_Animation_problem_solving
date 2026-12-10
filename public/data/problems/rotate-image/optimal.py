# Optimal: four-way swaps ring by ring
# Time: O(n^2)
# Space: O(1)


def solve(matrix):
    n = len(matrix)
    for r in range(n // 2):
        for c in range(r, n - 1 - r):
            top = matrix[r][c]
            matrix[r][c] = matrix[n - 1 - c][r]
            matrix[n - 1 - c][r] = matrix[n - 1 - r][n - 1 - c]
            matrix[n - 1 - r][n - 1 - c] = matrix[c][n - 1 - r]
            matrix[c][n - 1 - r] = top
    return matrix


# ---- cases ----
cases = [{'input': {'matrix': [[2, 4, 6], [1, 3, 5], [9, 8, 7]]},
  'expected': [[9, 1, 2], [8, 3, 4], [7, 5, 6]]},
 {'input': {'matrix': [[1, 2], [3, 4]]}, 'expected': [[3, 1], [4, 2]]},
 {'input': {'matrix': [[7]]}, 'expected': [[7]]}]

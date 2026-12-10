# Brute force: build a rotated copy, then copy it back
# Time: O(n^2)
# Space: O(n^2)


def solve(matrix):
    n = len(matrix)
    rotated = [[0] * n for _ in range(n)]
    for r in range(n):
        for c in range(n):
            rotated[c][n - 1 - r] = matrix[r][c]
    for r in range(n):
        matrix[r] = rotated[r]
    return matrix


# ---- cases ----
cases = [{'input': {'matrix': [[2, 4, 6], [1, 3, 5], [9, 8, 7]]},
  'expected': [[9, 1, 2], [8, 3, 4], [7, 5, 6]]},
 {'input': {'matrix': [[1, 2], [3, 4]]}, 'expected': [[3, 1], [4, 2]]},
 {'input': {'matrix': [[7]]}, 'expected': [[7]]}]

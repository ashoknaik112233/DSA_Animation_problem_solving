# Better: transpose in place, then reverse each row
# Time: O(n^2)
# Space: O(1)


def solve(matrix):
    n = len(matrix)
    for r in range(n):
        for c in range(r + 1, n):
            matrix[r][c], matrix[c][r] = matrix[c][r], matrix[r][c]
    for row in matrix:
        row.reverse()
    return matrix


# ---- cases ----
cases = [{'input': {'matrix': [[2, 4, 6], [1, 3, 5], [9, 8, 7]]},
  'expected': [[9, 1, 2], [8, 3, 4], [7, 5, 6]]},
 {'input': {'matrix': [[1, 2], [3, 4]]}, 'expected': [[3, 1], [4, 2]]},
 {'input': {'matrix': [[7]]}, 'expected': [[7]]}]

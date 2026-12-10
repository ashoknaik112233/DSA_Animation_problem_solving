# Better: sets of zero rows and zero columns
# Time: O(m * n)
# Space: O(m + n)


def solve(matrix):
    rows, cols = len(matrix), len(matrix[0])
    zero_rows, zero_cols = set(), set()
    for r in range(rows):
        for c in range(cols):
            if matrix[r][c] == 0:
                zero_rows.add(r)
                zero_cols.add(c)
    for r in range(rows):
        for c in range(cols):
            if r in zero_rows or c in zero_cols:
                matrix[r][c] = 0
    return matrix


# ---- cases ----
cases = [{'input': {'matrix': [[1, 2, 0], [4, 5, 6], [0, 8, 9]]},
  'expected': [[0, 0, 0], [0, 5, 0], [0, 0, 0]]},
 {'input': {'matrix': [[1, 0]]}, 'expected': [[0, 0]]},
 {'input': {'matrix': [[3, 4], [5, 6]]}, 'expected': [[3, 4], [5, 6]]}]

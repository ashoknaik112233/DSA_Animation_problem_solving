# Brute force: check every cell
# Time: O(m * n)
# Space: O(1)


def solve(matrix, target):
    for row in matrix:
        for value in row:
            if value == target:
                return True
    return False


# ---- cases ----
cases = [{'input': {'matrix': [[2, 5, 8, 9], [12, 15, 21, 24], [30, 35, 41, 48]], 'target': 21},
  'expected': True},
 {'input': {'matrix': [[2, 5, 8, 9], [12, 15, 21, 24], [30, 35, 41, 48]], 'target': 10},
  'expected': False},
 {'input': {'matrix': [[4]], 'target': 4}, 'expected': True}]

# Optimal: one binary search over all m * n positions
# Time: O(log(m * n))
# Space: O(1)


def solve(matrix, target):
    m, n = len(matrix), len(matrix[0])
    lo, hi = 0, m * n - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        value = matrix[mid // n][mid % n]
        if value == target:
            return True
        if value < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return False


# ---- cases ----
cases = [{'input': {'matrix': [[2, 5, 8, 9], [12, 15, 21, 24], [30, 35, 41, 48]], 'target': 21},
  'expected': True},
 {'input': {'matrix': [[2, 5, 8, 9], [12, 15, 21, 24], [30, 35, 41, 48]], 'target': 10},
  'expected': False},
 {'input': {'matrix': [[4]], 'target': 4}, 'expected': True}]

# Better: find the only possible row, then binary search it
# Time: O(m + log n)
# Space: O(1)


def solve(matrix, target):
    for row in matrix:
        if row[-1] >= target:
            lo, hi = 0, len(row) - 1
            while lo <= hi:
                mid = (lo + hi) // 2
                if row[mid] == target:
                    return True
                if row[mid] < target:
                    lo = mid + 1
                else:
                    hi = mid - 1
            return False
    return False


# ---- cases ----
cases = [{'input': {'matrix': [[2, 5, 8, 9], [12, 15, 21, 24], [30, 35, 41, 48]], 'target': 21},
  'expected': True},
 {'input': {'matrix': [[2, 5, 8, 9], [12, 15, 21, 24], [30, 35, 41, 48]], 'target': 10},
  'expected': False},
 {'input': {'matrix': [[4]], 'target': 4}, 'expected': True}]

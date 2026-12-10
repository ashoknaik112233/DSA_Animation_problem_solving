# Optimal: four shrinking boundaries
# Time: O(m * n)
# Space: O(1) extra


def solve(matrix):
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1
    out = []
    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            out.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):
            out.append(matrix[r][right])
        right -= 1
        if top <= bottom:
            for c in range(right, left - 1, -1):
                out.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:
            for r in range(bottom, top - 1, -1):
                out.append(matrix[r][left])
            left += 1
    return out


# ---- cases ----
cases = [{'input': {'matrix': [[3, 1, 4], [1, 5, 9]]}, 'expected': [3, 1, 4, 9, 5, 1]},
 {'input': {'matrix': [[7], [8], [9]]}, 'expected': [7, 8, 9]},
 {'input': {'matrix': [[1, 2, 3], [8, 9, 4], [7, 6, 5]]}, 'expected': [1, 2, 3, 4, 5, 6, 7, 8, 9]}]

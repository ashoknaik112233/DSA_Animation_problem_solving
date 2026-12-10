# Better: DFS with a memo per cell
# Time: O(m * n)
# Space: O(m * n)


def solve(matrix):
    rows, cols = len(matrix), len(matrix[0])
    memo = {}

    def longest(r, c):
        if (r, c) in memo:
            return memo[(r, c)]
        best = 1
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                best = max(best, 1 + longest(nr, nc))
        memo[(r, c)] = best
        return best

    return max(longest(r, c) for r in range(rows) for c in range(cols))


# ---- cases ----
cases = [{'input': {'matrix': [[1, 2, 3], [6, 5, 4], [7, 8, 9]]}, 'expected': 9},
 {'input': {'matrix': [[7]]}, 'expected': 1},
 {'input': {'matrix': [[3, 1], [3, 4]]}, 'expected': 2}]

# Optimal: flood uphill from each ocean's border, intersect
# Time: O(m * n)
# Space: O(m * n)


def solve(heights):
    rows, cols = len(heights), len(heights[0])

    def flood(starts):
        seen = set(starts)
        stack = list(starts)
        while stack:
            r, c = stack.pop()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in seen and heights[nr][nc] >= heights[r][c]:
                    seen.add((nr, nc))
                    stack.append((nr, nc))
        return seen

    pacific = flood([(0, c) for c in range(cols)] + [(r, 0) for r in range(1, rows)])
    atlantic = flood([(rows - 1, c) for c in range(cols)] + [(r, cols - 1) for r in range(rows - 1)])
    return [[r, c] for r, c in pacific & atlantic]


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'heights': [[1, 2, 3], [8, 9, 4], [7, 6, 5]]},
  'expected': [[0, 2], [1, 0], [1, 1], [1, 2], [2, 0], [2, 1], [2, 2]]},
 {'input': {'heights': [[1]]}, 'expected': [[0, 0]]},
 {'input': {'heights': [[2, 1], [1, 2]]}, 'expected': [[0, 0], [0, 1], [1, 0], [1, 1]]}]

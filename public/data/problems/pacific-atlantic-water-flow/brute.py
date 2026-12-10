# Brute force: two downhill searches from every cell
# Time: O((m * n)^2)
# Space: O(m * n)


def solve(heights):
    rows, cols = len(heights), len(heights[0])

    def reaches(r, c, ocean):
        stack, seen = [(r, c)], {(r, c)}
        while stack:
            cr, cc = stack.pop()
            if ocean == "P" and (cr == 0 or cc == 0):
                return True
            if ocean == "A" and (cr == rows - 1 or cc == cols - 1):
                return True
            for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in seen and heights[nr][nc] <= heights[cr][cc]:
                    seen.add((nr, nc))
                    stack.append((nr, nc))
        return False

    return [[r, c] for r in range(rows) for c in range(cols)
            if reaches(r, c, "P") and reaches(r, c, "A")]


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'heights': [[1, 2, 3], [8, 9, 4], [7, 6, 5]]},
  'expected': [[0, 2], [1, 0], [1, 1], [1, 2], [2, 0], [2, 1], [2, 2]]},
 {'input': {'heights': [[1]]}, 'expected': [[0, 0]]},
 {'input': {'heights': [[2, 1], [1, 2]]}, 'expected': [[0, 0], [0, 1], [1, 0], [1, 1]]}]

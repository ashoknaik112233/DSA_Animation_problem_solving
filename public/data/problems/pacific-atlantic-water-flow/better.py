# Better: one downhill search per cell, stop once both oceans are reached
# Time: O((m * n)^2) worst case
# Space: O(m * n)


def solve(heights):
    rows, cols = len(heights), len(heights[0])
    out = []
    for r in range(rows):
        for c in range(cols):
            pac = atl = False
            stack, seen = [(r, c)], {(r, c)}
            while stack and not (pac and atl):
                cr, cc = stack.pop()
                pac = pac or cr == 0 or cc == 0
                atl = atl or cr == rows - 1 or cc == cols - 1
                for nr, nc in ((cr + 1, cc), (cr - 1, cc), (cr, cc + 1), (cr, cc - 1)):
                    if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in seen and heights[nr][nc] <= heights[cr][cc]:
                        seen.add((nr, nc))
                        stack.append((nr, nc))
            if pac and atl:
                out.append([r, c])
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'heights': [[1, 2, 3], [8, 9, 4], [7, 6, 5]]},
  'expected': [[0, 2], [1, 0], [1, 1], [1, 2], [2, 0], [2, 1], [2, 2]]},
 {'input': {'heights': [[1]]}, 'expected': [[0, 0]]},
 {'input': {'heights': [[2, 1], [1, 2]]}, 'expected': [[0, 0], [0, 1], [1, 0], [1, 1]]}]

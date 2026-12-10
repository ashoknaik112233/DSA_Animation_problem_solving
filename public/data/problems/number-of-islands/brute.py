# Brute force: label propagation until labels stop changing
# Time: O((m * n)^2) in the worst case
# Space: O(m * n)


def solve(grid):
    rows, cols = len(grid), len(grid[0])
    label = {}
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":
                label[(r, c)] = r * cols + c
    changed = True
    while changed:
        changed = False
        for (r, c), lab in label.items():
            for nb in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if nb in label and label[nb] < lab:
                    lab = label[nb]
            if lab < label[(r, c)]:
                label[(r, c)] = lab
                changed = True
    return len(set(label.values()))


# ---- cases ----
cases = [{'input': {'grid': [['1', '1', '0', '0', '1'],
                     ['1', '0', '0', '1', '1'],
                     ['0', '0', '1', '0', '0'],
                     ['0', '1', '1', '0', '1']]},
  'expected': 4},
 {'input': {'grid': [['0', '0'], ['0', '0']]}, 'expected': 0},
 {'input': {'grid': [['1', '1', '1'], ['0', '1', '0'], ['1', '1', '1']]}, 'expected': 1}]

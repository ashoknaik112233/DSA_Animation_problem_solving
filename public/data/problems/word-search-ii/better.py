# Better: one search from each cell, pruned by a set of prefixes
# Time: O(m * n * 4^L) plus O(W * L^2) to build the prefix set
# Space: O(W * L^2)


def solve(board, words):
    rows, cols = len(board), len(board[0])
    targets = set(words)
    prefixes = {w[:i] for w in words for i in range(1, len(w) + 1)}
    out = set()

    def walk(r, c, path):
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] == "#":
            return
        path += board[r][c]
        if path not in prefixes:
            return
        if path in targets:
            out.add(path)
        ch, board[r][c] = board[r][c], "#"
        walk(r + 1, c, path)
        walk(r - 1, c, path)
        walk(r, c + 1, path)
        walk(r, c - 1, path)
        board[r][c] = ch

    for r in range(rows):
        for c in range(cols):
            walk(r, c, "")
    return list(out)


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'board': [['c', 'a', 't'], ['x', 'r', 'e'], ['b', 'o', 'd']],
            'words': ['cat', 'care', 'rod', 'bat']},
  'expected': ['cat', 'care', 'rod']},
 {'input': {'board': [['a', 'b'], ['c', 'd']], 'words': ['abdc', 'acb']}, 'expected': ['abdc']},
 {'input': {'board': [['z']], 'words': ['zz']}, 'expected': []}]

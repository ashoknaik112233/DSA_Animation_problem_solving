# Optimal: DFS guided by a trie, found words removed from it
# Time: O(m * n * 4^L) worst case, heavily pruned in practice
# Space: O(W * L) for the trie


def solve(board, words):
    root = {}
    for w in words:
        node = root
        for ch in w:
            node = node.setdefault(ch, {})
        node["$"] = w
    rows, cols = len(board), len(board[0])
    out = []

    def walk(r, c, parent):
        ch = board[r][c]
        node = parent[ch]
        if "$" in node:
            out.append(node.pop("$"))
        board[r][c] = "#"
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in node:
                walk(nr, nc, node)
        board[r][c] = ch
        if not node:
            parent.pop(ch)

    for r in range(rows):
        for c in range(cols):
            if board[r][c] in root:
                walk(r, c, root)
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'board': [['c', 'a', 't'], ['x', 'r', 'e'], ['b', 'o', 'd']],
            'words': ['cat', 'care', 'rod', 'bat']},
  'expected': ['cat', 'care', 'rod']},
 {'input': {'board': [['a', 'b'], ['c', 'd']], 'words': ['abdc', 'acb']}, 'expected': ['abdc']},
 {'input': {'board': [['z']], 'words': ['zz']}, 'expected': []}]

# Better: DFS that stops at the first wrong letter
# Time: O(m * n * 3^L)
# Space: O(L)


def solve(board, word):
    rows, cols = len(board), len(board[0])
    visited = set()

    def walk(r, c, i):
        if i == len(word):
            return True
        if not (0 <= r < rows and 0 <= c < cols) or (r, c) in visited or board[r][c] != word[i]:
            return False
        visited.add((r, c))
        found = (walk(r + 1, c, i + 1) or walk(r - 1, c, i + 1)
                 or walk(r, c + 1, i + 1) or walk(r, c - 1, i + 1))
        visited.remove((r, c))
        return found

    return any(walk(r, c, 0) for r in range(rows) for c in range(cols))


# ---- cases ----
cases = [{'input': {'board': [['s', 'e', 'a'], ['t', 'r', 'm']], 'word': 'star'}, 'expected': False},
 {'input': {'board': [['s', 'e', 'a'], ['t', 'r', 'm']], 'word': 'sear'}, 'expected': False},
 {'input': {'board': [['s', 'e', 'a'], ['t', 'r', 'm']], 'word': 'ream'}, 'expected': True}]

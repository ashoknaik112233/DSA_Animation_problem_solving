# Optimal: letter-count check, then DFS marking cells in place
# Time: O(m * n * 3^L), often rejected in O(m * n)
# Space: O(L) recursion
from collections import Counter


def solve(board, word):
    rows, cols = len(board), len(board[0])
    have = Counter(ch for row in board for ch in row)
    if any(have[ch] < k for ch, k in Counter(word).items()):
        return False

    def walk(r, c, i):
        if i == len(word):
            return True
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[i]:
            return False
        board[r][c] = "#"
        found = (walk(r + 1, c, i + 1) or walk(r - 1, c, i + 1)
                 or walk(r, c + 1, i + 1) or walk(r, c - 1, i + 1))
        board[r][c] = word[i]
        return found

    return any(walk(r, c, 0) for r in range(rows) for c in range(cols))


# ---- cases ----
cases = [{'input': {'board': [['s', 'e', 'a'], ['t', 'r', 'm']], 'word': 'star'}, 'expected': False},
 {'input': {'board': [['s', 'e', 'a'], ['t', 'r', 'm']], 'word': 'sear'}, 'expected': False},
 {'input': {'board': [['s', 'e', 'a'], ['t', 'r', 'm']], 'word': 'ream'}, 'expected': True}]

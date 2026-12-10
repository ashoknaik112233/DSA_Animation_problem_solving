# Brute force: a separate backtracking search for every word
# Time: O(W * m * n * 4^L)
# Space: O(L) recursion


def solve(board, words):
    rows, cols = len(board), len(board[0])

    def found(word, r, c, i):
        if i == len(word):
            return True
        if not (0 <= r < rows and 0 <= c < cols) or board[r][c] != word[i]:
            return False
        ch, board[r][c] = board[r][c], "#"
        ok = (found(word, r + 1, c, i + 1) or found(word, r - 1, c, i + 1)
              or found(word, r, c + 1, i + 1) or found(word, r, c - 1, i + 1))
        board[r][c] = ch
        return ok

    out = []
    for word in words:
        if any(found(word, r, c, 0) for r in range(rows) for c in range(cols)):
            out.append(word)
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'board': [['c', 'a', 't'], ['x', 'r', 'e'], ['b', 'o', 'd']],
            'words': ['cat', 'care', 'rod', 'bat']},
  'expected': ['cat', 'care', 'rod']},
 {'input': {'board': [['a', 'b'], ['c', 'd']], 'words': ['abdc', 'acb']}, 'expected': ['abdc']},
 {'input': {'board': [['z']], 'words': ['zz']}, 'expected': []}]

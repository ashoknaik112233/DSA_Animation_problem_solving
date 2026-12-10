# Brute force: build whole paths, compare only at full length
# Time: O(m * n * 4^L)
# Space: O(L)


def solve(board, word):
    rows, cols = len(board), len(board[0])

    def walk(r, c, spelled, used):
        spelled += board[r][c]
        if len(spelled) == len(word):
            return spelled == word
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in used:
                if walk(nr, nc, spelled, used | {(nr, nc)}):
                    return True
        return False

    return any(walk(r, c, "", {(r, c)}) for r in range(rows) for c in range(cols))


# ---- cases ----
cases = [{'input': {'board': [['s', 'e', 'a'], ['t', 'r', 'm']], 'word': 'star'}, 'expected': False},
 {'input': {'board': [['s', 'e', 'a'], ['t', 'r', 'm']], 'word': 'sear'}, 'expected': False},
 {'input': {'board': [['s', 'e', 'a'], ['t', 'r', 'm']], 'word': 'ream'}, 'expected': True}]

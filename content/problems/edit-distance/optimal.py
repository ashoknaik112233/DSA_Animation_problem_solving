# Optimal: bottom-up with a single row
# Time: O(m * n)
# Space: O(n)


def solve(word1, word2):
    row = list(range(len(word2) + 1))
    for i, a in enumerate(word1, 1):
        diag, row[0] = row[0], i
        for j, b in enumerate(word2, 1):
            above = row[j]
            row[j] = diag if a == b else 1 + min(diag, above, row[j - 1])
            diag = above
    return row[-1]


# ---- cases ----
cases = [{'input': {'word1': 'plan', 'word2': 'pain'}, 'expected': 2},
 {'input': {'word1': 'dog', 'word2': 'dig'}, 'expected': 1},
 {'input': {'word1': '', 'word2': 'ab'}, 'expected': 2}]

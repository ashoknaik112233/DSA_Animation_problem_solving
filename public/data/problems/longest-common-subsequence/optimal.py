# Optimal: bottom-up with a single row
# Time: O(m * n)
# Space: O(n)


def solve(text1, text2):
    row = [0] * (len(text2) + 1)
    for a in text1:
        diag = 0
        for j, b in enumerate(text2, 1):
            above = row[j]
            row[j] = diag + 1 if a == b else max(row[j], row[j - 1])
            diag = above
    return row[-1]


# ---- cases ----
cases = [{'input': {'text1': 'brick', 'text2': 'rock'}, 'expected': 3},
 {'input': {'text1': 'abc', 'text2': 'xyz'}, 'expected': 0},
 {'input': {'text1': 'aa', 'text2': 'a'}, 'expected': 1}]

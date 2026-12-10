# Better: memoise on (i, j)
# Time: O(m * n)
# Space: O(m * n)


def solve(text1, text2):
    memo = {}

    def lcs(i, j):
        if i == len(text1) or j == len(text2):
            return 0
        if (i, j) not in memo:
            if text1[i] == text2[j]:
                memo[(i, j)] = 1 + lcs(i + 1, j + 1)
            else:
                memo[(i, j)] = max(lcs(i + 1, j), lcs(i, j + 1))
        return memo[(i, j)]

    return lcs(0, 0)


# ---- cases ----
cases = [{'input': {'text1': 'brick', 'text2': 'rock'}, 'expected': 3},
 {'input': {'text1': 'abc', 'text2': 'xyz'}, 'expected': 0},
 {'input': {'text1': 'aa', 'text2': 'a'}, 'expected': 1}]

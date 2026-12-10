# Better: memoise on (i, j)
# Time: O(m * n)
# Space: O(m * n)


def solve(word1, word2):
    memo = {}

    def dist(i, j):
        if i == len(word1):
            return len(word2) - j
        if j == len(word2):
            return len(word1) - i
        if (i, j) not in memo:
            if word1[i] == word2[j]:
                memo[(i, j)] = dist(i + 1, j + 1)
            else:
                memo[(i, j)] = 1 + min(dist(i + 1, j + 1), dist(i + 1, j), dist(i, j + 1))
        return memo[(i, j)]

    return dist(0, 0)


# ---- cases ----
cases = [{'input': {'word1': 'plan', 'word2': 'pain'}, 'expected': 2},
 {'input': {'word1': 'dog', 'word2': 'dig'}, 'expected': 1},
 {'input': {'word1': '', 'word2': 'ab'}, 'expected': 2}]

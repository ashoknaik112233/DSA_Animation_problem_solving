# Brute force: try replace, delete and insert at every mismatch
# Time: O(3^(m + n))
# Space: O(m + n)


def solve(word1, word2):
    def dist(i, j):
        if i == len(word1):
            return len(word2) - j
        if j == len(word2):
            return len(word1) - i
        if word1[i] == word2[j]:
            return dist(i + 1, j + 1)
        return 1 + min(dist(i + 1, j + 1), dist(i + 1, j), dist(i, j + 1))

    return dist(0, 0)


# ---- cases ----
cases = [{'input': {'word1': 'plan', 'word2': 'pain'}, 'expected': 2},
 {'input': {'word1': 'dog', 'word2': 'dig'}, 'expected': 1},
 {'input': {'word1': '', 'word2': 'ab'}, 'expected': 2}]

# Optimal: backtracking with one shared path
# Time: O(n * 4^n)
# Space: O(n) working memory
KEYS = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}


def solve(digits):
    if not digits:
        return []
    out = []
    path = []

    def build(i):
        if i == len(digits):
            out.append("".join(path))
            return
        for ch in KEYS[digits[i]]:
            path.append(ch)
            build(i + 1)
            path.pop()

    build(0)
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'digits': '28'}, 'expected': ['at', 'au', 'av', 'bt', 'bu', 'bv', 'ct', 'cu', 'cv']},
 {'input': {'digits': ''}, 'expected': []},
 {'input': {'digits': '9'}, 'expected': ['w', 'x', 'y', 'z']}]

# Brute force: odometer over letter indices
# Time: O(n * 4^n)
# Space: O(n)
KEYS = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}


def solve(digits):
    if not digits:
        return []
    groups = [KEYS[d] for d in digits]
    idx = [0] * len(groups)
    out = []
    while True:
        out.append("".join(g[i] for g, i in zip(groups, idx)))
        pos = len(idx) - 1
        while pos >= 0 and idx[pos] == len(groups[pos]) - 1:
            idx[pos] = 0
            pos -= 1
        if pos < 0:
            return out
        idx[pos] += 1


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'digits': '28'}, 'expected': ['at', 'au', 'av', 'bt', 'bu', 'bv', 'ct', 'cu', 'cv']},
 {'input': {'digits': ''}, 'expected': []},
 {'input': {'digits': '9'}, 'expected': ['w', 'x', 'y', 'z']}]

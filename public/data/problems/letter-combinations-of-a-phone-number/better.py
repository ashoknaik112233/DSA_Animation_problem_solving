# Better: extend every partial string digit by digit
# Time: O(n * 4^n)
# Space: O(4^n) partial strings
KEYS = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}


def solve(digits):
    if not digits:
        return []
    partial = [""]
    for d in digits:
        partial = [p + ch for p in partial for ch in KEYS[d]]
    return partial


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'digits': '28'}, 'expected': ['at', 'au', 'av', 'bt', 'bu', 'bv', 'ct', 'cu', 'cv']},
 {'input': {'digits': ''}, 'expected': []},
 {'input': {'digits': '9'}, 'expected': ['w', 'x', 'y', 'z']}]

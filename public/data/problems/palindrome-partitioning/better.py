# Better: backtracking over palindromic prefixes
# Time: O(n * 2^n)
# Space: O(n) recursion


def solve(s):
    out = []
    path = []

    def build(start):
        if start == len(s):
            out.append(path[:])
            return
        for end in range(start, len(s)):
            piece = s[start:end + 1]
            if piece == piece[::-1]:
                path.append(piece)
                build(end + 1)
                path.pop()

    build(0)
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'s': 'abba'}, 'expected': [['a', 'b', 'b', 'a'], ['a', 'bb', 'a'], ['abba']]},
 {'input': {'s': 'xyx'}, 'expected': [['x', 'y', 'x'], ['xyx']]},
 {'input': {'s': 'q'}, 'expected': [['q']]}]

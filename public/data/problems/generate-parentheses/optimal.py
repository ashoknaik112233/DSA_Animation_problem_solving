# Optimal: only make choices that keep the string valid
# Time: O(4^n / sqrt(n)), proportional to the answer
# Space: O(n) recursion depth


def solve(n):
    out = []

    def build(prefix, opened, closed):
        if len(prefix) == 2 * n:
            out.append(prefix)
            return
        if opened < n:
            build(prefix + "(", opened + 1, closed)
        if closed < opened:
            build(prefix + ")", opened, closed + 1)

    build("", 0, 0)
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'n': 3}, 'expected': ['((()))', '(()())', '(())()', '()(())', '()()()']},
 {'input': {'n': 1}, 'expected': ['()']},
 {'input': {'n': 2}, 'expected': ['(())', '()()']}]

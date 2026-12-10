# Better: build prefixes, prune when the balance goes wrong
# Time: O(2^(2n)) in the worst case, much less in practice
# Space: O(n) recursion depth


def solve(n):
    out = []

    def build(prefix, balance):
        if balance < 0 or balance > n:
            return
        if len(prefix) == 2 * n:
            if balance == 0:
                out.append(prefix)
            return
        build(prefix + "(", balance + 1)
        build(prefix + ")", balance - 1)

    build("", 0)
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'n': 3}, 'expected': ['((()))', '(()())', '(())()', '()(())', '()()()']},
 {'input': {'n': 1}, 'expected': ['()']},
 {'input': {'n': 2}, 'expected': ['(())', '()()']}]

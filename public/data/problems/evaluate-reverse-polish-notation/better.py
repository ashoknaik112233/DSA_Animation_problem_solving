# Better: recursive evaluation from the last token
# Time: O(n)
# Space: O(n) recursion depth


def solve(tokens):
    pos = [len(tokens) - 1]

    def evaluate():
        tok = tokens[pos[0]]
        pos[0] -= 1
        if tok not in ("+", "-", "*", "/"):
            return int(tok)
        b = evaluate()
        a = evaluate()
        if tok == "+":
            return a + b
        if tok == "-":
            return a - b
        if tok == "*":
            return a * b
        return int(a / b)

    return evaluate()


# ---- cases ----
cases = [{'input': {'tokens': ['3', '5', '+', '2', '*']}, 'expected': 16},
 {'input': {'tokens': ['7', '-3', '/']}, 'expected': -2},
 {'input': {'tokens': ['4', '13', '5', '/', '+']}, 'expected': 6}]

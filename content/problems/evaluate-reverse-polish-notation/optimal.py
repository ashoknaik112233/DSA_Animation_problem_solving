# Optimal: one loop with a stack of numbers
# Time: O(n)
# Space: O(n)


def solve(tokens):
    stack = []
    for tok in tokens:
        if tok in ("+", "-", "*", "/"):
            b = stack.pop()
            a = stack.pop()
            if tok == "+":
                stack.append(a + b)
            elif tok == "-":
                stack.append(a - b)
            elif tok == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))
        else:
            stack.append(int(tok))
    return stack[0]


# ---- cases ----
cases = [{'input': {'tokens': ['3', '5', '+', '2', '*']}, 'expected': 16},
 {'input': {'tokens': ['7', '-3', '/']}, 'expected': -2},
 {'input': {'tokens': ['4', '13', '5', '/', '+']}, 'expected': 6}]

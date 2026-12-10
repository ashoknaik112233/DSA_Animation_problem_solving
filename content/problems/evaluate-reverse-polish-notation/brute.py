# Brute force: collapse the first operator again and again
# Time: O(n^2)
# Space: O(n)


def solve(tokens):
    items = list(tokens)
    while len(items) > 1:
        i = 0
        while items[i] not in ("+", "-", "*", "/"):
            i += 1
        a, b, op = int(items[i - 2]), int(items[i - 1]), items[i]
        if op == "+":
            v = a + b
        elif op == "-":
            v = a - b
        elif op == "*":
            v = a * b
        else:
            v = int(a / b)
        items[i - 2:i + 1] = [str(v)]
    return int(items[0])


# ---- cases ----
cases = [{'input': {'tokens': ['3', '5', '+', '2', '*']}, 'expected': 16},
 {'input': {'tokens': ['7', '-3', '/']}, 'expected': -2},
 {'input': {'tokens': ['4', '13', '5', '/', '+']}, 'expected': 6}]

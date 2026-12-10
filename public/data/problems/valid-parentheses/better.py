# Better: stack of open brackets, matched with explicit checks
# Time: O(n)
# Space: O(n)


def solve(s):
    stack = []
    for ch in s:
        if ch in "([{":
            stack.append(ch)
        else:
            if not stack:
                return False
            top = stack.pop()
            if ch == ")" and top != "(":
                return False
            elif ch == "]" and top != "[":
                return False
            elif ch == "}" and top != "{":
                return False
    return not stack


# ---- cases ----
cases = [
    {"input": {"s": "{[()()]}"}, "expected": True},
    {"input": {"s": "{(])}"}, "expected": False},
    {"input": {"s": "[{}]("}, "expected": False},
]

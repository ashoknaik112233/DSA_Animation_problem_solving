# Optimal: push the closing bracket we expect; reject odd lengths early
# Time: O(n)
# Space: O(n)


def solve(s):
    if len(s) % 2 == 1:
        return False
    closer = {"(": ")", "[": "]", "{": "}"}
    stack = []
    for ch in s:
        if ch in closer:
            stack.append(closer[ch])
        elif not stack or stack.pop() != ch:
            return False
    return not stack


# ---- cases ----
cases = [
    {"input": {"s": "{[()()]}"}, "expected": True},
    {"input": {"s": "{(])}"}, "expected": False},
    {"input": {"s": "[{}]("}, "expected": False},
]

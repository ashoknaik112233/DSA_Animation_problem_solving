# Brute force: keep deleting adjacent matching pairs
# Time: O(n^2)
# Space: O(n)


def solve(s):
    changed = True
    while changed:
        before = len(s)
        s = s.replace("()", "").replace("[]", "").replace("{}", "")
        changed = len(s) != before
    return s == ""


# ---- cases ----
cases = [
    {"input": {"s": "{[()()]}"}, "expected": True},
    {"input": {"s": "{(])}"}, "expected": False},
    {"input": {"s": "[{}]("}, "expected": False},
]

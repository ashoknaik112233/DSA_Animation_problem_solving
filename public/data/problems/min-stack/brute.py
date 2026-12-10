# Brute force: plain list, getMin scans everything
# Time: O(n) for getMin, O(1) otherwise
# Space: O(n)


def solve(ops, vals):
    stack = []
    out = []
    for op, arg in zip(ops, vals):
        if op == "push":
            stack.append(arg[0])
            out.append(None)
        elif op == "pop":
            stack.pop()
            out.append(None)
        elif op == "top":
            out.append(stack[-1])
        else:
            smallest = stack[0]
            for x in stack:
                smallest = min(smallest, x)
            out.append(smallest)
    return out


# ---- cases ----
cases = [{'input': {'ops': ['push', 'push', 'push', 'getMin', 'pop', 'getMin', 'top'],
            'vals': [[4], [1], [6], [], [], [], []]},
  'expected': [None, None, None, 1, None, 1, 1]},
 {'input': {'ops': ['push', 'push', 'getMin', 'pop', 'getMin'], 'vals': [[-2], [-5], [], [], []]},
  'expected': [None, None, -5, None, -2]},
 {'input': {'ops': ['push', 'top', 'getMin'], 'vals': [[9], [], []]}, 'expected': [None, 9, 9]}]

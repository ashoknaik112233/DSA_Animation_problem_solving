# Optimal: every entry stores (value, minimum so far)
# Time: O(1) per operation
# Space: O(n)


def solve(ops, vals):
    stack = []
    out = []
    for op, arg in zip(ops, vals):
        if op == "push":
            x = arg[0]
            low = min(x, stack[-1][1]) if stack else x
            stack.append((x, low))
            out.append(None)
        elif op == "pop":
            stack.pop()
            out.append(None)
        elif op == "top":
            out.append(stack[-1][0])
        else:
            out.append(stack[-1][1])
    return out


# ---- cases ----
cases = [{'input': {'ops': ['push', 'push', 'push', 'getMin', 'pop', 'getMin', 'top'],
            'vals': [[4], [1], [6], [], [], [], []]},
  'expected': [None, None, None, 1, None, 1, 1]},
 {'input': {'ops': ['push', 'push', 'getMin', 'pop', 'getMin'], 'vals': [[-2], [-5], [], [], []]},
  'expected': [None, None, -5, None, -2]},
 {'input': {'ops': ['push', 'top', 'getMin'], 'vals': [[9], [], []]}, 'expected': [None, 9, 9]}]

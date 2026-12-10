# Better: also keep a sorted copy for O(1) getMin
# Time: O(n) for push/pop, O(1) for top/getMin
# Space: O(n)
import bisect


def solve(ops, vals):
    stack = []
    ordered = []
    out = []
    for op, arg in zip(ops, vals):
        if op == "push":
            stack.append(arg[0])
            bisect.insort(ordered, arg[0])
            out.append(None)
        elif op == "pop":
            x = stack.pop()
            ordered.pop(bisect.bisect_left(ordered, x))
            out.append(None)
        elif op == "top":
            out.append(stack[-1])
        else:
            out.append(ordered[0])
    return out


# ---- cases ----
cases = [{'input': {'ops': ['push', 'push', 'push', 'getMin', 'pop', 'getMin', 'top'],
            'vals': [[4], [1], [6], [], [], [], []]},
  'expected': [None, None, None, 1, None, 1, 1]},
 {'input': {'ops': ['push', 'push', 'getMin', 'pop', 'getMin'], 'vals': [[-2], [-5], [], [], []]},
  'expected': [None, None, -5, None, -2]},
 {'input': {'ops': ['push', 'top', 'getMin'], 'vals': [[9], [], []]}, 'expected': [None, 9, 9]}]

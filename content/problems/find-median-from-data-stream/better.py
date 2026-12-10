# Better: keep the list sorted on insert
# Time: O(n) per add, O(1) per median
# Space: O(n)
import bisect


def solve(ops, args):
    data = []
    out = []
    for op, a in zip(ops, args):
        if op == "add":
            bisect.insort(data, a[0])
            out.append(None)
        else:
            m = len(data) // 2
            out.append(float(data[m]) if len(data) % 2 else (data[m - 1] + data[m]) / 2)
    return out


# ---- cases ----
cases = [{'input': {'ops': ['add', 'add', 'median', 'add', 'median'], 'args': [[5], [15], [], [1], []]},
  'expected': [None, None, 10.0, None, 5.0]},
 {'input': {'ops': ['add', 'median', 'add', 'median'], 'args': [[-4], [], [-2], []]},
  'expected': [None, -4.0, None, -3.0]},
 {'input': {'ops': ['add', 'add', 'add', 'add', 'median'], 'args': [[6], [2], [9], [4], []]},
  'expected': [None, None, None, None, 5.0]}]

# Brute force: sort the whole list on every median query
# Time: O(n log n) per median
# Space: O(n)


def solve(ops, args):
    data = []
    out = []
    for op, a in zip(ops, args):
        if op == "add":
            data.append(a[0])
            out.append(None)
        else:
            s = sorted(data)
            m = len(s) // 2
            out.append(float(s[m]) if len(s) % 2 else (s[m - 1] + s[m]) / 2)
    return out


# ---- cases ----
cases = [{'input': {'ops': ['add', 'add', 'median', 'add', 'median'], 'args': [[5], [15], [], [1], []]},
  'expected': [None, None, 10.0, None, 5.0]},
 {'input': {'ops': ['add', 'median', 'add', 'median'], 'args': [[-4], [], [-2], []]},
  'expected': [None, -4.0, None, -3.0]},
 {'input': {'ops': ['add', 'add', 'add', 'add', 'median'], 'args': [[6], [2], [9], [4], []]},
  'expected': [None, None, None, None, 5.0]}]

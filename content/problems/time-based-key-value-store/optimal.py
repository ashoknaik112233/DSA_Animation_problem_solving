# Optimal: per-key history + binary search for the last time <= t
# Time: O(1) per set, O(log n) per get
# Space: O(n)


def solve(ops, args):
    history = {}
    out = []
    for op, a in zip(ops, args):
        if op == "set":
            history.setdefault(a[0], []).append((a[2], a[1]))
            out.append(None)
        else:
            key, t = a
            items = history.get(key, [])
            lo, hi = 0, len(items) - 1
            found = ""
            while lo <= hi:
                mid = (lo + hi) // 2
                if items[mid][0] <= t:
                    found = items[mid][1]
                    lo = mid + 1
                else:
                    hi = mid - 1
            out.append(found)
    return out


# ---- cases ----
cases = [{'input': {'ops': ['set', 'get', 'set', 'get', 'get'],
            'args': [['mode', 'dark', 2],
                     ['mode', 3],
                     ['mode', 'light', 6],
                     ['mode', 5],
                     ['mode', 9]]},
  'expected': [None, 'dark', None, 'dark', 'light']},
 {'input': {'ops': ['set', 'get'], 'args': [['size', 'L', 10], ['size', 4]]},
  'expected': [None, '']},
 {'input': {'ops': ['get'], 'args': [['x', 1]]}, 'expected': ['']}]

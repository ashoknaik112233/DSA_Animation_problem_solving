# Brute force: one big list, scan it for every get
# Time: O(n) per get
# Space: O(n)


def solve(ops, args):
    entries = []
    out = []
    for op, a in zip(ops, args):
        if op == "set":
            entries.append((a[0], a[1], a[2]))
            out.append(None)
        else:
            key, t = a
            best_time, best = -1, ""
            for k, v, ts in entries:
                if k == key and ts <= t and ts > best_time:
                    best_time, best = ts, v
            out.append(best)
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

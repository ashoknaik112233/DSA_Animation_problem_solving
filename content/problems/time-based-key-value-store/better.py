# Better: per-key history, scanned from the newest entry
# Time: O(k) per get, k = history length of that key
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
            found = ""
            for ts, v in reversed(history.get(key, [])):
                if ts <= t:
                    found = v
                    break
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

# Brute force: one list of [key, value] in usage order
# Time: O(capacity) per operation
# Space: O(capacity)


def solve(capacity, ops, args):
    items = []
    out = []
    for op, a in zip(ops, args):
        found = None
        for i, pair in enumerate(items):
            if pair[0] == a[0]:
                found = items.pop(i)
                break
        if op == "get":
            if found:
                items.append(found)
                out.append(found[1])
            else:
                out.append(-1)
        else:
            if found is None and len(items) == capacity:
                items.pop(0)
            items.append([a[0], a[1]])
            out.append(None)
    return out


# ---- cases ----
cases = [{'input': {'capacity': 2,
            'ops': ['put', 'put', 'get', 'put', 'get', 'get'],
            'args': [[1, 10], [2, 20], [1], [3, 30], [2], [3]]},
  'expected': [None, None, 10, None, -1, 30]},
 {'input': {'capacity': 1, 'ops': ['put', 'put', 'get', 'get'], 'args': [[5, 1], [5, 2], [5], [6]]},
  'expected': [None, None, 2, -1]},
 {'input': {'capacity': 2, 'ops': ['get'], 'args': [[4]]}, 'expected': [-1]}]

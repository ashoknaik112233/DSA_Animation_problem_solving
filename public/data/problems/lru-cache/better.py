# Better: dictionary for values, list for the usage order
# Time: O(1) lookup, O(capacity) to reorder
# Space: O(capacity)


def solve(capacity, ops, args):
    values = {}
    order = []
    out = []
    for op, a in zip(ops, args):
        key = a[0]
        if op == "get":
            if key in values:
                order.remove(key)
                order.append(key)
                out.append(values[key])
            else:
                out.append(-1)
        else:
            if key in values:
                order.remove(key)
            elif len(values) == capacity:
                oldest = order.pop(0)
                del values[oldest]
            values[key] = a[1]
            order.append(key)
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

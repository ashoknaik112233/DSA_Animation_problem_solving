# Optimal: dictionary of nodes + doubly linked list
# Time: O(1) per operation
# Space: O(capacity)


class Node:
    def __init__(self, key=0, val=0):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


def solve(capacity, ops, args):
    nodes = {}
    head, tail = Node(), Node()
    head.next, tail.prev = tail, head
    out = []

    def unlink(node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def append(node):
        node.prev, node.next = tail.prev, tail
        tail.prev.next = node
        tail.prev = node

    for op, a in zip(ops, args):
        key = a[0]
        if op == "get":
            if key in nodes:
                node = nodes[key]
                unlink(node)
                append(node)
                out.append(node.val)
            else:
                out.append(-1)
        else:
            if key in nodes:
                unlink(nodes[key])
            elif len(nodes) == capacity:
                oldest = head.next
                unlink(oldest)
                del nodes[oldest.key]
            node = Node(key, a[1])
            nodes[key] = node
            append(node)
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

# Better: map every original node to its copy
# Time: O(n)
# Space: O(n)


class Node:
    def __init__(self, val, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random


def solve(head):
    copy_of = {None: None}
    node = head
    while node:
        copy_of[node] = Node(node.val)
        node = node.next
    node = head
    while node:
        copy_of[node].next = copy_of[node.next]
        copy_of[node].random = copy_of[node.random]
        node = node.next
    return copy_of[head]


# ---- cases ----
def prepare(nodes):
    made = [Node(v) for v, _ in nodes]
    for i, (v, r) in enumerate(nodes):
        if i + 1 < len(made):
            made[i].next = made[i + 1]
        if r is not None:
            made[i].random = made[r]
    return {"head": made[0] if made else None}


def finalize(head):
    order = []
    node = head
    while node:
        order.append(node)
        node = node.next
    index = {id(n): i for i, n in enumerate(order)}
    return [[n.val, index[id(n.random)] if n.random else None] for n in order]


cases = [{'input': {'nodes': [[5, None], [9, 0], [2, 3], [7, 1]]},
  'expected': [[5, None], [9, 0], [2, 3], [7, 1]]},
 {'input': {'nodes': [[4, 1], [6, 1]]}, 'expected': [[4, 1], [6, 1]]},
 {'input': {'nodes': []}, 'expected': []}]

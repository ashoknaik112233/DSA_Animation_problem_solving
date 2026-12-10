# Optimal: weave copies between originals, then unweave
# Time: O(n)
# Space: O(1) besides the copies


class Node:
    def __init__(self, val, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random


def solve(head):
    node = head
    while node:
        node.next = Node(node.val, node.next)
        node = node.next.next
    node = head
    while node:
        if node.random:
            node.next.random = node.random.next
        node = node.next.next
    dummy = Node(0)
    tail = dummy
    node = head
    while node:
        copy = node.next
        node.next = copy.next
        tail.next = copy
        tail = copy
        node = node.next
    return dummy.next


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

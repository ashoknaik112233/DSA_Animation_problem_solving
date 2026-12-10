# Brute force: find random targets by position with repeated walks
# Time: O(n^2)
# Space: O(n) for the copies


class Node:
    def __init__(self, val, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random


def solve(head):
    dummy = Node(0)
    tail = dummy
    node = head
    while node:
        tail.next = Node(node.val)
        tail = tail.next
        node = node.next
    original, copy = head, dummy.next
    while original:
        if original.random:
            index = 0
            walker = head
            while walker is not original.random:
                walker = walker.next
                index += 1
            target = dummy.next
            for _ in range(index):
                target = target.next
            copy.random = target
        original, copy = original.next, copy.next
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

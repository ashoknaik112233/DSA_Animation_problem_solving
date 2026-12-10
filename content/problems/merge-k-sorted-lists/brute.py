# Brute force: scan all heads for the smallest every step
# Time: O(N * k)
# Space: O(1)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def solve(lists):
    heads = list(lists)
    dummy = ListNode()
    tail = dummy
    while True:
        best = -1
        for i, node in enumerate(heads):
            if node and (best == -1 or node.val < heads[best].val):
                best = i
        if best == -1:
            break
        tail.next = heads[best]
        tail = tail.next
        heads[best] = heads[best].next
    return dummy.next


# ---- cases ----
def build(values):
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def to_list(node):
    out = []
    while node:
        out.append(node.val)
        node = node.next
    return out


def prepare(lists):
    return {"lists": [build(x) for x in lists]}


def finalize(result):
    return to_list(result)


cases = [{'input': {'lists': [[1, 4, 7], [2, 3, 9], [5, 6]]}, 'expected': [1, 2, 3, 4, 5, 6, 7, 9]},
 {'input': {'lists': [[], [8]]}, 'expected': [8]},
 {'input': {'lists': []}, 'expected': []}]

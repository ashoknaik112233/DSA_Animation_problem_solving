# Better: min-heap of the current heads
# Time: O(N log k)
# Space: O(k)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


import heapq


def solve(lists):
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
    dummy = ListNode()
    tail = dummy
    while heap:
        _, i, node = heapq.heappop(heap)
        tail.next = node
        tail = node
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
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

# Optimal: merge lists in pairs, round after round
# Time: O(N log k)
# Space: O(1) extra


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge(a, b):
    dummy = ListNode()
    tail = dummy
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next


def solve(lists):
    if not lists:
        return None
    lists = list(lists)
    step = 1
    while step < len(lists):
        for i in range(0, len(lists) - step, step * 2):
            lists[i] = merge(lists[i], lists[i + step])
        step *= 2
    return lists[0]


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

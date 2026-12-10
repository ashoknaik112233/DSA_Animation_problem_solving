# Better: count the length, then unlink in a second pass
# Time: O(n), two passes
# Space: O(1)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def solve(head, n):
    length = 0
    node = head
    while node:
        length += 1
        node = node.next
    dummy = ListNode(0, head)
    before = dummy
    for _ in range(length - n):
        before = before.next
    before.next = before.next.next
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


def prepare(head, **rest):
    return {"head": build(head), **rest}


def finalize(result):
    return to_list(result)


cases = [{'input': {'head': [3, 6, 9, 12, 15], 'n': 2}, 'expected': [3, 6, 9, 15]},
 {'input': {'head': [5], 'n': 1}, 'expected': []},
 {'input': {'head': [1, 2], 'n': 2}, 'expected': [2]}]

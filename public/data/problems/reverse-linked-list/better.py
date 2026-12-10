# Better: reverse the rest recursively, then attach the head
# Time: O(n)
# Space: O(n) call stack


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def solve(head):
    if head is None or head.next is None:
        return head
    new_head = solve(head.next)
    head.next.next = head
    head.next = None
    return new_head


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


cases = [{'input': {'head': [4, 8, 15, 16]}, 'expected': [16, 15, 8, 4]},
 {'input': {'head': [7, 3]}, 'expected': [3, 7]},
 {'input': {'head': []}, 'expected': []}]

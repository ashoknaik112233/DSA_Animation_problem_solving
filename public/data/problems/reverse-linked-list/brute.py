# Brute force: copy values out, build a new reversed list
# Time: O(n)
# Space: O(n) new nodes


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def solve(head):
    values = []
    node = head
    while node:
        values.append(node.val)
        node = node.next
    dummy = ListNode()
    tail = dummy
    for v in reversed(values):
        tail.next = ListNode(v)
        tail = tail.next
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


cases = [{'input': {'head': [4, 8, 15, 16]}, 'expected': [16, 15, 8, 4]},
 {'input': {'head': [7, 3]}, 'expected': [3, 7]},
 {'input': {'head': []}, 'expected': []}]

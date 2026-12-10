# Brute force: repeatedly walk to the tail and move it forward
# Time: O(n^2)
# Space: O(1)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def solve(head):
    front = head
    while front and front.next and front.next.next:
        before_tail = front
        while before_tail.next.next:
            before_tail = before_tail.next
        tail = before_tail.next
        before_tail.next = None
        tail.next = front.next
        front.next = tail
        front = tail.next
    return head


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


cases = [{'input': {'head': [1, 2, 3, 4, 5]}, 'expected': [1, 5, 2, 4, 3]},
 {'input': {'head': [10, 20, 30, 40]}, 'expected': [10, 40, 20, 30]},
 {'input': {'head': [8]}, 'expected': [8]}]

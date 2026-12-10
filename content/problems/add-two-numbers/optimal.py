# Optimal: iterative column addition with a carry
# Time: O(max(m, n))
# Space: O(1) besides the result


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def solve(a, b):
    dummy = ListNode()
    tail = dummy
    carry = 0
    while a or b or carry:
        total = carry
        if a:
            total += a.val
            a = a.next
        if b:
            total += b.val
            b = b.next
        carry = total // 10
        tail.next = ListNode(total % 10)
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


def prepare(a, b):
    return {"a": build(a), "b": build(b)}


def finalize(result):
    return to_list(result)


cases = [{'input': {'a': [3, 4, 2], 'b': [8, 6, 4]}, 'expected': [1, 1, 7]},
 {'input': {'a': [9, 9], 'b': [1]}, 'expected': [0, 0, 1]},
 {'input': {'a': [0], 'b': [0]}, 'expected': [0]}]

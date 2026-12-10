# Better: recursive merge of the two heads
# Time: O(m + n)
# Space: O(m + n) call stack


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def solve(a, b):
    if a is None:
        return b
    if b is None:
        return a
    if a.val <= b.val:
        a.next = solve(a.next, b)
        return a
    b.next = solve(a, b.next)
    return b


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


cases = [{'input': {'a': [2, 5, 9], 'b': [1, 5, 6, 12]}, 'expected': [1, 2, 5, 5, 6, 9, 12]},
 {'input': {'a': [], 'b': [3]}, 'expected': [3]},
 {'input': {'a': [], 'b': []}, 'expected': []}]

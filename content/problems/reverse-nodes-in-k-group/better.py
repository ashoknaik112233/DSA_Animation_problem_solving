# Better: reverse the first block, recurse on the rest
# Time: O(n)
# Space: O(n / k) call stack


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def solve(head, k):
    node = head
    for _ in range(k):
        if node is None:
            return head
        node = node.next
    prev, cur = None, head
    for _ in range(k):
        nxt = cur.next
        cur.next = prev
        prev, cur = cur, nxt
    head.next = solve(cur, k)
    return prev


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


cases = [{'input': {'head': [1, 2, 3, 4, 5, 6, 7], 'k': 3}, 'expected': [3, 2, 1, 6, 5, 4, 7]},
 {'input': {'head': [1, 2, 3, 4], 'k': 2}, 'expected': [2, 1, 4, 3]},
 {'input': {'head': [9, 8], 'k': 3}, 'expected': [9, 8]}]

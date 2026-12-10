# Better: nodes in an array, relink from both ends
# Time: O(n)
# Space: O(n)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def solve(head):
    nodes = []
    node = head
    while node:
        nodes.append(node)
        node = node.next
    i, j = 0, len(nodes) - 1
    while i < j:
        nodes[i].next = nodes[j]
        i += 1
        if i == j:
            break
        nodes[j].next = nodes[i]
        j -= 1
    nodes[i].next = None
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

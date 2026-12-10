# Brute force: remember visited nodes in a list
# Time: O(n^2)
# Space: O(n)


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def solve(head):
    visited = []
    node = head
    while node:
        for seen in visited:
            if seen is node:
                return True
        visited.append(node)
        node = node.next
    return False


# ---- cases ----
def prepare(values, pos):
    nodes = [ListNode(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if pos >= 0 and nodes:
        nodes[-1].next = nodes[pos]
    return {"head": nodes[0] if nodes else None}


cases = [{'input': {'values': [3, 2, 0, -4], 'pos': 1}, 'expected': True},
 {'input': {'values': [1, 2], 'pos': 0}, 'expected': True},
 {'input': {'values': [6, 7, 8], 'pos': -1}, 'expected': False}]

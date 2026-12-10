# Better: BFS carrying the maximum of the path
# Time: O(n)
# Space: O(w)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


from collections import deque


def solve(root):
    count = 0
    queue = deque([(root, root.val)] if root else [])
    while queue:
        node, best = queue.popleft()
        if node.val >= best:
            count += 1
        best = max(best, node.val)
        if node.left:
            queue.append((node.left, best))
        if node.right:
            queue.append((node.right, best))
    return count


# ---- cases ----
def build_tree(values):
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while i < len(values):
        node = queue.pop(0)
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def tree_list(root):
    out, queue = [], [root]
    while queue:
        node = queue.pop(0)
        if node is None:
            out.append(None)
            continue
        out.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out


def prepare(root, **rest):
    return {"root": build_tree(root), **rest}


cases = [{'input': {'root': [3, 1, 4, 3, None, 1, 5]}, 'expected': 4},
 {'input': {'root': [3, 3, None, 4, 2]}, 'expected': 3},
 {'input': {'root': [1]}, 'expected': 1}]

# Brute force: compare each node with every value in its subtrees
# Time: O(n^2)
# Space: O(h)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def values(node, out):
    if node:
        out.append(node.val)
        values(node.left, out)
        values(node.right, out)
    return out


def solve(root):
    if root is None:
        return True
    if any(v >= root.val for v in values(root.left, [])):
        return False
    if any(v <= root.val for v in values(root.right, [])):
        return False
    return solve(root.left) and solve(root.right)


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


cases = [{'input': {'root': [5, 2, 8, 1, 4]}, 'expected': True},
 {'input': {'root': [5, 2, 8, 1, 6]}, 'expected': False},
 {'input': {'root': [3, 3]}, 'expected': False}]

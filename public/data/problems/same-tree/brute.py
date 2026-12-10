# Brute force: serialise both trees completely, then compare
# Time: O(n)
# Space: O(n)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def serialise(node, out):
    if node is None:
        out.append(None)
        return out
    out.append(node.val)
    serialise(node.left, out)
    serialise(node.right, out)
    return out


def solve(p, q):
    return serialise(p, []) == serialise(q, [])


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


def prepare(p, q):
    return {"p": build_tree(p), "q": build_tree(q)}


cases = [{'input': {'p': [3, 1, 5], 'q': [3, 1, 5]}, 'expected': True},
 {'input': {'p': [3, 1], 'q': [3, None, 1]}, 'expected': False},
 {'input': {'p': [2, 4, 6], 'q': [2, 6, 4]}, 'expected': False}]

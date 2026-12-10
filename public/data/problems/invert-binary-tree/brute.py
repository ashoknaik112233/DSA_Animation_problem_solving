# Brute force: build a new mirrored copy of the tree
# Time: O(n)
# Space: O(n) new nodes


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def solve(root):
    if root is None:
        return None
    copy = TreeNode(root.val)
    copy.left = solve(root.right)
    copy.right = solve(root.left)
    return copy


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


def finalize(result):
    return tree_list(result)


cases = [{'input': {'root': [5, 3, 8, 1, 4, 7, 9]}, 'expected': [5, 8, 3, 9, 7, 4, 1]},
 {'input': {'root': [2, 1]}, 'expected': [2, None, 1]},
 {'input': {'root': []}, 'expected': []}]

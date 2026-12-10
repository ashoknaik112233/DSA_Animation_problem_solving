# Brute force: one walk per depth, keep the last node found
# Time: O(n * h)
# Space: O(h)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def solve(root):
    view = []
    depth = 0
    while True:
        row = []

        def collect(node, d):
            if node is None:
                return
            if d == 0:
                row.append(node.val)
                return
            collect(node.left, d - 1)
            collect(node.right, d - 1)

        collect(root, depth)
        if not row:
            return view
        view.append(row[-1])
        depth += 1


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


cases = [{'input': {'root': [1, 2, 3, None, 5, None, 4]}, 'expected': [1, 3, 4]},
 {'input': {'root': [1, 2, 3, 4]}, 'expected': [1, 3, 4]},
 {'input': {'root': []}, 'expected': []}]

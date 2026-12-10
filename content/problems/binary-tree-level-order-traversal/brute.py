# Brute force: one full DFS per depth
# Time: O(n * h)
# Space: O(h)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def collect(node, depth, out):
    if node is None:
        return
    if depth == 0:
        out.append(node.val)
        return
    collect(node.left, depth - 1, out)
    collect(node.right, depth - 1, out)


def solve(root):
    levels = []
    for d in range(height(root)):
        row = []
        collect(root, d, row)
        levels.append(row)
    return levels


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


cases = [{'input': {'root': [7, 3, 11, None, 5, 9]}, 'expected': [[7], [3, 11], [5, 9]]},
 {'input': {'root': [4]}, 'expected': [[4]]},
 {'input': {'root': []}, 'expected': []}]

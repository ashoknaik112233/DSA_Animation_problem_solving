# Better: cache each node's downward gain
# Time: O(n)
# Space: O(n)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def solve(root):
    memo = {}

    def gain(node):
        if node is None:
            return 0
        if node not in memo:
            memo[node] = max(0, node.val + max(gain(node.left), gain(node.right)))
        return memo[node]

    best = root.val
    stack = [root]
    while stack:
        node = stack.pop()
        best = max(best, node.val + gain(node.left) + gain(node.right))
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return best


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


cases = [{'input': {'root': [2, -1, 3]}, 'expected': 5},
 {'input': {'root': [-8, 9, 20, None, None, 15, 7]}, 'expected': 42},
 {'input': {'root': [-3]}, 'expected': -3}]

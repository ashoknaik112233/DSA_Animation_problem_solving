# Better: remember each height in a dictionary
# Time: O(n)
# Space: O(n)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def solve(root):
    memo = {}

    def height(node):
        if node is None:
            return 0
        if node not in memo:
            memo[node] = 1 + max(height(node.left), height(node.right))
        return memo[node]

    best = 0
    stack = [root]
    while stack:
        node = stack.pop()
        if node:
            best = max(best, height(node.left) + height(node.right))
            stack.append(node.left)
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


cases = [{'input': {'root': [1, 2, 3, 4, 5]}, 'expected': 3},
 {'input': {'root': [1, 2, None, 3, 4, 5, None, None, 6]}, 'expected': 4},
 {'input': {'root': [7]}, 'expected': 0}]

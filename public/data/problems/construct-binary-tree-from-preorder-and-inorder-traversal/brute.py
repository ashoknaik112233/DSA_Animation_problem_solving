# Brute force: slice the lists and search the root each time
# Time: O(n^2)
# Space: O(n^2) for the slices


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def solve(preorder, inorder):
    if not preorder:
        return None
    root = TreeNode(preorder[0])
    mid = inorder.index(preorder[0])
    root.left = solve(preorder[1:mid + 1], inorder[:mid])
    root.right = solve(preorder[mid + 1:], inorder[mid + 1:])
    return root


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


def finalize(result):
    return tree_list(result)


cases = [{'input': {'preorder': [8, 4, 2, 6, 12, 10], 'inorder': [2, 4, 6, 8, 10, 12]},
  'expected': [8, 4, 12, 2, 6, 10]},
 {'input': {'preorder': [1, 2], 'inorder': [2, 1]}, 'expected': [1, 2]},
 {'input': {'preorder': [5], 'inorder': [5]}, 'expected': [5]}]

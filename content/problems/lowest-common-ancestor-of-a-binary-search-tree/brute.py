# Brute force: find both root-to-node paths, compare them
# Time: O(n)
# Space: O(n)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def path_to(node, target, path):
    if node is None:
        return False
    path.append(node.val)
    if node.val == target:
        return True
    if path_to(node.left, target, path) or path_to(node.right, target, path):
        return True
    path.pop()
    return False


def solve(root, p, q):
    a, b = [], []
    path_to(root, p, a)
    path_to(root, q, b)
    answer = root.val
    for x, y in zip(a, b):
        if x != y:
            break
        answer = x
    return answer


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


cases = [{'input': {'root': [8, 3, 12, 1, 6, 10, 15, None, None, 4, 7], 'p': 4, 'q': 7}, 'expected': 6},
 {'input': {'root': [8, 3, 12, 1, 6, 10, 15, None, None, 4, 7], 'p': 4, 'q': 15}, 'expected': 8},
 {'input': {'root': [2, 1], 'p': 2, 'q': 1}, 'expected': 2}]

# Optimal: serialise both trees, search with KMP
# Time: O(m + n)
# Space: O(m + n)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def serialise(node, out):
    if node is None:
        out.append("#")
        return
    out.append(node.val)
    serialise(node.left, out)
    serialise(node.right, out)


def solve(root, sub):
    text, pattern = [], []
    serialise(root, text)
    serialise(sub, pattern)
    fail = [0] * len(pattern)
    k = 0
    for i in range(1, len(pattern)):
        while k and pattern[i] != pattern[k]:
            k = fail[k - 1]
        if pattern[i] == pattern[k]:
            k += 1
        fail[i] = k
    k = 0
    for token in text:
        while k and token != pattern[k]:
            k = fail[k - 1]
        if token == pattern[k]:
            k += 1
        if k == len(pattern):
            return True
    return False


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


def prepare(root, sub):
    return {"root": build_tree(root), "sub": build_tree(sub)}


cases = [{'input': {'root': [3, 4, 5, 1, 2], 'sub': [4, 1, 2]}, 'expected': True},
 {'input': {'root': [3, 4, 5, 1, 2, None, None, None, None, 0], 'sub': [4, 1, 2]},
  'expected': False},
 {'input': {'root': [12], 'sub': [2]}, 'expected': False}]

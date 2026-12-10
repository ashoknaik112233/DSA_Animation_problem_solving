# Better: pre-order tokens with '#' for empty children
# Time: O(n)
# Space: O(n)


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def serialize(root):
    out = []

    def walk(node):
        if node is None:
            out.append("#")
            return
        out.append(str(node.val))
        walk(node.left)
        walk(node.right)

    walk(root)
    return ",".join(out)


def deserialize(text):
    tokens = text.split(",")
    pos = [0]

    def build():
        tok = tokens[pos[0]]
        pos[0] += 1
        if tok == "#":
            return None
        node = TreeNode(int(tok))
        node.left = build()
        node.right = build()
        return node

    return build()


def solve(root):
    return deserialize(serialize(root))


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


cases = [{'input': {'root': [5, 2, 9, None, None, 7, 11]}, 'expected': [5, 2, 9, None, None, 7, 11]},
 {'input': {'root': [-1, None, -2]}, 'expected': [-1, None, -2]},
 {'input': {'root': []}, 'expected': []}]

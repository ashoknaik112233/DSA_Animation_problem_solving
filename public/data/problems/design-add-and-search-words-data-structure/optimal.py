# Optimal: trie, branch only at '.' positions
# Time: O(L) to add, O(L) per search without dots
# Space: O(total letters stored)


def solve(ops, args):
    root = {}
    out = []

    def match(node, w, i):
        if i == len(w):
            return "$" in node
        if w[i] == ".":
            return any(match(child, w, i + 1) for ch, child in node.items() if ch != "$")
        return w[i] in node and match(node[w[i]], w, i + 1)

    for op, w in zip(ops, args):
        if op == "addWord":
            node = root
            for ch in w:
                node = node.setdefault(ch, {})
            node["$"] = True
            out.append(None)
        else:
            out.append(match(root, w, 0))
    return out


# ---- cases ----
cases = [{'input': {'ops': ['addWord', 'addWord', 'search', 'search', 'search'],
            'args': ['cat', 'cut', 'c.t', 'ca', '.at']},
  'expected': [None, None, True, False, True]},
 {'input': {'ops': ['addWord', 'search'], 'args': ['sun', '...']}, 'expected': [None, True]},
 {'input': {'ops': ['addWord', 'search'], 'args': ['sun', 's.ns']}, 'expected': [None, False]}]

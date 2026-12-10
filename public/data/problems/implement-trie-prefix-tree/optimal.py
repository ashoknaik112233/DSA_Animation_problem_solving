# Optimal: trie of nested dictionaries
# Time: O(L) per operation
# Space: O(total letters stored)


def solve(ops, args):
    root = {}
    out = []
    for op, w in zip(ops, args):
        node = root
        if op == "insert":
            for ch in w:
                node = node.setdefault(ch, {})
            node["$"] = True
            out.append(None)
            continue
        found = True
        for ch in w:
            if ch not in node:
                found = False
                break
            node = node[ch]
        if op == "search":
            out.append(found and "$" in node)
        else:
            out.append(found)
    return out


# ---- cases ----
cases = [{'input': {'ops': ['insert', 'search', 'search', 'startsWith', 'insert', 'search'],
            'args': ['plan', 'plan', 'pla', 'pla', 'pla', 'pla']},
  'expected': [None, True, False, True, None, True]},
 {'input': {'ops': ['insert', 'startsWith', 'search'], 'args': ['moon', 'moose', 'mo']},
  'expected': [None, False, False]},
 {'input': {'ops': ['search'], 'args': ['a']}, 'expected': [False]}]

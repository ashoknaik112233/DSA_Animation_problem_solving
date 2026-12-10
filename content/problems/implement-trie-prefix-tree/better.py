# Better: a set of words and a set of all their prefixes
# Time: O(L^2) insert, O(L) query
# Space: O(N * L^2)


def solve(ops, args):
    words = set()
    prefixes = set()
    out = []
    for op, w in zip(ops, args):
        if op == "insert":
            words.add(w)
            for i in range(1, len(w) + 1):
                prefixes.add(w[:i])
            out.append(None)
        elif op == "search":
            out.append(w in words)
        else:
            out.append(w in prefixes)
    return out


# ---- cases ----
cases = [{'input': {'ops': ['insert', 'search', 'search', 'startsWith', 'insert', 'search'],
            'args': ['plan', 'plan', 'pla', 'pla', 'pla', 'pla']},
  'expected': [None, True, False, True, None, True]},
 {'input': {'ops': ['insert', 'startsWith', 'search'], 'args': ['moon', 'moose', 'mo']},
  'expected': [None, False, False]},
 {'input': {'ops': ['search'], 'args': ['a']}, 'expected': [False]}]

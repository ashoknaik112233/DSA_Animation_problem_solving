# Better: group words by length
# Time: O(N_L * L) per search, N_L = words of that length
# Space: O(N * L)


def solve(ops, args):
    by_length = {}
    out = []
    for op, w in zip(ops, args):
        if op == "addWord":
            by_length.setdefault(len(w), []).append(w)
            out.append(None)
            continue
        found = False
        for word in by_length.get(len(w), []):
            if all(p == "." or p == c for p, c in zip(w, word)):
                found = True
                break
        out.append(found)
    return out


# ---- cases ----
cases = [{'input': {'ops': ['addWord', 'addWord', 'search', 'search', 'search'],
            'args': ['cat', 'cut', 'c.t', 'ca', '.at']},
  'expected': [None, None, True, False, True]},
 {'input': {'ops': ['addWord', 'search'], 'args': ['sun', '...']}, 'expected': [None, True]},
 {'input': {'ops': ['addWord', 'search'], 'args': ['sun', 's.ns']}, 'expected': [None, False]}]

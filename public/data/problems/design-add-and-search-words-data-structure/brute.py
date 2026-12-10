# Brute force: compare the pattern with every stored word
# Time: O(N * L) per search
# Space: O(N * L)


def solve(ops, args):
    words = []
    out = []
    for op, w in zip(ops, args):
        if op == "addWord":
            words.append(w)
            out.append(None)
            continue
        found = False
        for word in words:
            if len(word) == len(w) and all(p == "." or p == c for p, c in zip(w, word)):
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

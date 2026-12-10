# Brute force: list of words, compare against each one
# Time: O(N * L) per query
# Space: O(N * L)


def solve(ops, args):
    words = []
    out = []
    for op, w in zip(ops, args):
        if op == "insert":
            words.append(w)
            out.append(None)
        elif op == "search":
            out.append(any(x == w for x in words))
        else:
            out.append(any(x[:len(w)] == w for x in words))
    return out


# ---- cases ----
cases = [{'input': {'ops': ['insert', 'search', 'search', 'startsWith', 'insert', 'search'],
            'args': ['plan', 'plan', 'pla', 'pla', 'pla', 'pla']},
  'expected': [None, True, False, True, None, True]},
 {'input': {'ops': ['insert', 'startsWith', 'search'], 'args': ['moon', 'moose', 'mo']},
  'expected': [None, False, False]},
 {'input': {'ops': ['search'], 'args': ['a']}, 'expected': [False]}]

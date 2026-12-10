# Better: letter edges + DFS post-order topological sort
# Time: O(total length of words)
# Space: O(k^2) edges at most


def solve(words):
    after = {ch: set() for w in words for ch in w}
    for a, b in zip(words, words[1:]):
        for x, y in zip(a, b):
            if x != y:
                after[x].add(y)
                break
        else:
            if len(a) > len(b):
                return ""
    state, out = {}, []

    def visit(ch):
        if state.get(ch) == 1:
            return False
        if state.get(ch) == 2:
            return True
        state[ch] = 1
        for nxt in after[ch]:
            if not visit(nxt):
                return False
        state[ch] = 2
        out.append(ch)
        return True

    for ch in after:
        if not visit(ch):
            return ""
    return "".join(reversed(out))


# ---- cases ----
cases = [{'input': {'words': ['cc', 'cb', 'cd', 'bd', 'ba', 'a']}, 'expected': 'cbda'},
 {'input': {'words': ['ab', 'a']}, 'expected': ''},
 {'input': {'words': ['q', 'r']}, 'expected': 'qr'}]

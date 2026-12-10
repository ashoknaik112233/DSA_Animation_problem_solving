# Optimal: letter edges + Kahn's algorithm
# Time: O(total length of words)
# Space: O(k^2) edges at most
from collections import deque


def solve(words):
    after = {ch: set() for w in words for ch in w}
    indeg = {ch: 0 for ch in after}
    for a, b in zip(words, words[1:]):
        for x, y in zip(a, b):
            if x != y:
                if y not in after[x]:
                    after[x].add(y)
                    indeg[y] += 1
                break
        else:
            if len(a) > len(b):
                return ""
    queue = deque(ch for ch in indeg if indeg[ch] == 0)
    out = []
    while queue:
        ch = queue.popleft()
        out.append(ch)
        for nxt in after[ch]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                queue.append(nxt)
    return "".join(out) if len(out) == len(indeg) else ""


# ---- cases ----
cases = [{'input': {'words': ['cc', 'cb', 'cd', 'bd', 'ba', 'a']}, 'expected': 'cbda'},
 {'input': {'words': ['ab', 'a']}, 'expected': ''},
 {'input': {'words': ['q', 'r']}, 'expected': 'qr'}]

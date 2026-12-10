# Optimal: bidirectional BFS on pattern buckets
# Time: O(N * L^2) worst case, much less in practice
# Space: O(N * L^2)
from collections import defaultdict


def solve(beginWord, endWord, wordList):
    if endWord not in wordList:
        return 0
    buckets = defaultdict(list)
    for w in wordList:
        for i in range(len(w)):
            buckets[w[:i] + "*" + w[i + 1:]].append(w)
    front, back = {beginWord}, {endWord}
    seen = {beginWord, endWord}
    steps = 1
    while front and back:
        if len(front) > len(back):
            front, back = back, front
        steps += 1
        nxt = set()
        for word in front:
            for i in range(len(word)):
                for nb in buckets[word[:i] + "*" + word[i + 1:]]:
                    if nb in back:
                        return steps
                    if nb not in seen:
                        seen.add(nb)
                        nxt.add(nb)
        front = nxt
    return 0


# ---- cases ----
cases = [{'input': {'beginWord': 'cold',
            'endWord': 'warm',
            'wordList': ['cord', 'card', 'ward', 'warm', 'worm', 'word', 'wore']},
  'expected': 5},
 {'input': {'beginWord': 'pin', 'endWord': 'pan', 'wordList': ['pun', 'pen']}, 'expected': 0},
 {'input': {'beginWord': 'aa', 'endWord': 'bb', 'wordList': ['ab', 'bb']}, 'expected': 3}]

# Better: BFS using wildcard-pattern buckets
# Time: O(N * L^2)
# Space: O(N * L^2)
from collections import defaultdict, deque


def solve(beginWord, endWord, wordList):
    if endWord not in wordList:
        return 0
    buckets = defaultdict(list)
    for w in wordList:
        for i in range(len(w)):
            buckets[w[:i] + "*" + w[i + 1:]].append(w)
    queue = deque([(beginWord, 1)])
    seen = {beginWord}
    while queue:
        word, steps = queue.popleft()
        if word == endWord:
            return steps
        for i in range(len(word)):
            for nb in buckets[word[:i] + "*" + word[i + 1:]]:
                if nb not in seen:
                    seen.add(nb)
                    queue.append((nb, steps + 1))
    return 0


# ---- cases ----
cases = [{'input': {'beginWord': 'cold',
            'endWord': 'warm',
            'wordList': ['cord', 'card', 'ward', 'warm', 'worm', 'word', 'wore']},
  'expected': 5},
 {'input': {'beginWord': 'pin', 'endWord': 'pan', 'wordList': ['pun', 'pen']}, 'expected': 0},
 {'input': {'beginWord': 'aa', 'endWord': 'bb', 'wordList': ['ab', 'bb']}, 'expected': 3}]

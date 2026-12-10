# Brute force: BFS, find neighbours by comparing with every word
# Time: O(N^2 * L)
# Space: O(N)
from collections import deque


def solve(beginWord, endWord, wordList):
    if endWord not in wordList:
        return 0
    queue = deque([(beginWord, 1)])
    seen = {beginWord}
    while queue:
        word, steps = queue.popleft()
        if word == endWord:
            return steps
        for other in wordList:
            if other not in seen and sum(a != b for a, b in zip(word, other)) == 1:
                seen.add(other)
                queue.append((other, steps + 1))
    return 0


# ---- cases ----
cases = [{'input': {'beginWord': 'cold',
            'endWord': 'warm',
            'wordList': ['cord', 'card', 'ward', 'warm', 'worm', 'word', 'wore']},
  'expected': 5},
 {'input': {'beginWord': 'pin', 'endWord': 'pan', 'wordList': ['pun', 'pen']}, 'expected': 0},
 {'input': {'beginWord': 'aa', 'endWord': 'bb', 'wordList': ['ab', 'bb']}, 'expected': 3}]

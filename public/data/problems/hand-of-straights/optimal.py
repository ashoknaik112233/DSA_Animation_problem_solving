# Optimal: start count[v] groups at v in one step
# Time: O(n log n)
# Space: O(n)
from collections import Counter


def solve(hand, groupSize):
    if len(hand) % groupSize:
        return False
    count = Counter(hand)
    for v in sorted(count):
        c = count[v]
        if c == 0:
            continue
        for w in range(v, v + groupSize):
            if count[w] < c:
                return False
            count[w] -= c
    return True


# ---- cases ----
cases = [{'input': {'hand': [5, 1, 3, 2, 4, 6], 'groupSize': 3}, 'expected': True},
 {'input': {'hand': [1, 1, 2, 3], 'groupSize': 2}, 'expected': False},
 {'input': {'hand': [7], 'groupSize': 1}, 'expected': True}]

# Better: counts, start each group at the smallest remaining value
# Time: O(n log n + n * k)
# Space: O(n)
from collections import Counter


def solve(hand, groupSize):
    if len(hand) % groupSize:
        return False
    count = Counter(hand)
    for v in sorted(count):
        while count[v] > 0:
            for w in range(v, v + groupSize):
                if count[w] <= 0:
                    return False
                count[w] -= 1
    return True


# ---- cases ----
cases = [{'input': {'hand': [5, 1, 3, 2, 4, 6], 'groupSize': 3}, 'expected': True},
 {'input': {'hand': [1, 1, 2, 3], 'groupSize': 2}, 'expected': False},
 {'input': {'hand': [7], 'groupSize': 1}, 'expected': True}]

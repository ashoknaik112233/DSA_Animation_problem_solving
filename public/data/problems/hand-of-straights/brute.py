# Brute force: sorted list, remove each group card by card
# Time: O(n^2)
# Space: O(n)


def solve(hand, groupSize):
    if len(hand) % groupSize:
        return False
    cards = sorted(hand)
    while cards:
        first = cards[0]
        for v in range(first, first + groupSize):
            if v not in cards:
                return False
            cards.remove(v)
    return True


# ---- cases ----
cases = [{'input': {'hand': [5, 1, 3, 2, 4, 6], 'groupSize': 3}, 'expected': True},
 {'input': {'hand': [1, 1, 2, 3], 'groupSize': 2}, 'expected': False},
 {'input': {'hand': [7], 'groupSize': 1}, 'expected': True}]

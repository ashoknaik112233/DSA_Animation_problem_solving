# Brute force: try every ordering of the letters
# Time: O(k! * total length)
# Space: O(k)
from itertools import permutations


def solve(words):
    letters = sorted(set("".join(words)))
    for order in permutations(letters):
        rank = {ch: i for i, ch in enumerate(order)}
        keys = [[rank[ch] for ch in w] for w in words]
        if all(keys[i] <= keys[i + 1] for i in range(len(keys) - 1)):
            return "".join(order)
    return ""


# ---- cases ----
cases = [{'input': {'words': ['cc', 'cb', 'cd', 'bd', 'ba', 'a']}, 'expected': 'cbda'},
 {'input': {'words': ['ab', 'a']}, 'expected': ''},
 {'input': {'words': ['q', 'r']}, 'expected': 'qr'}]

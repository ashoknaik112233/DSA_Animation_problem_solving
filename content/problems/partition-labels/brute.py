# Brute force: try every cut, check no letter crosses it
# Time: O(n^2)
# Space: O(n)


def solve(s):
    sizes = []
    start = 0
    for cut in range(1, len(s) + 1):
        if not set(s[start:cut]) & set(s[cut:]):
            sizes.append(cut - start)
            start = cut
    return sizes


# ---- cases ----
cases = [{'input': {'s': 'abacdcdeff'}, 'expected': [3, 4, 1, 2]},
 {'input': {'s': 'zz'}, 'expected': [2]},
 {'input': {'s': 'abc'}, 'expected': [1, 1, 1]}]

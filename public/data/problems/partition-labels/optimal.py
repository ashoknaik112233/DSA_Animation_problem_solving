# Optimal: last-occurrence greedy in one pass
# Time: O(n)
# Space: O(26)


def solve(s):
    last = {ch: i for i, ch in enumerate(s)}
    sizes = []
    start = end = 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            sizes.append(end - start + 1)
            start = i + 1
    return sizes


# ---- cases ----
cases = [{'input': {'s': 'abacdcdeff'}, 'expected': [3, 4, 1, 2]},
 {'input': {'s': 'zz'}, 'expected': [2]},
 {'input': {'s': 'abc'}, 'expected': [1, 1, 1]}]

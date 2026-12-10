# Brute force: append and re-sort after every arrival
# Time: O(n log n) per add
# Space: O(n)


def solve(k, nums, adds):
    scores = list(nums)
    out = []
    for x in adds:
        scores.append(x)
        scores.sort()
        out.append(scores[-k])
    return out


# ---- cases ----
cases = [{'input': {'k': 3, 'nums': [4, 5, 8, 2], 'adds': [3, 5, 10, 9, 4]}, 'expected': [4, 5, 5, 8, 8]},
 {'input': {'k': 1, 'nums': [], 'adds': [-3, -2, -4]}, 'expected': [-3, -2, -2]},
 {'input': {'k': 2, 'nums': [0], 'adds': [-1, 1]}, 'expected': [-1, 0]}]

# Better: count with a dictionary, then sort values by count
# Time: O(n + u log u)
# Space: O(u)


def solve(nums, k):
    count = {}
    for x in nums:
        count[x] = count.get(x, 0) + 1
    ranked = sorted(count, key=lambda v: count[v], reverse=True)
    return ranked[:k]


# ---- cases ----
def normalize(values):
    return sorted(values)


cases = [
    {"input": {"nums": [4, 4, 7, 7, 7, 2, 9, 4, 7], "k": 2}, "expected": [7, 4]},
    {"input": {"nums": [5, 5, 6, 6, 6, 8], "k": 1}, "expected": [6]},
    {"input": {"nums": [3, 1, 3, 2, 1, 3], "k": 2}, "expected": [3, 1]},
]

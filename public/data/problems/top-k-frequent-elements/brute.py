# Brute force: count each value by rescanning, then pick the max k times
# Time: O(n * u)  (u = number of distinct values)
# Space: O(u)


def solve(nums, k):
    values = []
    counts = []
    for x in nums:
        if x in values:
            continue
        c = 0
        for y in nums:
            if y == x:
                c += 1
        values.append(x)
        counts.append(c)
    result = []
    for _ in range(k):
        best = 0
        for i in range(1, len(counts)):
            if counts[i] > counts[best]:
                best = i
        result.append(values[best])
        counts[best] = -1
    return result


# ---- cases ----
def normalize(values):
    return sorted(values)


cases = [
    {"input": {"nums": [4, 4, 7, 7, 7, 2, 9, 4, 7], "k": 2}, "expected": [7, 4]},
    {"input": {"nums": [5, 5, 6, 6, 6, 8], "k": 1}, "expected": [6]},
    {"input": {"nums": [3, 1, 3, 2, 1, 3], "k": 2}, "expected": [3, 1]},
]

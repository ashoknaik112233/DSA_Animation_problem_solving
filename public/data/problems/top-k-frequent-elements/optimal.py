# Optimal: bucket sort by frequency
# Time: O(n)
# Space: O(n)


def solve(nums, k):
    count = {}
    for x in nums:
        count[x] = count.get(x, 0) + 1
    buckets = [[] for _ in range(len(nums) + 1)]
    for value, c in count.items():
        buckets[c].append(value)
    result = []
    for c in range(len(buckets) - 1, 0, -1):
        for value in buckets[c]:
            result.append(value)
            if len(result) == k:
                return result
    return result


# ---- cases ----
def normalize(values):
    return sorted(values)


cases = [
    {"input": {"nums": [4, 4, 7, 7, 7, 2, 9, 4, 7], "k": 2}, "expected": [7, 4]},
    {"input": {"nums": [5, 5, 6, 6, 6, 8], "k": 1}, "expected": [6]},
    {"input": {"nums": [3, 1, 3, 2, 1, 3], "k": 2}, "expected": [3, 1]},
]

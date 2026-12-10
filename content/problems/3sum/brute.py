# Brute force: every index triple, deduplicated with a set
# Time: O(n^3)
# Space: O(t)  (t = number of triples)


def solve(nums):
    n = len(nums)
    found = set()
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                if nums[i] + nums[j] + nums[k] == 0:
                    found.add(tuple(sorted((nums[i], nums[j], nums[k]))))
    return [list(t) for t in found]


# ---- cases ----
def normalize(triples):
    return sorted(sorted(t) for t in triples)


cases = [
    {"input": {"nums": [-2, 0, 3, -1, 1, 2]}, "expected": [[-2, -1, 3], [-2, 0, 2], [-1, 0, 1]]},
    {"input": {"nums": [4, -4, 0, 4]}, "expected": [[-4, 0, 4]]},
    {"input": {"nums": [1, 2, -1]}, "expected": []},
]

# Better: fix one value, then Two Sum with a hash set
# Time: O(n^2)
# Space: O(n + t)


def solve(nums):
    n = len(nums)
    found = set()
    for i in range(n):
        seen = set()
        for j in range(i + 1, n):
            need = -(nums[i] + nums[j])
            if need in seen:
                found.add(tuple(sorted((nums[i], nums[j], need))))
            seen.add(nums[j])
    return [list(t) for t in found]


# ---- cases ----
def normalize(triples):
    return sorted(sorted(t) for t in triples)


cases = [
    {"input": {"nums": [-2, 0, 3, -1, 1, 2]}, "expected": [[-2, -1, 3], [-2, 0, 2], [-1, 0, 1]]},
    {"input": {"nums": [4, -4, 0, 4]}, "expected": [[-4, 0, 4]]},
    {"input": {"nums": [1, 2, -1]}, "expected": []},
]

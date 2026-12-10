# Better: backtracking, deduplicate with a set of tuples
# Time: O(n * 2^n)
# Space: O(n * 2^n)


def solve(nums):
    nums = sorted(nums)
    seen = set()
    path = []

    def build(start):
        seen.add(tuple(path))
        for i in range(start, len(nums)):
            path.append(nums[i])
            build(i + 1)
            path.pop()

    build(0)
    return [list(t) for t in seen]


# ---- cases ----
def normalize(value):
    return sorted(sorted(x) if isinstance(x, list) else x for x in value)


cases = [{'input': {'nums': [3, 1, 3]}, 'expected': [[], [1], [3], [1, 3], [3, 3], [1, 3, 3]]},
 {'input': {'nums': [0]}, 'expected': [[], [0]]},
 {'input': {'nums': [2, 2, 2]}, 'expected': [[], [2], [2, 2], [2, 2, 2]]}]

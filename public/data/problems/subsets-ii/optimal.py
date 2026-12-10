# Optimal: sort, then skip equal values at the same depth
# Time: O(n * 2^n)
# Space: O(n) working memory besides the output


def solve(nums):
    nums = sorted(nums)
    out = []
    path = []

    def build(start):
        out.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            path.append(nums[i])
            build(i + 1)
            path.pop()

    build(0)
    return out


# ---- cases ----
def normalize(value):
    return sorted(sorted(x) if isinstance(x, list) else x for x in value)


cases = [{'input': {'nums': [3, 1, 3]}, 'expected': [[], [1], [3], [1, 3], [3, 3], [1, 3, 3]]},
 {'input': {'nums': [0]}, 'expected': [[], [0]]},
 {'input': {'nums': [2, 2, 2]}, 'expected': [[], [2], [2, 2], [2, 2, 2]]}]

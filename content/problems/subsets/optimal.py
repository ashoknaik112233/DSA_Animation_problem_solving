# Optimal: backtracking with one shared path
# Time: O(n * 2^n)
# Space: O(n) working memory besides the output


def solve(nums):
    out = []
    path = []

    def build(start):
        out.append(path[:])
        for i in range(start, len(nums)):
            path.append(nums[i])
            build(i + 1)
            path.pop()

    build(0)
    return out


# ---- cases ----
def normalize(value):
    return sorted(sorted(x) if isinstance(x, list) else x for x in value)


cases = [{'input': {'nums': [4, 7, 9]}, 'expected': [[], [4], [7], [9], [4, 7], [4, 9], [7, 9], [4, 7, 9]]},
 {'input': {'nums': [0]}, 'expected': [[], [0]]},
 {'input': {'nums': [2, 5]}, 'expected': [[], [2], [5], [2, 5]]}]

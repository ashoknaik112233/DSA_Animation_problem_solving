# Better: backtracking, skip values already on the path
# Time: O(n^2 * n!)
# Space: O(n) recursion besides the output


def solve(nums):
    out = []
    path = []

    def build():
        if len(path) == len(nums):
            out.append(path[:])
            return
        for x in nums:
            if x not in path:
                path.append(x)
                build()
                path.pop()

    build()
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'nums': [1, 2, 3]},
  'expected': [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]},
 {'input': {'nums': [5, 8]}, 'expected': [[5, 8], [8, 5]]},
 {'input': {'nums': [4]}, 'expected': [[4]]}]

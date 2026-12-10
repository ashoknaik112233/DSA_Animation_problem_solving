# Better: DP from the end, good[i] = some jump lands on a good stone
# Time: O(n^2)
# Space: O(n)


def solve(nums):
    n = len(nums)
    good = [False] * n
    good[-1] = True
    for i in range(n - 2, -1, -1):
        for j in range(i + 1, min(n, i + nums[i] + 1)):
            if good[j]:
                good[i] = True
                break
    return good[0]


# ---- cases ----
cases = [{'input': {'nums': [1, 3, 0, 0, 2]}, 'expected': True},
 {'input': {'nums': [3, 1, 0, 0, 5]}, 'expected': False},
 {'input': {'nums': [0]}, 'expected': True}]

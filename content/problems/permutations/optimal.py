# Optimal: swap each candidate into place, recurse, swap back
# Time: O(n * n!)
# Space: O(n) recursion besides the output


def solve(nums):
    arr = list(nums)
    out = []

    def build(i):
        if i == len(arr):
            out.append(arr[:])
            return
        for j in range(i, len(arr)):
            arr[i], arr[j] = arr[j], arr[i]
            build(i + 1)
            arr[i], arr[j] = arr[j], arr[i]

    build(0)
    return out


# ---- cases ----
def normalize(value):
    return sorted(value)


cases = [{'input': {'nums': [1, 2, 3]},
  'expected': [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]},
 {'input': {'nums': [5, 8]}, 'expected': [[5, 8], [8, 5]]},
 {'input': {'nums': [4]}, 'expected': [[4]]}]

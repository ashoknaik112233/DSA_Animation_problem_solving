# Brute force: every bitmask from 0 to 2^n - 1
# Time: O(n * 2^n)
# Space: O(n * 2^n) for the output


def solve(nums):
    n = len(nums)
    out = []
    for mask in range(1 << n):
        subset = []
        for i in range(n):
            if mask >> i & 1:
                subset.append(nums[i])
        out.append(subset)
    return out


# ---- cases ----
def normalize(value):
    return sorted(sorted(x) if isinstance(x, list) else x for x in value)


cases = [{'input': {'nums': [4, 7, 9]}, 'expected': [[], [4], [7], [9], [4, 7], [4, 9], [7, 9], [4, 7, 9]]},
 {'input': {'nums': [0]}, 'expected': [[], [0]]},
 {'input': {'nums': [2, 5]}, 'expected': [[], [2], [5], [2, 5]]}]

# Brute force: all bitmasks, deduplicate with a set
# Time: O(n * 2^n * log n)
# Space: O(n * 2^n)


def solve(nums):
    n = len(nums)
    seen = set()
    out = []
    for mask in range(1 << n):
        subset = sorted(nums[i] for i in range(n) if mask >> i & 1)
        key = tuple(subset)
        if key not in seen:
            seen.add(key)
            out.append(subset)
    return out


# ---- cases ----
def normalize(value):
    return sorted(sorted(x) if isinstance(x, list) else x for x in value)


cases = [{'input': {'nums': [3, 1, 3]}, 'expected': [[], [1], [3], [1, 3], [3, 3], [1, 3, 3]]},
 {'input': {'nums': [0]}, 'expected': [[], [0]]},
 {'input': {'nums': [2, 2, 2]}, 'expected': [[], [2], [2, 2], [2, 2, 2]]}]

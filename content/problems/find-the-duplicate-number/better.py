# Better: remember seen values in a set
# Time: O(n)
# Space: O(n)


def solve(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return x
        seen.add(x)
    return -1


# ---- cases ----
cases = [{'input': {'nums': [2, 5, 1, 4, 3, 5]}, 'expected': 5},
 {'input': {'nums': [1, 1]}, 'expected': 1},
 {'input': {'nums': [3, 3, 3, 1]}, 'expected': 3}]

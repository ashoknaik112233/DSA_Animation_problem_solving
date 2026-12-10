# Better: a set that toggles each number
# Time: O(n)
# Space: O(n)


def solve(nums):
    odd = set()
    for x in nums:
        if x in odd:
            odd.remove(x)
        else:
            odd.add(x)
    return odd.pop()


# ---- cases ----
cases = [{'input': {'nums': [7, 3, 5, 3, 7]}, 'expected': 5},
 {'input': {'nums': [1]}, 'expected': 1},
 {'input': {'nums': [-2, 9, 9]}, 'expected': -2}]

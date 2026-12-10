# Brute force: look at every value
# Time: O(n)
# Space: O(1)


def solve(nums):
    smallest = nums[0]
    for x in nums:
        if x < smallest:
            smallest = x
    return smallest


# ---- cases ----
cases = [{'input': {'nums': [15, 18, 22, 3, 7, 11]}, 'expected': 3},
 {'input': {'nums': [2, 4, 6, 8]}, 'expected': 2},
 {'input': {'nums': [5, 1]}, 'expected': 1}]

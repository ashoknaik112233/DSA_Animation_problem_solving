# Optimal: Floyd's cycle detection on index -> nums[index]
# Time: O(n)
# Space: O(1)


def solve(nums):
    slow = fast = 0
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    slow = 0
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow


# ---- cases ----
cases = [{'input': {'nums': [2, 5, 1, 4, 3, 5]}, 'expected': 5},
 {'input': {'nums': [1, 1]}, 'expected': 1},
 {'input': {'nums': [3, 3, 3, 1]}, 'expected': 3}]

# Optimal: two pointers moving towards each other
# Time: O(n)
# Space: O(1)


def solve(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            left += 1
        else:
            right -= 1
    return []


# ---- cases ----
cases = [{'input': {'numbers': [1, 3, 4, 6, 8, 11, 15], 'target': 14}, 'expected': [2, 6]},
 {'input': {'numbers': [-4, 0, 5], 'target': 1}, 'expected': [1, 3]},
 {'input': {'numbers': [2, 2, 7], 'target': 4}, 'expected': [1, 2]}]

# Brute force: try every pair
# Time: O(n^2)
# Space: O(1)


def solve(numbers, target):
    n = len(numbers)
    for i in range(n):
        for j in range(i + 1, n):
            if numbers[i] + numbers[j] == target:
                return [i + 1, j + 1]
    return []


# ---- cases ----
cases = [{'input': {'numbers': [1, 3, 4, 6, 8, 11, 15], 'target': 14}, 'expected': [2, 6]},
 {'input': {'numbers': [-4, 0, 5], 'target': 1}, 'expected': [1, 3]},
 {'input': {'numbers': [2, 2, 7], 'target': 4}, 'expected': [1, 2]}]

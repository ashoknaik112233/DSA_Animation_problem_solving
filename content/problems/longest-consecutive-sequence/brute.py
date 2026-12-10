# Brute force: from every value, count upward using list scans
# Time: O(n^3)
# Space: O(1)


def solve(nums):
    best = 0
    for x in nums:
        length = 1
        while x + length in nums:
            length += 1
        best = max(best, length)
    return best


# ---- cases ----
cases = [{'input': {'nums': [9, 1, 4, 7, 3, 2, 8]}, 'expected': 4},
 {'input': {'nums': [5, 5, 6, 20]}, 'expected': 2},
 {'input': {'nums': []}, 'expected': 0}]

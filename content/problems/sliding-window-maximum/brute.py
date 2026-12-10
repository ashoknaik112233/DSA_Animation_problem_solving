# Brute force: take max of every window
# Time: O(n * k)
# Space: O(1) besides the output


def solve(nums, k):
    out = []
    for i in range(len(nums) - k + 1):
        out.append(max(nums[i:i + k]))
    return out


# ---- cases ----
cases = [{'input': {'nums': [2, 6, -1, 3, 1, 4, 5, 0], 'k': 3}, 'expected': [6, 6, 3, 4, 5, 5]},
 {'input': {'nums': [7], 'k': 1}, 'expected': [7]},
 {'input': {'nums': [9, 8, 7, 6], 'k': 2}, 'expected': [9, 8, 7]}]

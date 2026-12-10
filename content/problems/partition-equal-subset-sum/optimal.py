# Optimal: reachable sums packed into the bits of one integer
# Time: O(n * target / 64)
# Space: O(target / 64)


def solve(nums):
    total = sum(nums)
    if total % 2:
        return False
    target = total // 2
    bits = 1
    for x in nums:
        bits |= bits << x
    return bool(bits >> target & 1)


# ---- cases ----
cases = [{'input': {'nums': [3, 1, 5, 9, 2]}, 'expected': True},
 {'input': {'nums': [2, 3, 4]}, 'expected': False},
 {'input': {'nums': [1, 2, 5]}, 'expected': False}]

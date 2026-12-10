# Optimal: sorted backtracking, skip equal neighbours, break when too big
# Time: O(2^n) worst case, heavily pruned
# Space: O(n) recursion


def solve(candidates, target):
    nums = sorted(candidates)
    out = []
    path = []

    def build(start, remaining):
        if remaining == 0:
            out.append(path[:])
            return
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:
                continue
            if nums[i] > remaining:
                break
            path.append(nums[i])
            build(i + 1, remaining - nums[i])
            path.pop()

    build(0, target)
    return out


# ---- cases ----
def normalize(value):
    return sorted(sorted(x) if isinstance(x, list) else x for x in value)


cases = [{'input': {'candidates': [5, 1, 2, 1, 6, 2], 'target': 8},
  'expected': [[1, 1, 6], [1, 2, 5], [2, 6]]},
 {'input': {'candidates': [3, 3, 3], 'target': 6}, 'expected': [[3, 3]]},
 {'input': {'candidates': [4, 7], 'target': 2}, 'expected': []}]

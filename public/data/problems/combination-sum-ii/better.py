# Better: backtracking that stops when the sum overshoots, dedupe with a set
# Time: O(2^n) worst case
# Space: O(n) recursion plus the set


def solve(candidates, target):
    nums = sorted(candidates)
    seen = set()
    path = []

    def build(start, remaining):
        if remaining == 0:
            seen.add(tuple(path))
            return
        if remaining < 0:
            return
        for i in range(start, len(nums)):
            path.append(nums[i])
            build(i + 1, remaining - nums[i])
            path.pop()

    build(0, target)
    return [list(t) for t in seen]


# ---- cases ----
def normalize(value):
    return sorted(sorted(x) if isinstance(x, list) else x for x in value)


cases = [{'input': {'candidates': [5, 1, 2, 1, 6, 2], 'target': 8},
  'expected': [[1, 1, 6], [1, 2, 5], [2, 6]]},
 {'input': {'candidates': [3, 3, 3], 'target': 6}, 'expected': [[3, 3]]},
 {'input': {'candidates': [4, 7], 'target': 2}, 'expected': []}]

# Optimal: sorted candidates, break as soon as one is too big
# Time: O(N^(T/M)) worst case, far fewer branches in practice
# Space: O(T/M) recursion depth


def solve(candidates, target):
    nums = sorted(candidates)
    out = []
    path = []

    def build(start, remaining):
        if remaining == 0:
            out.append(path[:])
            return
        for i in range(start, len(nums)):
            if nums[i] > remaining:
                break
            path.append(nums[i])
            build(i, remaining - nums[i])
            path.pop()

    build(0, target)
    return out


# ---- cases ----
def normalize(value):
    return sorted(sorted(x) if isinstance(x, list) else x for x in value)


cases = [{'input': {'candidates': [3, 5, 2], 'target': 8}, 'expected': [[2, 2, 2, 2], [2, 3, 3], [3, 5]]},
 {'input': {'candidates': [4], 'target': 6}, 'expected': []},
 {'input': {'candidates': [1, 2], 'target': 3}, 'expected': [[1, 1, 1], [1, 2]]}]

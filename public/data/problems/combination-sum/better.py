# Better: backtracking from a start index (each combination once)
# Time: O(N^(T/M)) in the worst case
# Space: O(T/M) recursion depth


def solve(candidates, target):
    out = []
    path = []

    def build(start, remaining):
        if remaining == 0:
            out.append(path[:])
            return
        if remaining < 0:
            return
        for i in range(start, len(candidates)):
            path.append(candidates[i])
            build(i, remaining - candidates[i])
            path.pop()

    build(0, target)
    return out


# ---- cases ----
def normalize(value):
    return sorted(sorted(x) if isinstance(x, list) else x for x in value)


cases = [{'input': {'candidates': [3, 5, 2], 'target': 8}, 'expected': [[2, 2, 2, 2], [2, 3, 3], [3, 5]]},
 {'input': {'candidates': [4], 'target': 6}, 'expected': []},
 {'input': {'candidates': [1, 2], 'target': 3}, 'expected': [[1, 1, 1], [1, 2]]}]

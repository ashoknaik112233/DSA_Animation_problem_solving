# Brute force: any order, then remove duplicate combinations
# Time: exponential, with many duplicate orderings
# Space: O(target) recursion plus the seen set


def solve(candidates, target):
    seen = set()
    out = []

    def build(path, remaining):
        if remaining == 0:
            key = tuple(sorted(path))
            if key not in seen:
                seen.add(key)
                out.append(list(key))
            return
        for c in candidates:
            if c <= remaining:
                build(path + [c], remaining - c)

    build([], target)
    return out


# ---- cases ----
def normalize(value):
    return sorted(sorted(x) if isinstance(x, list) else x for x in value)


cases = [{'input': {'candidates': [3, 5, 2], 'target': 8}, 'expected': [[2, 2, 2, 2], [2, 3, 3], [3, 5]]},
 {'input': {'candidates': [4], 'target': 6}, 'expected': []},
 {'input': {'candidates': [1, 2], 'target': 3}, 'expected': [[1, 1, 1], [1, 2]]}]

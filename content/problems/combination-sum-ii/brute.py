# Brute force: every subset, keep matching sums, dedupe with a set
# Time: O(n * 2^n)
# Space: O(n * 2^n)


def solve(candidates, target):
    n = len(candidates)
    seen = set()
    out = []
    for mask in range(1 << n):
        pick = sorted(candidates[i] for i in range(n) if mask >> i & 1)
        if sum(pick) == target and tuple(pick) not in seen:
            seen.add(tuple(pick))
            out.append(pick)
    return out


# ---- cases ----
def normalize(value):
    return sorted(sorted(x) if isinstance(x, list) else x for x in value)


cases = [{'input': {'candidates': [5, 1, 2, 1, 6, 2], 'target': 8},
  'expected': [[1, 1, 6], [1, 2, 5], [2, 6]]},
 {'input': {'candidates': [3, 3, 3], 'target': 6}, 'expected': [[3, 3]]},
 {'input': {'candidates': [4, 7], 'target': 2}, 'expected': []}]

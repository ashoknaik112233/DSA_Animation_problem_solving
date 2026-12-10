# Better: merge with two pointers up to the middle
# Time: O(m + n)
# Space: O(1)


def solve(a, b):
    total = len(a) + len(b)
    i = j = 0
    prev = cur = 0
    for _ in range(total // 2 + 1):
        prev = cur
        if j >= len(b) or (i < len(a) and a[i] <= b[j]):
            cur = a[i]
            i += 1
        else:
            cur = b[j]
            j += 1
    if total % 2 == 1:
        return float(cur)
    return (prev + cur) / 2


# ---- cases ----
cases = [{'input': {'a': [1, 4, 9], 'b': [2, 6]}, 'expected': 4.0},
 {'input': {'a': [3, 8], 'b': [5, 10]}, 'expected': 6.5},
 {'input': {'a': [], 'b': [7]}, 'expected': 7.0}]

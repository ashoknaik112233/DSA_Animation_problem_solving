# Better: clear the lowest set bit for each number
# Time: O(n * bits set)
# Space: O(1) extra


def solve(n):
    out = []
    for i in range(n + 1):
        count, x = 0, i
        while x:
            x &= x - 1
            count += 1
        out.append(count)
    return out


# ---- cases ----
cases = [{'input': {'n': 5}, 'expected': [0, 1, 1, 2, 1, 2]},
 {'input': {'n': 0}, 'expected': [0]},
 {'input': {'n': 2}, 'expected': [0, 1, 1]}]

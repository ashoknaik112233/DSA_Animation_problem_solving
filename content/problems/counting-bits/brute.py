# Brute force: count each number's bits by shifting
# Time: O(n log n)
# Space: O(1) extra


def solve(n):
    out = []
    for i in range(n + 1):
        count, x = 0, i
        while x:
            count += x & 1
            x >>= 1
        out.append(count)
    return out


# ---- cases ----
cases = [{'input': {'n': 5}, 'expected': [0, 1, 1, 2, 1, 2]},
 {'input': {'n': 0}, 'expected': [0]},
 {'input': {'n': 2}, 'expected': [0, 1, 1]}]

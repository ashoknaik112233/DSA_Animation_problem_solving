# Better: shift right until the number is zero
# Time: O(position of the highest 1 bit)
# Space: O(1)


def solve(n):
    count = 0
    while n:
        count += n & 1
        n >>= 1
    return count


# ---- cases ----
cases = [{'input': {'n': 11}, 'expected': 3},
 {'input': {'n': 128}, 'expected': 1},
 {'input': {'n': 255}, 'expected': 8}]

# Brute force: test all 32 bit positions
# Time: O(32)
# Space: O(1)


def solve(n):
    count = 0
    for i in range(32):
        if n >> i & 1:
            count += 1
    return count


# ---- cases ----
cases = [{'input': {'n': 11}, 'expected': 3},
 {'input': {'n': 128}, 'expected': 1},
 {'input': {'n': 255}, 'expected': 8}]

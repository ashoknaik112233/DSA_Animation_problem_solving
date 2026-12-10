# Better: remember seen numbers in a set
# Time: O(k)
# Space: O(k)


def solve(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n)
        total = 0
        while n:
            n, d = divmod(n, 10)
            total += d * d
        n = total
    return n == 1


# ---- cases ----
cases = [{'input': {'n': 7}, 'expected': True},
 {'input': {'n': 2}, 'expected': False},
 {'input': {'n': 1}, 'expected': True}]

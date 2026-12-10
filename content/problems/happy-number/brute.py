# Brute force: remember seen numbers in a list
# Time: O(k^2)
# Space: O(k)


def solve(n):
    seen = []
    while n != 1 and n not in seen:
        seen.append(n)
        n = sum(int(d) ** 2 for d in str(n))
    return n == 1


# ---- cases ----
cases = [{'input': {'n': 7}, 'expected': True},
 {'input': {'n': 2}, 'expected': False},
 {'input': {'n': 1}, 'expected': True}]

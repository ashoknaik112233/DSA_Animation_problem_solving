# Optimal: Floyd's tortoise and hare
# Time: O(k)
# Space: O(1)


def solve(n):
    def step(x):
        total = 0
        while x:
            x, d = divmod(x, 10)
            total += d * d
        return total

    slow, fast = n, step(n)
    while fast != 1 and slow != fast:
        slow = step(slow)
        fast = step(step(fast))
    return fast == 1


# ---- cases ----
cases = [{'input': {'n': 7}, 'expected': True},
 {'input': {'n': 2}, 'expected': False},
 {'input': {'n': 1}, 'expected': True}]

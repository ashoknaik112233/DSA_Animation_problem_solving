# Better: stack of days still waiting for a warmer one
# Time: O(n)
# Space: O(n)


def solve(temps):
    wait = [0] * len(temps)
    stack = []
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            wait[j] = i - j
        stack.append(i)
    return wait


# ---- cases ----
cases = [{'input': {'temps': [70, 68, 72, 69, 71, 75, 66]}, 'expected': [2, 1, 3, 1, 1, 0, 0]},
 {'input': {'temps': [40, 50, 60]}, 'expected': [1, 1, 0]},
 {'input': {'temps': [55, 55, 54]}, 'expected': [0, 0, 0]}]

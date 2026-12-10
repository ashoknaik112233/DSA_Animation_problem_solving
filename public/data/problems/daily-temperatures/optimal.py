# Optimal: from the right, jump along answers already known
# Time: O(n) amortised
# Space: O(1) besides the output


def solve(temps):
    n = len(temps)
    wait = [0] * n
    for i in range(n - 2, -1, -1):
        j = i + 1
        while temps[j] <= temps[i]:
            if wait[j] == 0:
                j = -1
                break
            j += wait[j]
        if j != -1:
            wait[i] = j - i
    return wait


# ---- cases ----
cases = [{'input': {'temps': [70, 68, 72, 69, 71, 75, 66]}, 'expected': [2, 1, 3, 1, 1, 0, 0]},
 {'input': {'temps': [40, 50, 60]}, 'expected': [1, 1, 0]},
 {'input': {'temps': [55, 55, 54]}, 'expected': [0, 0, 0]}]

# Brute force: scan ahead from every day
# Time: O(n^2)
# Space: O(1) besides the output


def solve(temps):
    n = len(temps)
    wait = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if temps[j] > temps[i]:
                wait[i] = j - i
                break
    return wait


# ---- cases ----
cases = [{'input': {'temps': [70, 68, 72, 69, 71, 75, 66]}, 'expected': [2, 1, 3, 1, 1, 0, 0]},
 {'input': {'temps': [40, 50, 60]}, 'expected': [1, 1, 0]},
 {'input': {'temps': [55, 55, 54]}, 'expected': [0, 0, 0]}]

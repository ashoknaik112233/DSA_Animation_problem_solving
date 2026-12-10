# Brute force: merge any overlapping pair until none is left
# Time: O(n^3)
# Space: O(n)


def solve(intervals):
    ivs = [list(iv) for iv in intervals]
    merged = True
    while merged:
        merged = False
        for i in range(len(ivs)):
            for j in range(i + 1, len(ivs)):
                a, b = ivs[i], ivs[j]
                if a[0] <= b[1] and b[0] <= a[1]:
                    ivs[i] = [min(a[0], b[0]), max(a[1], b[1])]
                    ivs.pop(j)
                    merged = True
                    break
            if merged:
                break
    return sorted(ivs)


# ---- cases ----
cases = [{'input': {'intervals': [[5, 7], [1, 4], [2, 3], [6, 9]]}, 'expected': [[1, 4], [5, 9]]},
 {'input': {'intervals': [[1, 4], [4, 5]]}, 'expected': [[1, 5]]},
 {'input': {'intervals': [[2, 2]]}, 'expected': [[2, 2]]}]

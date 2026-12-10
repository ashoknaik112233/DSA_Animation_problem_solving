# Better: one span per letter, sort and merge the spans
# Time: O(n)
# Space: O(26)


def solve(s):
    span = {}
    for i, ch in enumerate(s):
        if ch not in span:
            span[ch] = [i, i]
        span[ch][1] = i
    sizes = []
    cur = None
    for lo, hi in sorted(span.values()):
        if cur and lo <= cur[1]:
            cur[1] = max(cur[1], hi)
        else:
            if cur:
                sizes.append(cur[1] - cur[0] + 1)
            cur = [lo, hi]
    sizes.append(cur[1] - cur[0] + 1)
    return sizes


# ---- cases ----
cases = [{'input': {'s': 'abacdcdeff'}, 'expected': [3, 4, 1, 2]},
 {'input': {'s': 'zz'}, 'expected': [2]},
 {'input': {'s': 'abc'}, 'expected': [1, 1, 1]}]

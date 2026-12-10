# Brute force: every start, grow the end, test the rule
# Time: O(26 * n^2)
# Space: O(26)


def solve(s, k):
    best = 0
    for i in range(len(s)):
        counts = {}
        for j in range(i, len(s)):
            counts[s[j]] = counts.get(s[j], 0) + 1
            if (j - i + 1) - max(counts.values()) <= k:
                best = max(best, j - i + 1)
    return best


# ---- cases ----
cases = [{'input': {'s': 'ABBCB', 'k': 1}, 'expected': 4},
 {'input': {'s': 'AAAB', 'k': 0}, 'expected': 3},
 {'input': {'s': 'XYZ', 'k': 2}, 'expected': 3}]

# Optimal: window with a best frequency that never goes down
# Time: O(n)
# Space: O(26)


def solve(s, k):
    counts = {}
    left = 0
    best_freq = 0
    best = 0
    for right in range(len(s)):
        counts[s[right]] = counts.get(s[right], 0) + 1
        best_freq = max(best_freq, counts[s[right]])
        if (right - left + 1) - best_freq > k:
            counts[s[left]] -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


# ---- cases ----
cases = [{'input': {'s': 'ABBCB', 'k': 1}, 'expected': 4},
 {'input': {'s': 'AAAB', 'k': 0}, 'expected': 3},
 {'input': {'s': 'XYZ', 'k': 2}, 'expected': 3}]

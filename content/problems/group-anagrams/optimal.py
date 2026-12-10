# Optimal: a 26-letter count tuple as the key (no sorting)
# Time: O(n * k)
# Space: O(n * k)


def solve(strs):
    groups = {}
    for word in strs:
        counts = [0] * 26
        for ch in word:
            counts[ord(ch) - ord("a")] += 1
        key = tuple(counts)
        groups.setdefault(key, []).append(word)
    return list(groups.values())


# ---- cases ----
def normalize(groups):
    return sorted(sorted(g) for g in groups)


cases = [
    {"input": {"strs": ["stop", "pots", "rat", "tops", "art", "cab"]}, "expected": [["stop", "pots", "tops"], ["rat", "art"], ["cab"]]},
    {"input": {"strs": ["dusty", "night", "study", "thing"]}, "expected": [["dusty", "study"], ["night", "thing"]]},
    {"input": {"strs": ["x"]}, "expected": [["x"]]},
]

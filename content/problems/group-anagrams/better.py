# Better: sorted letters as a dictionary key
# Time: O(n * k log k)
# Space: O(n * k)


def solve(strs):
    groups = {}
    for word in strs:
        key = "".join(sorted(word))
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    return list(groups.values())


# ---- cases ----
def normalize(groups):
    return sorted(sorted(g) for g in groups)


cases = [
    {"input": {"strs": ["stop", "pots", "rat", "tops", "art", "cab"]}, "expected": [["stop", "pots", "tops"], ["rat", "art"], ["cab"]]},
    {"input": {"strs": ["dusty", "night", "study", "thing"]}, "expected": [["dusty", "study"], ["night", "thing"]]},
    {"input": {"strs": ["x"]}, "expected": [["x"]]},
]

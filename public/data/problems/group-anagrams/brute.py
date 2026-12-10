# Brute force: compare each word with the first word of every group
# Time: O(n^2 * k log k)
# Space: O(n * k)


def solve(strs):
    groups = []
    for word in strs:
        placed = False
        for group in groups:
            if sorted(group[0]) == sorted(word):
                group.append(word)
                placed = True
                break
        if not placed:
            groups.append([word])
    return groups


# ---- cases ----
def normalize(groups):
    return sorted(sorted(g) for g in groups)


cases = [
    {"input": {"strs": ["stop", "pots", "rat", "tops", "art", "cab"]}, "expected": [["stop", "pots", "tops"], ["rat", "art"], ["cab"]]},
    {"input": {"strs": ["dusty", "night", "study", "thing"]}, "expected": [["dusty", "study"], ["night", "thing"]]},
    {"input": {"strs": ["x"]}, "expected": [["x"]]},
]

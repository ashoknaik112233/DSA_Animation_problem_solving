# Optimal: length prefix "<len>#<text>" for every string
# Time: O(n)
# Space: O(n)


def solve(strs):
    encoded = "".join(f"{len(s)}#{s}" for s in strs)

    out, i = [], 0
    while i < len(encoded):
        j = i
        while encoded[j] != "#":
            j += 1
        length = int(encoded[i:j])
        out.append(encoded[j + 1:j + 1 + length])
        i = j + 1 + length
    return out


# ---- cases ----
cases = [{'input': {'strs': ['map', 'a#b', '']}, 'expected': ['map', 'a#b', '']},
 {'input': {'strs': ['12#ab', 'x']}, 'expected': ['12#ab', 'x']},
 {'input': {'strs': []}, 'expected': []}]
